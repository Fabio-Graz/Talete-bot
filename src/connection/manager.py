"""
WebSocket connection manager.
"""

import asyncio
import logging
from datetime import datetime
from typing import Dict, List, Optional, Callable, Any
from .binance_client import BinanceWebSocketClient
from .bybit_client import BybitWebSocketClient
from .base_client import BaseWebSocketClient
from src.talete_bot.models.data import TickerData


class ConnectionManager:
    """Manages multiple WebSocket connections."""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.clients: Dict[str, BaseWebSocketClient] = {}
        self.ticker_callbacks: List[Callable[[TickerData], None]] = []
        
    def add_exchange(self, exchange: str, testnet: bool = False) -> None:
        """Add an exchange client."""
        if exchange.lower() == "binance":
            client = BinanceWebSocketClient()
        elif exchange.lower() == "bybit":
            client = BybitWebSocketClient(testnet=testnet)
        else:
            raise ValueError(f"Unsupported exchange: {exchange}")
            
        # Add message callback to convert to TickerData
        client.add_message_callback(self._handle_ticker_message)
        self.clients[exchange.lower()] = client
        self.logger.info(f"Added {exchange} client")
        
    def add_ticker_callback(self, callback: Callable[[TickerData], None]) -> None:
        """Add callback for ticker data."""
        self.ticker_callbacks.append(callback)
        
    def _handle_ticker_message(self, message: Dict[str, Any]) -> None:
        """Convert normalized message to TickerData and notify callbacks."""
        if message.get("type") == "ticker":
            try:
                # Convert timestamp from milliseconds to datetime
                timestamp_ms = message.get("timestamp")
                if isinstance(timestamp_ms, (int, float)):
                    timestamp = datetime.fromtimestamp(timestamp_ms / 1000.0)
                else:
                    timestamp = datetime.now()
                    
                # Convert to TickerData
                ticker = TickerData(
                    exchange=message["exchange"],
                    symbol=message["symbol"],
                    bid=message["bid"],
                    ask=message["ask"],
                    bid_qty=message["bid_qty"],
                    ask_qty=message["ask_qty"],
                    mid_price=message["mid_price"],
                    spread_pct=message["spread_pct"],
                    timestamp=timestamp,
                    exchange_timestamp=message["exchange_timestamp"],
                    sequence_id=0,  # TODO: Implement sequence tracking
                    connection_quality=1.0  # TODO: Implement quality measurement
                )
                
                # Notify callbacks
                for callback in self.ticker_callbacks:
                    callback(ticker)
                    
            except KeyError as e:
                self.logger.error(f"Missing key in ticker message: {e}")
            except Exception as e:
                self.logger.error(f"Error processing ticker: {e}")
                
    async def connect_all(self, symbols: List[str]) -> None:
        """Connect to all exchanges and subscribe to symbols."""
        tasks = []
        for exchange, client in self.clients.items():
            task = asyncio.create_task(client.run(symbols))
            tasks.append(task)
            
        # Run all clients concurrently
        await asyncio.gather(*tasks, return_exceptions=True)
        
    async def disconnect_all(self) -> None:
        """Disconnect from all exchanges."""
        for client in self.clients.values():
            await client.disconnect()
            
    def get_client(self, exchange: str) -> Optional[BaseWebSocketClient]:
        """Get client for specific exchange."""
        return self.clients.get(exchange.lower())
