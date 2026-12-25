# ARVETTE — The Exact Principles (forensic breakdown)

Reverse-engineered from the two reference videos you supplied:

| | A — Listicle | B — Essay |
|---|---|---|
| Video | **Watch Simple — "16 Watch Scams That Fool Even Experts"** | **The Swiss Explainer — "Clint Eastwood: Inside The Watch Collection of Hollywood's LAST Cowboy"** |
| URL | youtube.com/watch?v=04B6IjUhFRA | youtube.com/watch?v=zouT-j7zq4Y |
| Runtime | 13:00 | 24:35 |
| Structure | 16 numbered chapters | 6 acts, one story |
| Voice | Calm faceless AI/US documentary narration | Same calm measured explainer voice |
| Imagery | Photos/video (CC Wikimedia/Pixabay per description, cropped/resized) + AI-enhanced visuals (disclosed) | Photos/film stills + continuous music bed (`[music]` throughout transcript) |

> **Honesty note on "exactly":** script, timing, chapters, titles and
> description boilerplate below are **verified** from the videos'
> transcripts/metadata. Visual/mix settings are a **reconstruction spec**
> (P14–P17) built to reproduce the same feel from the format evidence
> (photo-led montage, no presenter, continuous music). Render one pilot,
> compare side-by-side with a reference, then lock the spec. That is how
> "exactly" is achieved in practice.

---

## P01 — Hook in the first 45 seconds: paradox + concrete fact + open loops

**A (listicle)** opens mid-scene, no intro: *"In November 2021, a 1957
Omega Speedmaster went under the hammer at Phillips in Geneva… It sold
for more than 3.1 million."* Date, place, price — in the first 3 sentences.

**B (essay)** opens with a paradox, then promises three payoffs:

1. *"Clint Eastwood built a legend on saying as little as possible, yet
   the watch you'd spot on his wrist for decades was one of the loudest
   Rolexes of the 70s."* (paradox)
2. *"…a watch sold under his name at a Spanish auction went for
   thousands less than its estimate."* (money loop)
3. *"And the most famous watch in any of his films never touched his
   wrist at all. Both stories end in the same place."* (mystery loop)

**ARVETTE rule:** Sentence 1 = contrast or shocking concrete fact.
Sentences 2–4 = one specific number/date. By 0:45 the viewer must hold
at least one unanswered question.

## P02 — The metronome: every listicle segment is 42–56 seconds

Verified from A's published chapters (16 segments, 13:00):

| Segment | 0:00 Frankenwatch **56s** | 0:56 Superclone **51s** | 1:47 Auction Trick **49s** | 2:36 In-House **46s** |
|---|---|---|---|---|
| 3:22 Swiss Made **42s** | 4:04 Waiting List **43s** | 4:47 Rented Rolex **53s** | 5:40 Vanishing Dealer **50s** |
| 6:30 Stolen Legend **47s** | 7:17 Free Watch **44s** | 8:01 Fake Sale **46s** | 8:47 Borrowed Birthday **56s** |
| 9:43 Needle-Free Smartwatch **47s** | 10:30 Roadside Rolex **45s** | 11:15 Safe Investment **49s** | 12:04 Secret Signature **56s** (incl. outro) |

Average **48.8s ≈ 100–130 spoken words at 142 wpm.** Our `rothko.timing`
module enforces exactly this window; the pilot (`examples/arvette_pilot.json`)
passes it segment-by-segment.

## P03 — Runtime targets are fixed, not improvised

Listicle **12–14 min** (16 × ~49s). Essay **22–26 min** (6 acts ×
150–240s). Write to the clock *before* voicing; never "edit it down later".

## P04 — The chapter title is a spoken fragment, 1–4 words

*"The Frankenwatch." "The Super Clone." "In-house."* — a fragment, not a
sentence, spoken first, shown on screen, held ~1.2–1.8s, then the scene
begins. It is a pattern interrupt every ~49 seconds. Essay acts use the
same device sparingly.

## P05 — One concrete number per segment

3.1 million francs · $1,704 · $351,000 · 60%, not 100 · 1,700 watches ·
$950,000 budget, $50,000 under. Numbers are always **specific** (never
"a lot", "very expensive") and usually trigger the on-screen data card.

## P06 — Every segment ends on an aphorism, then hard cut

The last 1–2 sentences of each A-segment are a standalone lesson:

- *"It was never really one watch. It was a collection of parts."*
- *"They just hide them where you never look."*
- *"The monthly payments were never the profit. They were the bait."*
- *"The story is the real product here. The watch is just the prop."*

