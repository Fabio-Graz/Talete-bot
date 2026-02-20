"""
Tests for data models
"""

import pytest
from datetime import datetime, timezone
from src.talete_bot.models.data import TickerData, FundingData, Opportunity


def test_ticker_data_creation():
    """Test TickerData creation and properties."""
    ticker = TickerData(
        exchange="binance",
        symbol="BTC/USDT",
        bid=50000.0,
        ask=50010.0,
        bid_qty=1.5,
        ask_qty=2.0,
        mid_price=50005.0,
        spread_pct=0.02,
        timestamp=datetime.now(timezone.utc),
        exchange_timestamp=1234567890,
        sequence_id=1,
        connection_quality=0.95
    )
    
    assert ticker.exchange == "binance"
    assert ticker.symbol == "BTC/USDT"
    assert ticker.bid == 50000.0
    assert ticker.ask == 50010.0
    assert ticker.mid_price == 50005.0
    assert ticker.spread_pct == 0.02


def test_funding_data_creation():
    """Test FundingData creation."""
    now = datetime.now(timezone.utc)
    funding = FundingData(
        exchange="bybit",
        symbol="BTC/USDT",
        funding_rate=0.0001,
        predicted_rate=0.00015,
        next_funding_time=now,
        interval_hours=8,
        timestamp=now,
        premium_index=0.001
    )
    
    assert funding.exchange == "bybit"
    assert funding.funding_rate == 0.0001
    assert funding.interval_hours == 8


def test_opportunity_creation():
    """Test Opportunity creation."""
    now = datetime.now(timezone.utc)
    opportunity = Opportunity(
        timestamp=now,
        symbol="BTC/USDT",
        buy_exchange="binance",
        sell_exchange="bybit",
        buy_price=50000.0,
        sell_price=50050.0,
        spread_abs=50.0,
        spread_pct=0.1,
        buy_liquidity=1000.0,
        sell_liquidity=800.0,
        max_position_size=800.0,
        estimated_profit_before_fees=40000.0,
        estimated_profit_after_fees=38000.0,
        confidence_score=0.85,
        funding_rate_diff=0.0005,
        time_to_next_funding=3600
    )
    
    assert opportunity.buy_exchange == "binance"
    assert opportunity.sell_exchange == "bybit"
    assert opportunity.spread_abs == 50.0
    assert opportunity.confidence_score == 0.85
