"""Timing engine — the metronome behind both reference videos.

Measured from the chapter timestamps of 04B6IjUhFRA (16 Watch Scams):
16 segments in 13:00 -> average 48.8s, range 42-56s (~100-130 spoken words
per segment at a calm 142 wpm). The essay format (zouT-j7zq4Y) uses the
same pace in longer acts instead of short chapters.
"""
from __future__ import annotations

from . import WORDS_PER_MINUTE

# Listicle targets (verified range from the reference video's chapters)
LISTICLE_MIN_S, LISTICLE_MAX_S = 42.0, 56.0
LISTICLE_IDEAL_S = 49.0
# Essay targets (acts, not chapters)
ESSAY_MIN_S, ESSAY_MAX_S = 150.0, 240.0

RANGES = {
    "listicle": (LISTICLE_MIN_S, LISTICLE_MAX_S),
    "essay": (ESSAY_MIN_S, ESSAY_MAX_S),
}
RUNTIME_TARGETS = {  # minutes
    "listicle": (12.0, 14.0),
    "essay": (22.0, 26.0),
}


def word_count(text: str) -> int:
    return len(text.split())


def estimate_seconds(text: str, wpm: int = WORDS_PER_MINUTE) -> float:
    """Spoken seconds for a script. Pure word-rate: calm narration at
    142 wpm already includes natural breaths between short sentences."""
    words = word_count(text)
    return words / wpm * 60.0 if words else 0.0


def fmt_tc(seconds: float) -> str:
    """Seconds -> HH:MM:SS:FF timecode at the 25 fps master spec."""
    fps = 25
    total_frames = int(round(seconds * fps))
    frames = total_frames % fps
    total_seconds = total_frames // fps
    s = total_seconds % 60
    m = (total_seconds // 60) % 60
    h = total_seconds // 3600
    return f"{h:02d}:{m:02d}:{s:02d}:{frames:02d}"


def fmt_yt(seconds: float) -> str:
    """Seconds -> m:ss (YouTube chapter format)."""
    total = int(round(seconds))
    return f"{total // 60}:{total % 60:02d}"


def analyze_episode(episode, wpm: int = WORDS_PER_MINUTE) -> dict:
    lo, hi = RANGES.get(episode.fmt, RANGES["listicle"])
    rows = []
    cursor = 0.0
    for seg in episode.segments:
        dur = estimate_seconds(seg.narration, wpm)
        rows.append(
            {
                "id": seg.id,
                "title": seg.title,
                "words": word_count(seg.narration),
                "seconds": round(dur, 1),
                "start": round(cursor, 1),
                "in_range": lo <= dur <= hi,
            }
        )
        cursor += dur
    return {
        "format": episode.fmt,
        "wpm": wpm,
        "total_seconds": round(cursor, 1),
        "total_words": sum(r["words"] for r in rows),
        "segments": rows,
    }
