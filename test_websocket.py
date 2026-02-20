#!/usr/bin/env python3
"""
Test WebSocket connections.
"""

import asyncio
import logging
from src.connection.manager import ConnectionManager

logging.basicConfig(level=logging.INFO)

async def handle_ticker(ticker):
    """Handle incoming ticker data."""
    print(f"Ticker: {ticker.exchange} {ticker.symbol} "
          f"Bid: {ticker.bid:.2f} Ask: {ticker.ask:.2f} "
          f"Spread: {ticker.spread_pct:.4f}%")

async def main():
    """Test WebSocket connections."""
    manager = ConnectionManager()

    # Add exchanges
    manager.add_exchange("binance")
    manager.add_exchange("bybit", testnet=True)  # Use testnet for testing

    # Add ticker callback
    manager.add_ticker_callback(handle_ticker)

    # Symbols to monitor
    symbols = ["BTC/USDT", "ETH/USDT"]

    print(f"Starting WebSocket connections for {symbols}...")
    print("Press Ctrl+C to stop")

    try:
        # Run for 30 seconds
        await asyncio.wait_for(manager.connect_all(symbols), timeout=30)
    except asyncio.TimeoutError:
        print("Test completed after 30 seconds")
    except KeyboardInterrupt:
        print("Stopping...")
    finally:
        await manager.disconnect_all()

if __name__ == "__main__":
    asyncio.run(main())
