"""Write the mosquito's one line to /output/entry.txt.

Revision v5: v4 had the mosquito on the bedside lamp at 3:07 a.m.
biting the left ankle and taking a bow after the victim slapped
themselves. v5 sharpens the turn: the self-slap becomes applause
for the mosquito's solo, keeping the smug voice tighter and the
punchline last. 98 characters, inside the 100-character limit.
"""
import os

LINE = (
    "3:07 a.m. on your bedside lamp, I bit your left ankle; "
    "you applauded my solo by slapping yourself."
)

assert 1 <= len(LINE) <= 100, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
