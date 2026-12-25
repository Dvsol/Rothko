"""Episode / segment data model. Episodes are plain JSON (see examples/)."""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path


@dataclass
class Segment:
    """One chapter (listicle) or act (essay).

    narration: the exact spoken script for this segment.
    source:    where the facts come from (spoken attribution + research note).
    visual:    hero visual idea. The shot-list generator expands this into
               3-5s shots; it does not replace it.
    on_screen_text: the only text allowed on screen for this segment
               (chapter title, a price/date, or a name strap).
    """

    id: str
    title: str
    narration: str
    source: str = ""
    visual: str = ""
    on_screen_text: str = ""


@dataclass
class Episode:
    title: str
    fmt: str = "listicle"  # "listicle" (13 min) or "essay" (24 min)
    channel: str = "ARVETTE"
    segments: list[Segment] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> "Episode":
        return cls(
            title=data["title"],
            fmt=data.get("format", "listicle"),
            channel=data.get("channel", "ARVETTE"),
            segments=[Segment(**s) for s in data["segments"]],
        )

    @classmethod
    def load(cls, path: str | Path) -> "Episode":
        return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "format": self.fmt,
            "channel": self.channel,
            "segments": [asdict(s) for s in self.segments],
        }
