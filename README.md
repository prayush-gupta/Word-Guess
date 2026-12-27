# Word Guess

A word-guessing game where players guess a random word character-by-character, with optional AI-generated hints.

### Sample round

```text
Welcome to the Word Guessing Game!
What is your name? Sam
How many guesses would you like to have? 5
…
Press ~ for a hint
Enter a letter: a
```

Enter a single letter at a time. Use `~` for a hint when the provider is configured. The game uses a Unix-style terminal for single-key input.

[Setup](#setup) · [More projects](https://prayush-gupta.github.io/)

## Project structure

```
Word-Guess/
├── src/
│   └── word_guess/          # Main package
│       ├── __init__.py      # Version & public API
│       ├── __main__.py      # Entry point (python -m word_guess)
│       ├── config.py        # Settings from environment
│       ├── database.py      # Engine, session, persistence
│       ├── game_engine.py   # Game flow and round logic
│       ├── hint_generator.py
│       ├── user_interaction.py
│       ├── words_generator.py
│       └── models/
│           └── __init__.py  # SQLAlchemy models
├── scripts/                 # One-off tools (not part of the game)
│   ├── raw_data_upload_to_db.py
│   └── query_db.py
├── .env.example
├── pyproject.toml
└── README.md
```

## Setup

- **Python**: 3.11+
- Copy `.env.example` to `.env` and set `DATABASE_URL` (e.g. PostgreSQL or SQLite).
- Install in editable mode: `pip install -e .` or `uv sync`, then run from the project root.

For a local SQLite database, use `DATABASE_URL=sqlite:///word-guess.db`. The game creates tables at startup. The database word source needs a populated word list. See the scripts below.

## Run the game

- From project root (with package installed):
  - `word-guess`
  - or `python -m word_guess`
- Ensure `DATABASE_URL` (and Google AI key for hints, if required) are set.

## Scripts

- **Upload words to DB**: `python scripts/raw_data_upload_to_db.py`
- **Query DB**: `python scripts/query_db.py`

Run scripts from the project root after installing the package so `word_guess` is importable.
