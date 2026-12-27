"""Optional local API for the same UI published on GitHub Pages."""

import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel, Field

from word_guess.config import get_database_url

app = FastAPI(title="Word Guess Web API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://prayush-gupta.github.io"],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)

WEB_INDEX = Path(__file__).resolve().parents[2] / "docs" / "index.html"


class StartRoundRequest(BaseModel):
    player_name: str = Field(max_length=24)
    max_guesses: int = Field(ge=1, le=15)


class HintRequest(BaseModel):
    word: str = Field(pattern=r"^[A-Z]{2,15}$")
    revealed_letters: list[str] = Field(max_length=26)
    hint_index: int = Field(ge=0, le=2)


@app.get("/")
def serve_ui():
    html = WEB_INDEX.read_text(encoding="utf-8")
    if get_database_url():
        html = html.replace('data-api=""', 'data-api="self"', 1)
    return HTMLResponse(html)


@app.get("/words.js")
def serve_words():
    return FileResponse(WEB_INDEX.with_name("words.js"))


@app.get("/clues.js")
def serve_clues():
    return FileResponse(WEB_INDEX.with_name("clues.js"))


@app.post("/api/round/start")
def start_round(req: StartRoundRequest):
    if get_database_url():
        from word_guess.words_generator import random_from_DB

        for _ in range(5):
            word = random_from_DB()
            if word and word.isascii() and word.isalpha() and 2 <= len(word) <= 15:
                return {"word": word.upper(), "category": "English", "hints": []}
    raise HTTPException(503, "No playable English database words available")


@app.post("/api/round/hint")
def get_hint(req: HintRequest):
    if req.hint_index == 0 and (os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")):
        try:
            from word_guess.hint_generator import ask_for_hint

            hint = ask_for_hint(req.word)
            if hint and req.word.lower() not in hint.lower():
                return {"hint": hint}
        except Exception:
            pass  # Keep the round playable during provider outages.

    # Let the browser use its offline hints without revealing correct letters.
    return {"hint": None}
