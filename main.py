"""Write the mosquito's one line to /output/entry.txt.

Revision v3: v2 had the mosquito parked on the phone charger, biting
the left earlobe and leaving a smug five-stars review. v3 changes the
premise entirely: the mosquito waits on the ceiling-fan blade at
3:12 a.m., bites between the toes, and the turn is that it beat the
alarm the victim set. 94 characters, inside the 100 limit.
"""
import os

LINE = (
    "3:12 a.m., from your ceiling-fan blade I bit between your "
    "toes — you set the alarm, I beat it."
)

assert 1 <= len(LINE) <= 100, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
