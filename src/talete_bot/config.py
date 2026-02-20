"""
Configuration management for Talete-bot
"""

import os
from typing import Optional
from pydantic import BaseSettings, Field


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Database
    database_url: str = Field(..., env="DATABASE_URL")
    
    # Exchange API Keys
    binance_api_key: Optional[str] = Field(None, env="BINANCE_API_KEY")
    binance_api_secret: Optional[str] = Field(None, env="BINANCE_API_SECRET")
    bybit_api_key: Optional[str] = Field(None, env="BYBIT_API_KEY")
    bybit_api_secret: Optional[str] = Field(None, env="BYBIT_API_SECRET")
    
    # WebSocket settings
    websocket_reconnect_attempts: int = Field(5, env="WEBSOCKET_RECONNECT_ATTEMPTS")
    websocket_backoff_factor: float = Field(2.0, env="WEBSOCKET_BACKOFF_FACTOR")
    
    # Detection parameters
    min_spread_pct: float = Field(0.2, env="MIN_SPREAD_PCT")
    min_liquidity_usd: float = Field(1000.0, env="MIN_LIQUIDITY_USD")
    min_annual_yield: float = Field(0.05, env="MIN_ANNUAL_YIELD")
    
    # Logging
    log_level: str = Field("INFO", env="LOG_LEVEL")
    log_to_file: bool = Field(True, env="LOG_TO_FILE")
    log_file_path: str = Field("logs/talete_bot.log", env="LOG_FILE_PATH")
    
    # Sampling
    sampling_strategy: str = Field("adaptive", env="SAMPLING_STRATEGY")
    max_samples_per_second: int = Field(10, env="MAX_SAMPLES_PER_SECOND")
    
    # Trading (future)
    initial_capital: float = Field(10000.0, env="INITIAL_CAPITAL")
    max_position_size: float = Field(1000.0, env="MAX_POSITION_SIZE")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Global settings instance
settings = Settings()
