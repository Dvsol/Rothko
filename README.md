# ARVETTE — Watch Channel Production System

A complete, reusable system that replicates the editing style of two
reference videos **exactly in structure and timing**, for the
**ARVETTE** watch channel (calm male US narrator):

- **Watch Simple — "16 Watch Scams That Fool Even Experts"** ([04B6IjUhFRA](https://youtu.be/04B6IjUhFRA), 13:00) → the **listicle** template
- **The Swiss Explainer — "Clint Eastwood: Inside The Watch Collection of Hollywood's LAST Cowboy"** ([zouT-j7zq4Y](https://youtu.be/zouT-j7zq4Y), 24:35) → the **essay** template

Start with **`index.html`** (visual dashboard) or `docs/01_EXACT_PRINCIPLES.md`
(the P01–P18 principles with evidence). Then produce an episode in 3 commands:

```bash
python3 -m rothko timing examples/arvette_pilot.json   # check the 42-56s metronome
python3 -m rothko check  examples/arvette_pilot.json   # lint script vs P01-P13
python3 -m rothko build  examples/arvette_pilot.json --out out/arvette_pilot \
        --thumbnail "FAKE\nROLEX\nEXPOSED"              # shotlist, SRT, chapters, render.sh, thumbnail, QC
```

No dependencies (Python 3.10+ stdlib). Optional render needs `ffmpeg`.

## Where the video tool is (for another agent)

The tool lives **in this repo** — there is no external service:

- CLI: `arvette.py` at the root, or `python3 -m rothko <timing|check|build> …`
- HTTP: `python3 -m rothko.server --host 0.0.0.0 --port 8000` → dashboard at `/`,
  `GET /health`, `GET /api/tool`, `GET /api/templates`,
  `POST /api/build` (episode JSON in, QC summary + chapters out)
- Contracts: **`AGENTS.md`** (read-me-first for agents) and **`tool.json`** (machine manifest)
- First episode: `episodes/001-7000-fake-rolex.json` → package in `out/001-7000-fake-rolex/`

An agent with shell access clones branch `arena/3801b108-rothko` and runs
`python3 arvette.py build …`. An agent without shell only needs the HTTP
server above. Full loop (research → script → voice → assets → render → QC)
is in `AGENTS.md` + `docs/05_PRODUCTION_WORKFLOW.md`.

## What you get per episode

| File (from `build`) | What it is |
|---|---|
| `shotlist.csv` | Every 3–5 s shot: timecode, type, motion, on-screen text, exact words, `assets/shot_NNN.jpg` |
| `captions.srt` | Clean 8–10-word caption cues (no karaoke) for YouTube |
| `chapters.txt` | `0:00 …` chapter list, ready to paste |
| `render.sh` | ffmpeg render: 1080p25 slow-zoom stills, locked warm grade, −16 LUFS voice over ducked music, chapter titles |
| `thumbnail.svg` | 1280×720 thumbnail starting point (watch right, ≤3 words, ARVETTE mark) |
| `qc_report.md` + `timing.json` | Segment timings + P01–P13 lint results |

## Repo map

```
config/arvette_channel.json   Voice, master spec, description boilerplate (single source of truth)
docs/01_EXACT_PRINCIPLES.md   P01-P18 with timestamp evidence from both videos
docs/02_EDITING_SPEC.md       Shot rhythm, motion, grade, mix, captions
docs/03_SCRIPT_SYSTEM.md      Segment blueprint, sentence rules, openings/closings
docs/04_THUMBNAIL_TITLE_SEO.md Title formulas, thumbnail spec, description skeleton
docs/05_PRODUCTION_WORKFLOW.md 8-step episode pipeline
docs/06_CHECKLIST.md          Per-episode sign-off checklist
templates/listicle_16.json    16-segment / 13-min template
templates/essay_6acts.json    6-act / 24-min template
examples/arvette_pilot.json   8-segment demo episode, in voice, all segments in the 42-56s window
rothko/                       timing, script linter, EDL, captions, ffmpeg, thumbnail, CLI, server.py
arvette.py / AGENTS.md / tool.json   Top-level entry point + agent contract + manifest
episodes/001-7000-fake-rolex.json    Episode 001: The $7,000 Fake Rolex That Fooled Collectors (13.6 min, 16 segments, QC clean)
tests/test_rothko.py          14 tests (timing window, lint, shot rotation + reconstruction, build artifacts, HTTP payload build)
index.html / styles.css       ARVETTE style dashboard + timing calculator
out/arvette_pilot/            Pre-built pilot package (shotlist, SRT, chapters, render, thumbnail, QC)
out/001-7000-fake-rolex/      Pre-built Episode 001 package (218 shots, 0 lint errors/warnings)
```

## The style in one paragraph

Faceless, calm, photo-led documentary. Paradox/concrete hook in 45 s →
a metronome of 42–56 s segments (listicle) or 3–4 min acts (essay) →
each unit: fragment title, dated priced scene, named source, fairness
beat, short aphorism ending, hard cut. One visual idea every 3–5 s with
slow push-ins, continuous ducked music, clean captions, soft late CTA.
Full evidence: `docs/01_EXACT_PRINCIPLES.md`.

## Honest limits

Script/timing/chapter evidence is verified from the videos'
transcripts+metadata. Visual/mix settings (`docs/02`) are a
reconstruction spec to match the format's feel — render the pilot,
compare side-by-side with a reference, then lock. Facts in the demo
script must be re-verified against each segment's `source` field before
publishing (see `docs/05` step 2). Style and structure are replicated;
no channel's footage, script wording or branding is copied.

## Tests

```bash
python3 -m unittest discover -s tests -v
```