Short (≤14 words), second person or verdict voice, then **cut to the
next title**. No filler bridge. Our linter (`P06-APHORISM`) flags endings
that ramble.

## P07 — Sources are named out loud, mid-sentence

*"the Wall Street Journal revealed…", "Yahoo Finance reported…", "Wired
published a test…", "a court ruled…", "Rolex answered with a rare public
statement…"* Attribution is woven into the story, never a footnote dump.
Every ARVETTE segment carries a `source` field that must be verified
before voicing (the linter warns if it's empty).

## P08 — Fairness + hedging is the credibility engine

Both videos give the other side, every time: Omega's president ("we
simply wanted the watches for our museum"), Rolex's statement, TAG
Heuer's CEO regret. And B constantly marks the edge of knowledge:

- *"I'd keep the gift as a lovely possibility, not a fact."*
- *"That's a single source, so I'd treat it as a hint rather than a rule."*
- *"How many watches did he own? The truthful answer is that nobody
  outside his family knows. What the record shows is…"*

**ARVETTE rule:** one fairness beat or hedge per segment minimum. Saying
what you *don't* know is what makes the facts believable.

## P09 — Speak to "you" in every segment

*"You walk into a Rolex boutique with the money in your pocket…"*,
*"If collectors named a watch after you…"* Second person turns a lecture
into a warning to the viewer personally.

## P10 — Opinion is sparing and labelled

First person appears as marked verdicts only — *"To me, that contrast is
half the charm." "My reading is that the newer version…" "I love that
result because it settles a question…"* — roughly one per segment. Never
narrate the whole video as "I think".

## P11 — Questions are hinges; one comment question, placed, not begged

Segment turns are launched by a question (*"So how did a man known for
plain, rugged clothes end up with it?"*). B plants its single audience
question at ~35% — *"If collectors named a watch after you, which watch
should carry your name? The comments are open for your pick and for one
sentence on why."* Specific, answerable in one sentence, mid-video.

## P12 — CTA is soft, late, and last

No subscribe ask in the first 70%. B's entire close: synthesis →
*"Subscribe, and the next one will be waiting for you"* → comment prompt
→ *"if this tribute was worth your time, a like helps…"* → *"Thank you
for watching."* **Nothing after thank-you.** The linter flags early CTAs.

## P13 — Zero hype language

Calm sentences of 8–18 words. No "smash that like button", no
"you won't believe", no shouting, no slang, no exclamation stacks.
Excitement comes from the *facts escalating*, not the voice.

## P14 — Captions: clean chunks, never karaoke (reconstruction spec)

Sentence-case chunks of 8–10 words, ≤2 lines, uploaded as YouTube SRT
(`rothko.captions` generates this). Word-by-word highlight captions are
short-form style; they would break this documentary feel on sight.

## P15 — Visual rhythm: one idea per 3–5s shot, slow motion on stills

Photo-led montage (A's description confirms cropped/resized photos +
AI-enhanced visuals). Rotate shot types — hero close-up → archive photo
→ detail crop → location → movement/document → data card — **never the
same type twice in a row** (our EDL generator enforces this). Stills move
slowly: push-in 100%→108% for emphasis, pull-back for reveals, gentle
pan for places. Hard cuts on narration beats; a short crossfade only at
chapter titles. No shake, no whip-zooms, no animated stickers.
See `docs/02_EDITING_SPEC.md`.

## P16 — Music is a continuous bed; voice mix is broadcast-clean

B's transcript carries `[music]` markers throughout — one low bed under
the whole film, swelling only at reveals/the close, ducked well under
the voice. Spec: voice −16 LUFS integrated, music ≈ −30 LUFS under
voice (see `config/arvette_channel.json`). Silence is used as punctuation
before aphorisms, never as empty gaps.

## P17 — Title + thumbnail sell one trap, in ≤3 words

A: number + threat — *"16 Watch Scams That Fool Even Experts."*
B: person + promise — *"Inside The Watch Collection of Hollywood's LAST
Cowboy."* Thumbnail: one hero watch, one human/context cue, ≤3 huge
words. Formula + generator in `docs/04_THUMBNAIL_TITLE_SEO.md`.

## P18 — Paperwork is part of the style

Chapters on every video (first at 0:00), pinned comment with every photo
credit/licence, AI-media disclaimer in the description (A carries one
verbatim-style), independent-channel disclaimer. It signals the same
trustworthiness as the narration. Boilerplate lives in
`config/arvette_channel.json`.
