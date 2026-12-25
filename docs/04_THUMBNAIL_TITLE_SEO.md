# Titles, Thumbnails & Description (P17–P18)

## Title formulas (both proven on the reference channel)

**Listicle:** `[Number] [Noun phrase] That Fool Even [Experts]`
→ *"16 Watch Scams That Fool Even Experts"*
The number promises completeness; "even experts" threatens the viewer's
competence. ARVETTE variants: *"7 Watch Traps That Fool Even Dealers"*,
*"9 Resale Tricks That Fool Even Collectors"*.

**Essay:** `[Person]: Inside The Watch Collection of [Nickname]`
→ *"Clint Eastwood: Inside The Watch Collection of Hollywood's LAST Cowboy"*
 variants: *"[Name]: Inside The Watch Collection of The Man Who…"*.
The colon + "Inside The…Collection" format is instantly recognisable
as this genre.

Rules: ≤60 characters where possible, one promise, no clickbait the
video doesn't pay off (the hook *must* deliver the teased loops — P01).

## Thumbnail spec (1280×720)

Generated starting point: `python3 -m rothko build … --thumbnail "FAKE\nROLEX\nEXPOSED"`
→ `thumbnail.svg` (or build the same layout in any editor).

- **Right 55%:** one hero watch, huge, sharp, gold/steel catching light
- **Left:** one human/context cue (hand on wrist, auction room, person)
- **Text:** max **3 words**, 2 lines, white 900-weight, black outline;
  **one** word in yellow (#f5c542) or red (#c8102e) accent bar
- Small **ARVETTE** wordmark bottom-right (never bigger than the hook words)
- Test at 10% size: if the watch + 3 words don't read instantly, simplify

Faces: this faceless format uses *watch + context*, not a shocked
presenter face. A famous person's real photo (licensed) is the context
cue for essay thumbnails.

## Description skeleton (copy the structure, keep the boilerplate)

```
[1-2 sentence promise of the video, naming the payoffs]

[What the viewer will learn — one clause per payoff]

[timestamp chapters if not using YouTube chapters]

This video is for educational purposes only and is not financial, legal
or medical advice. ARVETTE is an independent channel and is not
affiliated with or endorsed by any of the brands mentioned. All brand
and model names are trademarks of their respective owners.

Disclaimer: Some photos and video materials featured in this content
were created or enhanced using artificial intelligence… (config/)

Image & video credits (cropped/resized; licences: creativecommons.org/
licenses); links to every photo in the pinned comment.
[list every credit + licence]

#watches #rolex #watchscams
```

Verbatim boilerplate lives in `config/arvette_channel.json`
(`description_boilerplate`) so every upload is identical.

## Chapters & pinned comment (P18)

- Paste `chapters.txt` from the build — first line **must** start at
  `0:00` with the first chapter title.
- Pinned comment: photo credits with licence links (A does exactly
  this), plus your one genuine question if the script's comment prompt
  needs a home.
- Upload `captions.srt` as the English (auto-generated edited) track.
