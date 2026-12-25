"""Script linter — enforces the ARVETTE principles (P01-P18 in
docs/01_EXACT_PRINCIPLES.md) before anything is voiced or edited.

It cannot judge truth. It judges shape: hook, pacing, attribution,
hedging, aphorism endings, no short-form hype, soft late CTA.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

from .timing import RANGES, RUNTIME_TARGETS, estimate_seconds, word_count

ERROR, WARN, INFO = "ERROR", "WARN", "INFO"

# Short-form / hype language that never appears in either reference video.
BANNED = [
    "smash that", "like button", "you won't believe", "you wont believe",
    "mind-blowing", "insane!!!", "omg", "let's gooo", "link in bio",
    "watch till the end", "no way!", "game changer!!!",
]
# Attribution woven into narration (both videos name sources out loud).
ATTRIBUTION = [
    "according to", "reported", "published", "revealed", "said", "told",
    "wrote", "ruled", "announced", "admits", "admitted", "warned",
    "magazine", "court", "regulator", "dealers", "collectors",
]
# Honest hedging — signature of The Swiss Explainer essay.
HEDGES = [
    "as far as anyone", "nobody has", "treat it as", "possibly",
    "believed to", "i won't pretend", "not established", "no record",
    "single source", "i'd be wary", "without a photo",
]
NUMBER_RE = re.compile(r"(\$|€|£|%|\b\d[\d,\.]*\b)")


@dataclass
class Issue:
    level: str
    code: str
    message: str

    def __str__(self) -> str:
        return f"[{self.level}] {self.code}: {self.message}"


def split_sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p.strip() for p in parts if p.strip()]


def check_episode(episode, wpm: int = 142) -> list[Issue]:
    issues: list[Issue] = []
    lo, hi = RANGES.get(episode.fmt, RANGES["listicle"])
    full = " ".join(s.narration for s in episode.segments)
    lower = full.lower()

    # P01 hook: first segment must contain a concrete number/date or a question.
    if episode.segments:
        first = episode.segments[0].narration
        if not (NUMBER_RE.search(first) or "?" in first):
            issues.append(Issue(WARN, "P01-HOOK",
                "Opening segment has no number, date, price or question. "
                "Both reference videos open with a concrete fact + paradox."))

    # Banned hype language anywhere.
    for phrase in BANNED:
        if phrase in lower:
            issues.append(Issue(ERROR, "P13-HYPE",
                f"Banned short-form hype phrase found: '{phrase}'. "
                "ARVETTE voice is calm documentary, never hype."))

    # Per-segment shape.
    for seg in episode.segments:
        dur = estimate_seconds(seg.narration, wpm)
        if dur < lo * 0.8 or dur > hi * 1.2:
            issues.append(Issue(WARN, "P02-TIMING",
                f"'{seg.title}' runs {dur:.0f}s (target {lo:.0f}-{hi:.0f}s). "
                "Trim or expand — the metronome is the style."))
        title_words = len(seg.title.split())
        if title_words > 4:
            issues.append(Issue(WARN, "P04-TITLE",
                f"Chapter title '{seg.title}' is {title_words} words. "
                "Reference titles are 1-4 words ('The Frankenwatch')."))
        sentences = split_sentences(seg.narration)
        if sentences:
            last_words = word_count(sentences[-1])
            if last_words > 14:
                issues.append(Issue(WARN, "P06-APHORISM",
                    f"'{seg.title}' ends with a {last_words}-word sentence. "
                    "End each segment with a short standalone lesson "
                    "(<=14 words), then cut."))
            if not NUMBER_RE.search(seg.narration) and seg.id != episode.segments[0].id:
                issues.append(Issue(INFO, "P05-NUMBER",
                    f"'{seg.title}' contains no number/date/price. "
                    "Reference segments almost always carry one concrete figure."))
        if not seg.source.strip():
            issues.append(Issue(WARN, "P07-SOURCE-FIELD",
                f"'{seg.title}' has no source note. Fill 'source' before voicing."))

    # Attribution + hedging across the episode.
    if not any(a in lower for a in ATTRIBUTION):
        issues.append(Issue(ERROR, "P07-ATTRIBUTION",
            "No spoken attribution found (according to / reported / said...). "
            "Name sources out loud like both reference videos."))
    if not any(h in lower for h in HEDGES):
        issues.append(Issue(INFO, "P08-HEDGING",
            "No hedging phrase found ('treat it as a hint', 'nobody has "
            "established...'). The essay's credibility comes from saying "
            "what the record does NOT show."))

    # Second person + sparing first-person opinion.
    you_count = len(re.findall(r"\byou\b", lower))
    if you_count == 0:
        issues.append(Issue(WARN, "P09-YOU",
            "No direct 'you' in the script. Both videos address the viewer "
            "in every segment ('You walk into a Rolex boutique...')."))
    i_count = len(re.findall(r"\b(i|my|me)\b", lower))
    words = word_count(full)
    if words and i_count / words > 0.03:
        issues.append(Issue(INFO, "P10-OPINION",
            f"First-person is {i_count/words:.0%} of words. Reference videos "
            "use opinion sparingly (~1 'To me...' per segment max)."))

    # CTA must be soft and late (P12).
    cta_positions = [m.start() / max(len(full), 1)
                     for m in re.finditer(r"\bsubscribe\b|\blike\b", lower)]
    if any(p < 0.5 for p in cta_positions):
        issues.append(Issue(WARN, "P12-CTA",
            "Subscribe/like appears before the halfway point. "
            "Reference videos keep CTA soft and in the final 10%."))
    if not cta_positions:
        issues.append(Issue(INFO, "P12-CTA",
            "No subscribe/like CTA found. End with the soft formula: "
            "question for comments, then subscribe, then thank-you."))

    # Total runtime vs format target.
    total_min = estimate_seconds(full, wpm) / 60.0
    tlo, thi = RUNTIME_TARGETS.get(episode.fmt, RUNTIME_TARGETS["listicle"])
    if not (tlo <= total_min <= thi):
        issues.append(Issue(WARN, "P03-RUNTIME",
            f"Estimated runtime {total_min:.1f} min; {episode.fmt} target "
            f"is {tlo:.0f}-{thi:.0f} min at {wpm} wpm."))
    return issues


def summarize(issues: list[Issue]) -> str:
    counts = {ERROR: 0, WARN: 0, INFO: 0}
    for i in issues:
        counts[i.level] += 1
    verdict = "READY TO VOICE" if counts[ERROR] == 0 else "FIX ERRORS FIRST"
    lines = [f"QC: {counts[ERROR]} error(s), {counts[WARN]} warning(s), "
             f"{counts[INFO]} note(s) -> {verdict}"]
    lines += [f"  {i}" for i in issues]
    return "\n".join(lines)
