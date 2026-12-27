"""Word Guess — guess a word character-by-character with optional hints."""

__version__ = "0.1.0"

def game_start() -> None:
    """Load terminal dependencies only when launching the CLI."""
    from word_guess.game_engine import game_start as start

    start()

__all__ = ["__version__", "game_start"]
