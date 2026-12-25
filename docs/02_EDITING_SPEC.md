# ARVETTE Editing Spec (P14–P16 in practice)

One spec for both formats. The **only** difference between listicle and
essay is segment length — the cut rhythm, grade, captions and mix are
identical. That sameness *is* the channel identity.

## Master

| Setting | Value |
|---|---|
| Canvas | 1920×1080, 25 fps, H.264 CRF 18 |
| Audio | AAC 192 kbps; voice −16 LUFS, true-peak −1.5 dB |
| Colour | One locked warm grade for the whole episode (below) |

## Shot rhythm (enforced by `rothko.edl`)

- **Hold each shot 3–5 s** (~7–12 spoken words). Cut on sentence/clause
  boundaries only — never mid-word, never mid-phrase.
- **Rotate types, never repeat back-to-back:**
  1. `hero_watch_closeup` — macro dial/case
  2. `archive_photo` — dated photo, person in context
  3. `detail_crop` — the exact detail being named (bezel, engraving, clasp)
  4. `context_location` — place named in the line
  5. `movement_or_document` — movement, catalogue, report, court record
  6. `data_card` — *only* when the line states a number/price/date/%
- **Chapter first shot** carries the title text (P04), held 1.2–1.8 s.

## Motion on stills (the "expensive documentary" feel)

- `push_in` — scale 100% → 108% across the shot (emphasis / evidence)
- `pull_back` — 108% → 100% (reveals, "step back and see the whole story")
- `pan_right` — slow lateral drift on location/context shots
- `static` — data cards only
- Ease in/out (`zoompan` with per-frame `on` expression does this in the
  generated render — see `rothko/ffmpeg_spec.py`). **Forbidden:** shake,
  whip pans, speed-ramping, meme zooms, animated doodles, stock-video
  people pointing at nothing.

## Cuts & transitions

- **90% hard cuts** on the narration beat (sentence ends, aphorism ends).
- **0.25 s crossfade** only into a new chapter/act.
- **0.3–0.5 s pause** (voice stops, music continues) before each
  segment-closing aphorism lands. This pause is in the voice recording,
  not added in the edit.

## On-screen text — only three kinds, ever

1. Chapter title (1–4 words, centred lower-third, white bold, black edge)
2. Big data proof (one price/date/% — e.g. `$351,000`, `60%`)
3. Name strap on first mention of a person/brand

Nothing else. No subtitles baked word-by-word (P14), no tickers, no
"PART 2!!", no arrows/circles drawn on unless the detail *is* the story
(the engraved "six" exception).

## Colour grade (locked per episode)

From the generated ffmpeg chain: `eq=contrast=1.08:saturation=1.05:
brightness=-0.015` + slight warm shadows (`colorbalance rs=0.04 bs=-0.04`)
+ light vignette (`vignette=PI/6`). Gold/steel must stay rich; photos of
people stay natural. Never change the grade between segments — a
consistent grade across episodes is recognisable branding.

## Voice & music mix (P16)

- Voice: high-pass 80 Hz → gentle compression (3:1) → loudnorm
  `I=-16 TP=-1.5 LRA=11`. Calm male US, 142 wpm (`config/`), recorded
  close and dry — no reverb tail, no DJ processing.
- Music: one continuous royalty-free documentary bed (soft piano/strings),
  looped, faded in over 3 s under the hook, volume ≈ −30 LUFS under
  voice, −6 dB swell *only* at act reveals and the final callback,
  faded out in the last 4 s. Never stop it dead mid-video.
- The generated `render.sh` encodes all of this; in Premiere/CapCut the
  equivalent is: voice track −16 LUFS, music on a second track at
  −28…−32 LUFS with sidechain/ducking off, crossfades only at chapter
  boundaries.

## Two ways to render

1. **AI/automated (this repo):** `python3 -m rothko build episode.json`
   → fill `assets/shot_001.jpg …` per `shotlist.csv`, add `voice.wav` +
   `music.wav`, run `bash render.sh` (needs ffmpeg). Chapter `drawtext`
   titles are generated from the script — edit `FONT=` if needed.
2. **Manual (Premiere/CapCut):** import `shotlist.csv` + `captions.srt`,
   place stills 3–5 s each in the listed order with the listed motion,
   apply the grade + mix above. The shotlist *is* the edit.

## Assets & rights (P18)

- Photos: Wikimedia Commons (note licence per photo) / Pixabay / own
  macro shots. Log **every** credit for the pinned comment.
- No photo? Generate an AI illustrative visual, keep it photoreal and
  generic (a watch macro, a boutique interior), and keep A's disclosure
  line in the description. Never AI-generate a *specific person's face*
  or a fake "archival" document presented as real.
