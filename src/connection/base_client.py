"""
Base WebSocket client for cryptocurrency exchanges.
"""

import asyncio
import json
import logging
from abc import ABC, abstractmethod
from typing import Any, Callable, Dict, Optional
import websockets


class BaseWebSocketClient(ABC):
    """Abstract base class for exchange WebSocket clients."""
    
    def __init__(
        self,
        url: str,
        reconnect_attempts: int = 5,
        backoff_factor: float = 2.0,
    ):
        """
        Initialize WebSocket client.
        
        Args:
            url: WebSocket URL
            reconnect_attempts: Maximum reconnection attempts
            backoff_factor: Exponential backoff factor
        """
        self.url = url
        self.reconnect_attempts = reconnect_attempts
        self.backoff_factor = backoff_factor
        self.websocket: Optional[websockets.WebSocketClientProtocol] = None
        self.is_connected = False
        self.logger = logging.getLogger(self.__class__.__name__)
        
        # Callbacks
        self.on_message_callbacks: list[Callable[[Dict[str, Any]], None]] = []
        self.on_connect_callbacks: list[Callable[[], None]] = []
        self.on_disconnect_callbacks: list[Callable[[], None]] = []
        
    def add_message_callback(self, callback: Callable[[Dict[str, Any]], None]) -> None:
        """Add callback for incoming messages."""
        self.on_message_callbacks.append(callback)
        
    def add_connect_callback(self, callback: Callable[[], None]) -> None:
        """Add callback for connection established."""
        self.on_connect_callbacks.append(callback)
        
    def add_disconnect_callback(self, callback: Callable[[], None]) -> None:
        """Add callback for connection lost."""
        self.on_disconnect_callbacks.append(callback)
        
    @abstractmethod
    async def subscribe(self, symbols: list[str]) -> None:
        """Subscribe to market data for given symbols."""
        pass
        
    @abstractmethod
    def normalize_message(self, message: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize exchange-specific message to standard format."""
        pass
        
    async def connect(self) -> None:
        """Establish WebSocket connection with reconnection logic."""
        for attempt in range(self.reconnect_attempts):
            try:
                self.logger.info(f"Connecting to {self.url} (attempt {attempt + 1})")
                self.websocket = await websockets.connect(self.url)
                self.is_connected = True
                self.logger.info(f"Connected to {self.url}")
                
                # Notify connection callbacks
                for callback in self.on_connect_callbacks:
                    callback()
                    
                return
                
            except Exception as e:
                self.logger.error(f"Connection attempt {attempt + 1} failed: {e}")
                if attempt < self.reconnect_attempts - 1:
                    wait_time = self.backoff_factor ** attempt
                    self.logger.info(f"Retrying in {wait_time:.1f} seconds...")
                    await asyncio.sleep(wait_time)
                else:
                    self.logger.error(f"Failed to connect after {self.reconnect_attempts} attempts")
                    raise
                    
    async def listen(self) -> None:
        """Listen for incoming messages."""
        if not self.websocket or not self.is_connected:
            raise RuntimeError("Not connected to WebSocket")
            
        try:
            async for message in self.websocket:
                try:
                    data = json.loads(message)
                    normalized = self.normalize_message(data)
                    
                    # Notify message callbacks
                    for callback in self.on_message_callbacks:
                        callback(normalized)
                        
                except json.JSONDecodeError as e:
                    self.logger.error(f"Failed to parse JSON: {e}")
                except Exception as e:
                    self.logger.error(f"Error processing message: {e}")
                    
        except websockets.exceptions.ConnectionClosed:
            self.logger.warning("WebSocket connection closed")
            self.is_connected = False
            
            # Notify disconnect callbacks
            for callback in self.on_disconnect_callbacks:
                callback()
                
    async def disconnect(self) -> None:
        """Disconnect from WebSocket."""
        if self.websocket:
            await self.websocket.close()
            self.is_connected = False
            self.logger.info("Disconnected from WebSocket")
            
    async def run(self, symbols: list[str]) -> None:
        """Run the WebSocket client (connect, subscribe, listen)."""
        try:
            await self.connect()
            await self.subscribe(symbols)
            await self.listen()
        except Exception as e:
            self.logger.error(f"WebSocket client error: {e}")
            raise
        finally:
            await self.disconnect()
