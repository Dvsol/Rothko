"""Shot-list / EDL generator.

Turns a script into the exact cutting rhythm of the reference videos:
one visual idea every 3-5 seconds, cut on sentence/clause boundaries,
shot types rotating (never the same type twice in a row), slow push-in
for emphasis, pull-back for reveals, data card only when the narration
states a number, price, date or percentage.

Output rows map 1:1 to assets/shot_001.jpg, shot_002.jpg, ... which the
ffmpeg renderer (rothko/ffmpeg_spec.py) consumes in order.
"""
from __future__ import annotations

import csv
import io
import re

from .script_check import split_sentences
from .timing import estimate_seconds, fmt_tc

NUMBER_RE = re.compile(r"(\$|€|£|%|\b\d[\d,\.]*\b)")

# Rotation cycle. Index 0 is the hero; data cards are forced by content,
# otherwise the cycle advances and never repeats back-to-back.
SHOT_CYCLE = [
    ("hero_watch_closeup", "push_in", "Macro watch shot, slow push-in 100%->108%."),
    ("archive_photo", "pull_back", "Dated photo / person in context, slow pull-back reveal."),
    ("detail_crop", "push_in", "Crop of one detail named in the narration (bezel, engraving, clasp)."),
    ("context_location", "pan_right", "Place named in the line (boutique, auction room, airport), slow pan."),
    ("movement_or_document", "push_in", "Movement, catalogue, court/report document crop."),
]

FIELDNAMES = ["shot", "start_tc", "end_tc", "start_s", "duration_s",
              "segment", "shot_type", "motion", "on_screen_text",
              "narration", "asset"]


def _clause_units(sentence: str, max_words: int = 9) -> list[str]:
    """Split a >5s sentence at clause boundaries so no shot runs long.

    Cuts only after commas/semicolons (or before and/but/while as a last
    resort) — never mid-phrase. Short sentences pass through untouched,
    which keeps the reference style: most shots are 1-2 short sentences.
    """
    words = sentence.split()
    if len(words) <= max_words:
        return [sentence]
    clauses = re.split(r"(?<=[,;])\s+", sentence)
    units: list[str] = []
    buf: list[str] = []
    for clause in clauses:
        if len(clause.split()) > max_words:
            if buf:
                units.append(" ".join(buf))
                buf = []
            # Last resort: split an over-long clause at a conjunction
            # near the middle, else hard-split every max_words words.
            tokens = clause.split()
            cut = None
            for i in range(len(tokens) // 3, 2 * len(tokens) // 3):
                if tokens[i].lower().strip(",") in {"and", "but", "while"}:
                    cut = i
                    break
            if cut:
                units.append(" ".join(tokens[:cut]))
                buf = [" ".join(tokens[cut:])]
            else:
                for i in range(0, len(tokens), max_words):
                    piece = " ".join(tokens[i:i + max_words])
                    if i + max_words < len(tokens):
                        units.append(piece)
                    else:
                        buf = [piece] if piece else []
            continue
        if len(" ".join(buf + [clause]).split()) > max_words and buf:
            units.append(" ".join(buf))
            buf = [clause]
        else:
            buf.append(clause)
    if buf:
        units.append(" ".join(buf))
    return [u.strip().lstrip("=").strip() for u in units if u.strip()]


def _motion_for(shot_type: str, idx: int) -> tuple[str, str]:
    base = SHOT_CYCLE[idx % len(SHOT_CYCLE)]
    if shot_type == "data_card":
        return ("data_card", "static",
                "Full-frame dark card, ONE big number only (price/date/%).")
    return base[0], base[1], base[2]


def build_shots(episode, wpm: int = 142, shot_target_s: float = 4.0) -> list[dict]:
    shots: list[dict] = []
    cursor = 0.0
    cycle_idx = 0
    for seg in episode.segments:
        # Group sentences into 3-5s chunks (target 4s), cut only at sentence ends,
        # except a long sentence is allowed to run to ~6s rather than cut mid-line.
        chunk_texts: list[str] = []
        buf: list[str] = []
        units: list[str] = []
        for sent in split_sentences(seg.narration):
            units.extend(_clause_units(sent))
        for sent in units:
            buf_dur = estimate_seconds(" ".join(buf), wpm) if buf else 0.0
            new_dur = estimate_seconds(sent, wpm) + buf_dur
            # Greedy closest-to-target: flush early rather than overshoot
            # past ~5s, so shots land in the 3-5s window (P15).
            if buf and buf_dur >= 2.5 and new_dur > 5.0:
                chunk_texts.append(" ".join(buf))
                buf = [sent]
            else:
                buf.append(sent)
                if estimate_seconds(" ".join(buf), wpm) >= shot_target_s:
                    chunk_texts.append(" ".join(buf))
                    buf = []
        if buf:
            chunk_texts.append(" ".join(buf))
        # Never end a segment on a sub-2s fragment shot: fold it back
        # into the previous chunk — unless that would create a >6.5s
        # hold, in which case a short closing punch shot is better.
        # (Pop into a variable first: `x[-2] = x[-2] + x.pop()` stores
        # into the wrong slot after the pop — a real bug, now tested.)
        while len(chunk_texts) > 1 and estimate_seconds(chunk_texts[-1], wpm) < 1.8:
            merged_s = (estimate_seconds(chunk_texts[-2], wpm)
                        + estimate_seconds(chunk_texts[-1], wpm))
            if merged_s > 6.5:
                break
            tail = chunk_texts.pop()
            chunk_texts[-1] = chunk_texts[-1] + " " + tail

        for ci, text in enumerate(chunk_texts):
            dur = estimate_seconds(text, wpm)
            if NUMBER_RE.search(text) and ci % 2 == 1:
                shot_type, motion, note = _motion_for("data_card", cycle_idx)
            else:
                shot_type, motion, note = _motion_for("cycle", cycle_idx)
                cycle_idx += 1
            on_screen = ""
            if ci == 0:
                on_screen = seg.on_screen_text or seg.title.upper()
            shots.append({
                "shot": f"{len(shots)+1:03d}",
                "start_tc": fmt_tc(cursor),
                "end_tc": fmt_tc(cursor + dur),
                "start_s": round(cursor, 2),
                "duration_s": round(dur, 2),
                "segment": seg.title,
                "shot_type": shot_type,
                "motion": motion,
                "note": note,
                "on_screen_text": on_screen,
                "narration": text,
                "asset": f"assets/shot_{len(shots)+1:03d}.jpg",
            })
            cursor += dur
    return shots


def shots_to_csv(shots: list[dict]) -> str:
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=FIELDNAMES, extrasaction="ignore",
                            lineterminator="\n")
    writer.writeheader()
    for s in shots:
        writer.writerow(s)
    return out.getvalue()
