"""
Script to set up the PostgreSQL database.
"""

import asyncio
import asyncpg
from src.talete_bot.config import settings


async def create_database():
    """Create database tables if they don't exist."""
    
    # Connect to PostgreSQL
    conn = await asyncpg.connect(settings.database_url)
    
    try:
        # Create tickers table
        await conn.execute("""
        CREATE TABLE IF NOT EXISTS tickers (
            id BIGSERIAL PRIMARY KEY,
            exchange VARCHAR(20) NOT NULL,
            symbol VARCHAR(20) NOT NULL,
            bid DECIMAL(20, 8) NOT NULL,
            ask DECIMAL(20, 8) NOT NULL,
            bid_qty DECIMAL(20, 8),
            ask_qty DECIMAL(20, 8),
            mid_price DECIMAL(20, 8) NOT NULL,
            spread_pct DECIMAL(10, 4),
            timestamp TIMESTAMPTZ NOT NULL,
            exchange_timestamp BIGINT,
            sampling_level VARCHAR(10) DEFAULT '1s',
            created_at TIMESTAMPTZ DEFAULT NOW()
        )
        """)
        
        # Create funding_rates table
        await conn.execute("""
        CREATE TABLE IF NOT EXISTS funding_rates (
            id BIGSERIAL PRIMARY KEY,
            exchange VARCHAR(20) NOT NULL,
            symbol VARCHAR(20) NOT NULL,
            funding_rate DECIMAL(20, 8) NOT NULL,
            predicted_rate DECIMAL(20, 8),
            next_funding_time TIMESTAMPTZ NOT NULL,
            interval_hours INTEGER NOT NULL,
            premium_index DECIMAL(20, 8),
            timestamp TIMESTAMPTZ NOT NULL,
            created_at TIMESTAMPTZ DEFAULT NOW()
        )
        """)
        
        # Create opportunities table
        await conn.execute("""
        CREATE TABLE IF NOT EXISTS opportunities (
            id BIGSERIAL PRIMARY KEY,
            timestamp TIMESTAMPTZ NOT NULL,
            symbol VARCHAR(20) NOT NULL,
            buy_exchange VARCHAR(20) NOT NULL,
            sell_exchange VARCHAR(20) NOT NULL,
            buy_price DECIMAL(20, 8) NOT NULL,
            sell_price DECIMAL(20, 8) NOT NULL,
            spread_abs DECIMAL(20, 8) NOT NULL,
            spread_pct DECIMAL(10, 4) NOT NULL,
            max_position_size DECIMAL(20, 8) NOT NULL,
            estimated_profit_before_fees DECIMAL(20, 8),
            estimated_profit_after_fees DECIMAL(20, 8),
            confidence_score DECIMAL(5, 4),
            funding_rate_diff DECIMAL(20, 8),
            time_to_next_funding INTEGER,
            was_executed BOOLEAN DEFAULT FALSE,
            executed_profit DECIMAL(20, 8),
            execution_time TIMESTAMPTZ,
            execution_id VARCHAR(100),
            created_at TIMESTAMPTZ DEFAULT NOW()
        )
        """)
        
        print("Database tables created successfully!")
        
    finally:
        await conn.close()


if __name__ == "__main__":
    asyncio.run(create_database())
