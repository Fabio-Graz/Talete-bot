"""
Binance WebSocket client.
"""

import asyncio
import json
from typing import Any, Dict, List
from .base_client import BaseWebSocketClient


class BinanceWebSocketClient(BaseWebSocketClient):
    """WebSocket client for Binance exchange."""
    
    def __init__(self):
        url = "wss://stream.binance.com:9443/ws"
        super().__init__(url)
        
    async def subscribe(self, symbols: list[str]) -> None:
        """Subscribe to Binance ticker data."""
        if not self.websocket:
            raise RuntimeError("Not connected to WebSocket")
            
        # Create subscription messages for each symbol
        streams = []
        for symbol in symbols:
            # Convert symbol format (BTC/USDT -> btcusdt)
            binance_symbol = symbol.replace("/", "").lower()
            streams.append(f"{binance_symbol}@ticker")
            
        # Binance supports multiple streams in one subscription
        subscription = {
            "method": "SUBSCRIBE",
            "params": streams,
            "id": 1
        }
        
        await self.websocket.send(json.dumps(subscription))
        self.logger.info(f"Subscribed to Binance symbols: {symbols}")
        
    def normalize_message(self, message: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize Binance ticker message to standard format."""
        if "e" in message and message["e"] == "24hrTicker":
            # Binance 24hr ticker format
            symbol = message["s"]  # e.g., "BTCUSDT"
            normalized_symbol = f"{symbol[:-4]}/{symbol[-4:]}"
            
            return {
                "exchange": "binance",
                "symbol": normalized_symbol,
                "bid": float(message["b"]),
                "ask": float(message["a"]),
                "bid_qty": float(message["B"]),
                "ask_qty": float(message["A"]),
                "mid_price": (float(message["b"]) + float(message["a"])) / 2,
                "spread_pct": (float(message["a"]) - float(message["b"])) / float(message["c"]) * 100,
                "timestamp": message["E"],  # Event time
                "exchange_timestamp": message["E"],
                "type": "ticker"
            }
            
        # Return raw message if not a ticker
        return message
