"""SRT caption generator.

Style decision (P14): clean sentence-case chunks of 8-10 words, max two
lines, timed proportionally to word position — uploaded to YouTube as a
caption track and optionally burned in. NEVER karaoke word-by-word
highlighting: that is short-form style and breaks this documentary feel.
"""
from __future__ import annotations

from .timing import estimate_seconds

WORDS_PER_CUE = 9


def _srt_ts(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def build_cues(episode, wpm: int = 142, words_per_cue: int = WORDS_PER_CUE):
    cues = []
    cursor = 0.0
    for seg in episode.segments:
        dur = estimate_seconds(seg.narration, wpm)
        words = seg.narration.split()
        seg_start = cursor
        for i in range(0, len(words), words_per_cue):
            chunk = words[i:i + words_per_cue]
            start = seg_start + (i / max(len(words), 1)) * dur
            end = seg_start + ((i + len(chunk)) / max(len(words), 1)) * dur
            cues.append((start, end, " ".join(chunk)))
        cursor += dur
    return cues


def to_srt(cues) -> str:
    lines = []
    for idx, (start, end, text) in enumerate(cues, 1):
        lines.append(f"{idx}\n{_srt_ts(start)} --> {_srt_ts(end)}\n{text}\n")
    return "\n".join(lines)
