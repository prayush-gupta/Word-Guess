# Word Guess

A word-guessing game where players guess a random word character-by-character, with optional AI-generated hints.

## Play in a browser

Open [docs/index.html](docs/index.html) in a browser or run
`python3 -m http.server 8080 --directory docs` and visit [localhost](http://localhost:8080/).
Leave the backend URL blank to play with the 18 built-in words and three clues per word.
The page works offline with system fonts. Press a letter or tap the keyboard to guess.
Only misses count against the budget. Press `~` for a clue and Enter after a round to play again.
The browser keeps preferences and the last 50 results across players when storage is available.

### Publish with GitHub Pages

After pushing these changes to the branch you want to publish, open **Settings → Pages**
in the Word-Guess repository. Choose **Deploy from a branch**, select the branch
(currently `2026-02-06-dcn8`) and **/docs**, then save. Once deployed, check
[the game page](https://prayush-gupta.github.io/Word-Guess/) in a fresh browser session.
Only the contents of `docs/` are needed. Keep credentials and databases outside that folder.

### Optional local Python server

From the repository root, run `uv sync --extra web` and then
`uv run --extra web uvicorn word_guess.web_server:app`. Visit
[the local game](http://127.0.0.1:8000/). Export `DATABASE_URL` before starting
to use a populated English word table (see Setup below). The page defaults to
the local API when configured and falls back to the built-in bank if unavailable.
Eligible database words have 2–15 ASCII letters. Set `GEMINI_API_KEY` or
`GOOGLE_API_KEY` on the server to request a first clue from Gemini.
Letter-based clues work without a key. Results stay in the browser.

GitHub Pages serves static files only. To connect it to a separate backend,
use a trusted HTTPS URL in player settings. The server allows requests from
`https://prayush-gupta.github.io`. Keep the example API local unless you add
access controls and rate limits for paid requests.

## Terminal game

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
├── docs/index.html          # Standalone game and GitHub Pages source
├── src/
│   └── word_guess/          # Main package
│       ├── __init__.py      # Version & public API
│       ├── __main__.py      # Entry point (python -m word_guess)
│       ├── config.py        # Settings from environment
│       ├── database.py      # Engine, session, persistence
│       ├── game_engine.py   # Game flow and round logic
│       ├── hint_generator.py
│       ├── user_interaction.py
│       ├── web_server.py    # Optional FastAPI endpoints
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
