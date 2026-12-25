"""CLI: python3 -m rothko build episode.json --out out/my_episode
       python3 -m rothko check episode.json
       python3 -m rothko timing episode.json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .captions import build_cues, to_srt
from .edl import build_shots, shots_to_csv
from .ffmpeg_spec import generate_render_script
from .models import Episode
from .script_check import check_episode, summarize
from .thumbnail import make_thumbnail_svg
from .timing import analyze_episode, fmt_yt


def _chapters_text(analysis: dict) -> str:
    lines = [fmt_yt(s["start"]) + " " + s["title"] for s in analysis["segments"]]
    return "\n".join(lines) + "\n"


def _qc_report(episode, analysis, issues) -> str:
    rows = "\n".join(
        f"| {s['title']} | {s['words']} | {s['seconds']:.0f}s | "
        f"{'OK' if s['in_range'] else 'OUT OF RANGE'} |"
        for s in analysis["segments"])
    issue_lines = "\n".join(f"- {i}" for i in issues) or "- No issues. Clean script."
    return f"""# QC report — {episode.title} ({episode.channel})

- Format: {episode.fmt} | Words: {analysis['total_words']} | Estimated runtime: {analysis['total_seconds']/60:.1f} min at {analysis['wpm']} wpm

| Segment | Words | Seconds | Timing |
|---|---|---|---|
{rows}

## Script lint (principles P01-P18)
{issue_lines}

## Before upload
- [ ] Every factual claim verified against its `source` field
- [ ] Every photo credited (licence + link for the pinned comment)
- [ ] AI-made/enhanced visuals disclosed in the description
- [ ] Chapters pasted from chapters.txt (first chapter at 0:00)
- [ ] docs/06_CHECKLIST.md completed
"""


def cmd_build(args) -> int:
    ep = Episode.load(args.episode)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    analysis = analyze_episode(ep, args.wpm)
    shots = build_shots(ep, args.wpm)
    issues = check_episode(ep, args.wpm)

    (out / "shotlist.csv").write_text(shots_to_csv(shots), encoding="utf-8")
    (out / "captions.srt").write_text(to_srt(build_cues(ep, args.wpm)), encoding="utf-8")
    (out / "chapters.txt").write_text(_chapters_text(analysis), encoding="utf-8")
    (out / "render.sh").write_text(generate_render_script(shots), encoding="utf-8")
    slug = args.thumbnail or "WATCH\nSCAMS\nEXPOSED"
    (out / "thumbnail.svg").write_text(
        make_thumbnail_svg(slug.split("\\n")), encoding="utf-8")
    (out / "timing.json").write_text(
        json.dumps(analysis, indent=2), encoding="utf-8")
    (out / "qc_report.md").write_text(_qc_report(ep, analysis, issues), encoding="utf-8")
    print(f"Built '{ep.title}' -> {out}/")
    print(f"  {len(ep.segments)} segments | {analysis['total_words']} words | "
          f"~{analysis['total_seconds']/60:.1f} min | {len(shots)} shots")
    print(summarize(issues))
    print("  Files: shotlist.csv captions.srt chapters.txt render.sh "
          "thumbnail.svg timing.json qc_report.md")
    return 1 if any(i.level == "ERROR" for i in issues) else 0


def cmd_check(args) -> int:
    ep = Episode.load(args.episode)
    issues = check_episode(ep, args.wpm)
    print(summarize(issues))
    return 1 if any(i.level == "ERROR" for i in issues) else 0


def cmd_timing(args) -> int:
    ep = Episode.load(args.episode)
    a = analyze_episode(ep, args.wpm)
    print(f"{ep.title} — {a['total_words']} words, "
          f"~{a['total_seconds']/60:.1f} min at {args.wpm} wpm")
    for s in a["segments"]:
        flag = "OK " if s["in_range"] else "OUT"
        print(f"  [{flag}] {fmt_yt(s['start']):>5}  {s['seconds']:5.0f}s  "
              f"{s['words']:4d}w  {s['title']}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="rothko", description="ARVETTE episode builder")
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("build", "check", "timing"):
        p = sub.add_parser(name)
        p.add_argument("episode", help="episode JSON (see examples/)")
        p.add_argument("--wpm", type=int, default=142,
                       help="narration pace, words per minute (default 142)")
        if name == "build":
            p.add_argument("--out", default="out/episode")
            p.add_argument("--thumbnail", default=None,
                           help='3 thumbnail lines, e.g. "FAKE\\nROLEX\\nEXPOSED"')
    args = parser.parse_args(argv)
    handler = {"build": cmd_build, "check": cmd_check, "timing": cmd_timing}[args.cmd]
    return handler(args)


if __name__ == "__main__":
    sys.exit(main())
