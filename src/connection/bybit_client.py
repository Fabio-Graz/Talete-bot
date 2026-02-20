"""
Bybit WebSocket client.
"""

import asyncio
import json
import time
from typing import Any, Dict, List
from .base_client import BaseWebSocketClient


class BybitWebSocketClient(BaseWebSocketClient):
    """WebSocket client for Bybit exchange."""
    
    def __init__(self, testnet: bool = False):
        if testnet:
            url = "wss://stream-testnet.bybit.com/v5/public/spot"
        else:
            url = "wss://stream.bybit.com/v5/public/spot"
        super().__init__(url)
        
    async def subscribe(self, symbols: list[str]) -> None:
        """Subscribe to Bybit ticker data."""
        if not self.websocket:
            raise RuntimeError("Not connected to WebSocket")
            
        for symbol in symbols:
            # Convert symbol format (BTC/USDT -> BTCUSDT)
            bybit_symbol = symbol.replace("/", "")
            
            # Bybit V5 WebSocket subscription
            subscription = {
                "op": "subscribe",
                "args": [f"tickers.{bybit_symbol}"]
            }
            
            await self.websocket.send(json.dumps(subscription))
            self.logger.info(f"Subscribed to Bybit symbol: {symbol}")
            
    def normalize_message(self, message: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize Bybit ticker message to standard format."""
        if "topic" in message and "tickers" in message["topic"]:
            data = message["data"]
            
            # Extract symbol from topic (tickers.BTCUSDT)
            topic_symbol = message["topic"].split(".")[1]
            normalized_symbol = f"{topic_symbol[:-4]}/{topic_symbol[-4:]}"
            
            return {
                "exchange": "bybit",
                "symbol": normalized_symbol,
                "bid": float(data["bid1Price"]),
                "ask": float(data["ask1Price"]),
                "bid_qty": float(data["bid1Size"]),
                "ask_qty": float(data["ask1Size"]),
                "mid_price": (float(data["bid1Price"]) + float(data["ask1Price"])) / 2,
                "spread_pct": (float(data["ask1Price"]) - float(data["bid1Price"])) / float(data["lastPrice"]) * 100,
                "timestamp": int(time.time() * 1000),  # Current timestamp
                "exchange_timestamp": data["ts"],  # Bybit timestamp
                "type": "ticker"
            }
            
        # Return raw message if not a ticker
        return message
