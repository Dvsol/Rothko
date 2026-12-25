"""Thumbnail generator (SVG, 1280x720).

Encodes the click spec shared by both reference titles (P17):
one hero watch right, one human/context cue left, MAX 3 huge words,
white bold text with black outline, one yellow/red accent word,
ARVETTE wordmark small bottom-right. Edit the SVG text, drop a real
watch photo over the placeholder circle in any editor.
"""
from __future__ import annotations

from xml.sax.saxutils import escape


def make_thumbnail_svg(lines: list[str], accent_word: str = "",
                       bg: str = "#14181d") -> str:
    if not lines:
        lines = ["YOUR", "THREE", "WORDS"]
    tspans = []
    y = 250
    for line in lines[:3]:
        words = line.split()
        rendered = []
        for w in words:
            if accent_word and w.lower().strip(".,!") == accent_word.lower():
                rendered.append(
                    f'<tspan fill="#f5c542">{escape(w)}</tspan>')
            else:
                rendered.append(escape(w))
        tspans.append(
            f'<text x="70" y="{y}" font-family="Arial, Helvetica, sans-serif" '
            f'font-size="92" font-weight="900" fill="white" '
            f'stroke="black" stroke-width="3">{ " ".join(rendered) }</text>')
        y += 105
    body = "\n      ".join(tspans)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">
  <rect width="1280" height="720" fill="{bg}"/>
  <rect x="0" y="0" width="1280" height="14" fill="#f5c542"/>
  <!-- PHOTO PLACEHOLDER: paste the hero watch photo here (right 55% of frame) -->
  <circle cx="960" cy="360" r="250" fill="#232a33" stroke="#f5c542" stroke-width="6"/>
  <circle cx="960" cy="360" r="185" fill="#1b2129" stroke="#8a94a3" stroke-width="3"/>
  <text x="960" y="350" text-anchor="middle" font-family="Arial" font-size="34" fill="#8a94a3">WATCH</text>
  <text x="960" y="392" text-anchor="middle" font-family="Arial" font-size="24" fill="#8a94a3">PHOTO HERE</text>
  <rect x="58" y="120" width="230" height="52" fill="#c8102e"/>
  <text x="70" y="158" font-family="Arial" font-size="30" font-weight="bold" fill="white">FAILED?</text>
      {body}
  <text x="1150" y="685" text-anchor="end" font-family="Arial" font-size="36" font-weight="900" fill="white" letter-spacing="4">ARVETTE</text>
</svg>
"""
