"""ARVETTE watch-channel production system.

Replicates the editing/script system reverse-engineered from:
- Watch Simple, "16 Watch Scams That Fool Even Experts" (04B6IjUhFRA, 13:00)
- The Swiss Explainer, "Clint Eastwood: Inside The Watch Collection..."
  (zouT-j7zq4Y, 24:35)

Stdlib only. See docs/01_EXACT_PRINCIPLES.md for the evidence base.
"""

__version__ = "1.1.0"
CHANNEL = "ARVETTE"
WORDS_PER_MINUTE = 142  # calm male US documentary pace (measured target)
FPS = 25
