import asyncio
import websockets
import json

async def listen_to_trades():
    # Connect to Binance WebSocket for BTCUSDT trades
    uri = "wss://stream.binance.com:9443/ws/btcusdt@trade"
    
    async with websockets.connect(uri) as websocket:
        print("Connected to Binance WebSocket! Listening to BTCUSDT trades...")
        print("Press Ctrl+C to stop\n")
        
        while True:
            try:
                # Receive message from WebSocket
                message = await websocket.recv()
                
                # Parse JSON data
                data = json.loads(message)
                
                # Extract useful information
                price = float(data['p'])
                quantity = float(data['q'])
                trade_time = data['T']
                
                print(f"Time: {trade_time} | Price: ${price:,.2f} | Quantity: {quantity:.4f} BTC")
                
            except websockets.exceptions.ConnectionClosed:
                print("Connection closed. Reconnecting...")
                break
            except KeyboardInterrupt:
                print("\nStopping...")
                break

# Run the WebSocket client
if __name__ == "__main__":
    asyncio.run(listen_to_trades())