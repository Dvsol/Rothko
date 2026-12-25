# AGENTS — how to use the ARVETTE video tool

You are an agent taking over video production for the **ARVETTE** watch
channel. Everything you need is in this repo (branch
`arena/3801b108-rothko`). Read this file fully, then run the tests,
then produce. Do not improvise a different style: the style is the
product.

## Where the tool is

| What | Path |
|---|---|
| Top-level entry point | `arvette.py` (or `python3 -m rothko …`) |
| HTTP server (use this if you cannot run shell) | `python3 -m rothko.server --host 0.0.0.0 --port 8000` |
| Machine manifest | `tool.json` |
| Channel config (voice, specs, boilerplate) | `config/arvette_channel.json` |
| The style, with evidence | `docs/01_EXACT_PRINCIPLES.md` (P01–P18) |
| Editing spec (shots, grade, mix) | `docs/02_EDITING_SPEC.md` |
| Script rules | `docs/03_SCRIPT_SYSTEM.md` |
| Templates | `templates/listicle_16.json`, `templates/essay_6acts.json` |
| Worked example (finished pilot) | `examples/arvette_pilot.json` → `out/arvette_pilot/` |
| First real episode | `episodes/001-7000-fake-rolex.json` → `out/001-7000-fake-rolex/` |
| Dashboard | `index.html` (served at `/`) |

## Quickstart (verify your setup)

```bash
python3 -m unittest discover -s tests -v          # 11+ tests, must pass
python3 arvette.py timing examples/arvette_pilot.json
python3 arvette.py check  examples/arvette_pilot.json
python3 arvette.py build  examples/arvette_pilot.json --out out/arvette_pilot \
        --thumbnail "FAKE\nROLEX\nEXPOSED"
```

No dependencies beyond Python 3.10+ stdlib. `ffmpeg` is needed only to
*execute* a generated `render.sh`, never to build a package.

## HTTP access (for agents without shell)

```bash
python3 -m rothko.server --host 0.0.0.0 --port 8000 &
curl localhost:8000/health                 # {"status":"ok", ...}
curl localhost:8000/api/tool               # manifest
curl localhost:8000/api/templates          # both blank templates
curl -X POST localhost:8000/api/build -H 'Content-Type: application/json' \
  -d '{"episode": <episode object>, "wpm": 142, "thumbnail": "FAKE\\nROLEX\\n$7,000"}'
# -> builds out/api/<slug>/ and returns QC summary + chapters as JSON
# Static artifacts are then fetchable: /out/api/<slug>/shotlist.csv etc.
```

## Episode JSON contract

```json
{"title": "...", "format": "listicle", "channel": "ARVETTE",
 "segments": [{"id": "01", "title": "1-4 words",
   "narration": "spoken script, 100-130 words (listicle) or 350-550 (essay act)",
   "source": "VERIFY: publication/court/auction + date + URL",
   "visual": "hero visual idea", "on_screen_text": ""}]}
```

## Production loop (per episode)

1. Choose format from `templates/`; copy to `episodes/<nnn>-<slug>.json`.
2. Research each segment to its `source` field. **Never invent a price,
   date or incident and present it as verified.** If a number is a
   class/example rather than a documented case, the narration must say
   so ("suppose…", "cases of… have been reported").
3. Write to the blueprint in `docs/03_SCRIPT_SYSTEM.md`.
4. `python3 arvette.py check` → fix all ERRORs; `timing` → every
   segment inside 42–56 s (listicle). Fix the *words*, not voice speed.
5. Voice: calm male US, 142 wpm, one WAV per segment
   (`config/arvette_channel.json`) if a TTS step is available to you.
6. `python3 arvette.py build … --thumbnail "L1\nL2\nL3"` (≤3 words).
7. Assets: one 16:9 JPG per `shotlist.csv` row at `assets/shot_NNN.jpg`.
   Log licence + credit for **every** asset (pinned-comment list).
   No real photo → AI illustrative visual + keep the AI disclosure
   boilerplate. Never fabricate an archival document or a real
   person's likeness.
8. Render: `bash <out>/render.sh` (needs ffmpeg + `voice.wav` +
   `music.wav`) or rebuild the same shotlist in Premiere/CapCut per
   `docs/02_EDITING_SPEC.md`.
9. QC with `docs/06_CHECKLIST.md`; paste chapters; upload SRT;
   pinned comment = credits.

## Hard rules

- Style rules P01–P18 (`docs/01`) are requirements, not suggestions.
- Zero hype phrases; CTA soft and in the final 10% only.
- Alleged ≠ convicted: thefts/frauds in scripts keep their "alleged /
  police said" attribution exactly as in the source.
- If you cannot verify a claim, hedge it in script (P08) or cut it.
