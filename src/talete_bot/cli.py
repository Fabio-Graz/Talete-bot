"""
Command-line interface for Talete-bot
"""

import asyncio
import time
import logging
from typing import Optional

import typer
from src.talete_bot.config import settings

app = typer.Typer(help="Talete-bot CLI")


@app.command()
def version():
    """Show version information."""
    from src.talete_bot import __version__
    typer.echo(f"Talete-bot v{__version__}")


@app.command()
def setup_db():
    """Set up the database tables."""
    from src.scripts.setup_database import create_database
    asyncio.run(create_database())
    typer.echo("Database setup completed!")


@app.command()
def run(
    mock: bool = typer.Option(False, help="Run with mock exchanges for testing"),
    symbols: Optional[str] = typer.Option(None, help="Comma-separated symbols to monitor"),
):
    """Run the Talete-bot."""
    typer.echo("Starting Talete-bot...")
    typer.echo(f"Configuration: {settings.database_url}")
    
    if mock:
        typer.echo("Running in mock mode (no real exchange connections)")
    
    if symbols:
        symbol_list = symbols.split(",")
        typer.echo(f"Monitoring symbols: {symbol_list}")
    
    # TODO: Implement actual bot logic
    typer.echo("Bot is running (press Ctrl+C to stop)")
    
    try:
        # Placeholder for main loop
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        typer.echo("\nShutting down...")


def main():
    """Main entry point."""
    app()


if __name__ == "__main__":
    main()
