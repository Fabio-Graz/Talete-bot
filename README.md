# Talete-bot

A cryptocurrency arbitrage bot focusing on funding rate differences between exchanges.

## Features
- Real-time WebSocket connections to multiple exchanges (Binance, Bybit)
- Detection of funding rate arbitrage opportunities
- Delta-neutral position management
- PostgreSQL data persistence
- Mock exchange for testing

## Architecture
The system is divided into several modules:
1. **Connection Module**: WebSocket management and data normalization
2. **Detection Module**: Opportunity identification and analysis
3. **Logger Module**: Data persistence and sampling
4. **Decision Module**: Trade execution (future)
5. **Risk Module**: Position management (future)

## Getting Started

### Prerequisites
- Python 3.9+
- PostgreSQL 13+
- Redis (optional, for caching)

### Installation
1. Clone the repository
2. Create a virtual environment: `python -m venv venv`
3. Activate the environment: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Set up PostgreSQL database
6. Configure environment variables (copy `.env.example` to `.env` and edit)
7. Run tests: `pytest`

## Configuration
Copy `.env.example` to `.env` and set your:
- Database connection string
- Exchange API keys (for live trading)
- Logging preferences
- Trading parameters

## Development
See `CONTRIBUTING.md` for development guidelines.

## License
MIT
