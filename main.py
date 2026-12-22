"""Mosquito one-line entry, revised for sharper precision.

Revision reasoning: a generic buzz is forgettable, so this version
pins an exact 3 a.m. minute, a specific bedroom perch, and a precise
bite spot. The smug turn reframes the bite as a five-star meal the
victim unknowingly served, which is funnier than simple feeding.
Keeping the line at or under 100 characters forces every detail to
earn its place and leaves no room for filler.
"""

import os

LINE = "3:07 a.m. from your bedroom curtain rod, I bit your left ankle—thanks for the five-star buffet."

assert 1 <= len(LINE) <= 100, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
