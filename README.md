# Word Guess

[Play Word Guess](https://prayush-gupta.github.io/Word-Guess/) · [How to play](#how-to-play) · [Run locally](#run-locally) · [Refresh the word list](#refresh-the-word-list) · [All projects](https://prayush-gupta.github.io/)

Guess a word or phrase one letter at a time. Play with **15,812 English entries across 14 categories** in your browser, or run the Python game in a terminal.

![An animal puzzle with two E tiles revealed, one miss and a habitat clue](docs/preview.png)

## How to play

1. Choose a name and a miss limit from 1 to 15. Try **5 • Classic** and **Animals** for a first round. Leave the backend URL blank.
2. Type a letter or tap the on-screen keyboard. Every matching tile flips over. Only distinct wrong letters cost a guess.
3. Tap **Hint** or press `~` for an indirect clue. Guess two new letters before requesting another hint. Up to three hints are available per round. Crossed-out amber keys are ruled out for free.
4. Solve the puzzle before you run out of guesses. Press Enter after a round to play again. Select your name to change categories.

Spaces, digits and punctuation appear automatically. Guess **E** to reveal **É**. Stats show the current player's results from the last 50 rounds stored in this browser.

## Choose a category

**All categories** shuffles the 14 categories, visits each once, then reshuffles. Each round picks a random entry from its category. Choose a specific category to stay in it.

| Category | Entries | Category | Entries |
| --- | ---: | --- | ---: |
| Five-letter words | 14,855 | Sports | 71 |
| Countries | 191 | Internet slang | 48 |
| World capitals | 191 | Programming languages | 47 |
| Animals | 118 | Birds | 35 |
| Games | 87 | Console games | 8 |
| Companies | 78 | Mobile games | 8 |
| Software | 72 | PC games | 3 |

## Run locally

| Version | Word source | Hints | Results |
| --- | --- | --- | --- |
| [Browser game](https://prayush-gupta.github.io/Word-Guess/) | Bundled English snapshot | Up to three offline clues | Browser storage |
| Local FastAPI server | Configured database, with browser fallback | Offline clues, with optional Gemini for missing first clues | Browser storage |
| Python terminal | Database, fruit API or random word API | Optional Gemini | SQLAlchemy |

### Browser

Download the [repository](https://github.com/prayush-gupta/Word-Guess) and open `docs/index.html` with `docs/words.js` and `docs/clues.js` alongside it. The game works offline with system fonts. If the word file is missing, **Backup bank** indicates that only the original 18 puzzles are available.

To serve the game at [localhost:8080](http://localhost:8080/), run this command from the project root.

```sh
python3 -m http.server 8080 --directory docs
```

### Python terminal

Use Python 3.11 or newer and [uv](https://docs.astral.sh/uv/). On macOS or Linux, run the following from the project root.

```sh
uv sync
export DATABASE_URL=sqlite:///word_guess.db
uv run word-guess
```

The terminal creates tables on startup. Choose **Anything** or **Fruits** for an online round with an empty database. Choose **Local DB** when the word table is populated. Run `uv run python scripts/query_db.py` to check row counts. Set `GEMINI_API_KEY` or `GOOGLE_API_KEY` in the shell for AI hints.

### Optional FastAPI server

```sh
export DATABASE_URL=sqlite:///word_guess.db
uv run --extra web uvicorn word_guess.web_server:app
```

Open [the local game](http://127.0.0.1:8000/) or [interactive API docs](http://127.0.0.1:8000/docs). The server selects English words of 2–15 ASCII letters from the database. The category picker applies to standalone play. Clear the backend URL in player settings to switch back.

Keep API keys on the server. Use only a trusted HTTPS backend with the hosted game. Add authentication and rate limits before exposing paid hint requests publicly.

## Refresh the word list

The [import script](scripts/raw_data_upload_to_db.py) identifies the original source as the [KushCreates Random Words API](https://random-words-api.kushcreates.com/api). The browser uses a static snapshot of the same English rows used by the terminal's database mode.

Run the [exporter](scripts/export_words.py) against a populated SQLite database. It uses only the Python standard library.

```sh
python3 scripts/export_words.py /path/to/word_guess.db
```

The exporter opens SQLite read-only and selects only `category` and `word` from `master_words_kushcreates` where `language = 'en'`. It writes [docs/words.js](docs/words.js). Player records and credentials stay out of the export. The word list is public and inspectable in the browser.

GitHub Pages publishes `/docs` from the default branch, `2026-02-06-dcn8`. Review the generated file, update the counts above and in the page metadata if needed, then push the changes to refresh the live game.

## How hints work

The standalone game uses [bundled clues](docs/clues.js) without sending guesses or answers to an AI service. Themed entries use context such as habitats, geography or common uses. Five-letter entries use broad meanings or parts of speech where available. A word with multiple meanings may have a clue for just one sense.

The bank covers 13,922 entries. The remaining 1,890 use a QWERTY keyboard pattern as their first clue. When written clues run out, hints can eliminate unused wrong letters while leaving at least two incorrect choices. Refreshing the word list does not overwrite the clue bank.

Clues were written and grouped using [Princeton WordNet 3.0](docs/wordnet-license.txt), [English Wiktionary contributors](https://en.wiktionary.org/) via the [Wiktionary dictionary dataset](https://github.com/WhiteHades/wikitionary-dictionary-json) and [Countries by mledoze](https://github.com/mledoze/countries). The Wiktionary-derived classifications are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) and the adapted geography data under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/).
