# ARVETTE Script System (P01–P13 in practice)

Write the script first, voice second, pictures third. The edit rhythm is
created by the *writing* — pictures merely follow it.

## The two shapes

**Listicle (13 min):** title-fragment → scene → evidence → twist →
source → aphorism. Repeat 16×. `templates/listicle_16.json`

**Essay (24 min):** paradox hook + 3 teased payoffs → history → fact-check
the origin myth → evidence debate (both sides, your verdict) → dated
photo proof → the rest of the collection (incl. debunking internet
claims) → money/auction → buyer's warnings → callback close.
`templates/essay_6acts.json`

## Sentence rules

1. **One idea per sentence.** 8–18 words. If it needs a comma, it
   probably needs to be two sentences. (B's longest lines still read as
   single calm breaths.)
2. **Numbers are exact and early.** Date + place + price in the first
   three sentences of a segment. Spell small numbers as words
   ("three former employees"), figures as figures ("$351,000").
3. **Name the source in the sentence**, not after it: *"…reported who
   that bidder was"* beats a citation card.
4. **Hedge precisely.** Replace "some say" with the actual state of the
   record: *"Nobody has published the exact model, so I won't pretend
   to know."* Hedges src: `rothko/script_check.py` (`P08-HEDGING`).
5. **Fragments are punctuation.** Title fragments and aphorisms break
   the sentence rhythm on purpose. Use sparingly (twice per segment).
6. **Address "you"** at least once per segment (P09). Opinions get a
   label: *"To me…", "My reading is…", "I'd call that…"* (P10, ≤1/segment).

## Segment blueprint (listicle, ~110 words)

| Beat | Words | Example shape |
|---|---|---|
| 1. Title fragment | 2–4 | *"The rented Rolex."* |
| 2. Cold-open scene | ~35 | Date + place + the offer/claim |
| 3. Escalation | ~35 | What really happened, step by step |
| 4. Twist + source | ~25 | *"Six months later, the Wall Street Journal reported…"* |
| 5. Fairness/hedge | ~10 | *"It's not illegal, just very frustrating."* |
| 6. Aphorism (≤14w) | ~10 | *"The payments were never the profit. They were the bait."* |

## Essay act blueprint (~350–550 words per act)

Hook act ends on the promise triangle. Middle acts alternate
**story → check → verdict**. The evidence act ends with the single
comment question (P11). The money act answers the hook's price tease.
The final act replays the opening's last tease and closes both loops in
one sentence (*"Both stories end in the same place"*).

## Openings that work (steal the shapes, not the words)

1. **Paradox:** *"He built a legend on saying as little as possible,
   yet his watch was one of the loudest…"*
2. **The record price:** date + estimate + actual sale + buyer twist.
3. **The offer:** *"Here's an offer that sounds perfect. Your watch
   sits in a drawer, so lend it to us…"*
4. **The tiny words:** *"Two of the most valuable words in watchmaking
   are printed in tiny letters…"*
5. **The walk-in:** *"You walk into a boutique with the money in your
   pocket, and you still can't buy…"*

## Closings

Listicle closer: theme restated as a rule (*"The truth about a watch is
never in the big letters. It's in the small detail…"*) → one comment
question → soft subscribe → thank-you. Essay closer: synthesis of both
loops → subscribe → comment prompt tied to the subject (*"the film
you're choosing and the watch on your wrist"*) → like-if-worth-it →
thank-you. Nothing after thank-you (P12).

## Voice direction (calm male US, 142 wpm)

Steady pace, slight smile in the tone, emphasis on **numbers and the
twist word only**. Pause 0.3–0.5 s before the aphorism. Slight lift on
question hinges. Never read a source name as a disclaimer — say it like
gossip from a well-informed friend. Generate per-segment WAVs (not one
3,100-word take): if a segment needs a fix, you re-voice 110 words.

## Lint before voicing

```bash
python3 -m rothko check episode.json   # P01-P13 shape checks
python3 -m rothko timing episode.json  # 42-56s/segment? runtime on target?
```

Fix ERRORs, consider WARNs, then record. The linter can't check *truth* —
verification against each segment's `source` field is a human/AI-research
step (P07), and it is not optional.
