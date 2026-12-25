# ARVETTE Production Workflow — one episode, start to upload

An AI (or a human+AI pair) runs the same 8 steps every episode.
Estimated: research+script is 60% of the work — exactly as it should be.

## 1. Pick the format & promise
Listicle (16 traps, 13 min) **or** essay (one person/watch, 24 min).
Write the title first (`docs/04`) — the title is the promise the hook
must pay off. Copy `templates/listicle_16.json` or
`templates/essay_6acts.json` to `episodes/<slug>.json`.

## 2. Research to source-field standard
For every segment: one primary source (auction result, court record,
regulator statement, named publication) + one fairness source (the
brand's/dealer's own words). Fill each segment's `source` field.
Mark anything single-sourced — it becomes a hedge in the script (P08),
never a stated fact.

## 3. Write to the blueprint
`docs/03_SCRIPT_SYSTEM.md`. Listicle segment = 100–130 words. Essay act
= 350–550 words. Say the title fragment first in every segment.

## 4. Lint & time
```bash
python3 -m rothko check   episodes/<slug>.json
python3 -m rothko timing  episodes/<slug>.json
```
Fix ERRORs. Segments outside 42–56 s (listicle) get trimmed/expanded
*in the text*, not by speeding the voice.

## 5. Voice (calm male US, 142 wpm)
Generate **one WAV per segment** with the ARVETTE voice profile
(`config/arvette_channel.json`). Direct: numbers crisp, pause before
the aphorism, lift on question hinges. Concatenate segments with the
music bed underneath — or let `render.sh`/your editor do it.

## 6. Build the edit package
```bash
python3 -m rothko build episodes/<slug>.json --out out/<slug> \
        --thumbnail "FAKE\nROLEX\nEXPOSED"
```
You now have `shotlist.csv` (what picture, which motion, which words),
`captions.srt`, `chapters.txt`, `render.sh`, `thumbnail.svg`,
`qc_report.md`.

## 7. Assets + render
- For each shot row, place a 16:9 JPG at `assets/shot_001.jpg` … in the
  order given (CC-licensed photo, own macro, or disclosed AI visual —
  log the credit/licence as you go).
- Drop in `voice.wav` + a royalty-free music loop as `music.wav`.
- `bash out/<slug>/render.sh` (ffmpeg) **or** rebuild the same shotlist
  manually in Premiere/CapCut (`docs/02`). The shotlist is the edit
  either way — the render tool is interchangeable.

## 8. QC, then upload
Run `docs/06_CHECKLIST.md` against `qc_report.md`. Upload with:
chapters pasted, SRT attached, credits pinned, description boilerplate
from `config/`, thumbnail from step 6 (3-word test at small size).

## The AI's job vs your job
The pipeline generates timing, shotlists, captions, chapters, render
commands and checks **shape**. Verification of facts, voice performance
taste, photo licensing and final taste calls stay with a human — that
division is exactly how the reference channels keep their credibility
(P07/P08) while producing at faceless-channel speed.
