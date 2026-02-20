"""
Data structures for market data
"""

from dataclasses import dataclass
from datetime import datetime
from typing import List, Tuple, Optional


@dataclass
class TickerData:
    """Standardized ticker data from exchanges."""
    exchange: str                # "binance", "bybit"
    symbol: str                  # "BTC/USDT"
    bid: float                   # Best bid price
    ask: float                   # Best ask price
    bid_qty: float               # Quantity at bid
    ask_qty: float               # Quantity at ask
    mid_price: float             # (bid + ask) / 2
    spread_pct: float            # (ask - bid) / mid * 100
    timestamp: datetime          # Normalized timestamp (UTC)
    exchange_timestamp: int      # Original exchange timestamp
    sequence_id: int             # For deduplication
    connection_quality: float    # 0-1, based on latency


@dataclass
class FundingData:
    """Funding rate data from exchanges."""
    exchange: str
    symbol: str
    funding_rate: float           # Current rate (e.g., 0.0001)
    predicted_rate: Optional[float]  # Predicted rate (if available)
    next_funding_time: datetime
    interval_hours: int           # 8, 4, or 1
    timestamp: datetime
    premium_index: Optional[float]  # Spread between perpetual and spot


@dataclass
class OrderBookData:
    """Order book data."""
    exchange: str
    symbol: str
    bids: List[Tuple[float, float]]  # (price, quantity)
    asks: List[Tuple[float, float]]
    timestamp: datetime
    snapshot_id: str                 # For traceability


@dataclass
class Opportunity:
    """Arbitrage opportunity detected."""
    timestamp: datetime
    symbol: str
    buy_exchange: str
    sell_exchange: str
    buy_price: float
    sell_price: float
    spread_abs: float
    spread_pct: float
    buy_liquidity: float
    sell_liquidity: float
    max_position_size: float
    estimated_profit_before_fees: float
    estimated_profit_after_fees: float
    confidence_score: float  # 0-1
    funding_rate_diff: Optional[float]
    time_to_next_funding: Optional[float]
