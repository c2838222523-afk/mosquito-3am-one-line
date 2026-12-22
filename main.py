"""Mosquito one-line entry, revised in two steps.

Revision notes: I wanted the joke to land on precision rather than
generic buzzing, so the line pins an exact 3 a.m. minute, a specific
perch in the bedroom, and an exact bite spot on the ankle bone. The
smug turn is the dodge: the mosquito is not just feeding, it is
enjoying outplaying the swat. Keeping it under 100 characters forces
every detail to earn its place.
"""

import os

LINE = "3:03 a.m.: from your bedroom mirror, I bit your left ankle bone, then smugly dodged your swat."

assert 1 <= len(LINE) <= 100, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
