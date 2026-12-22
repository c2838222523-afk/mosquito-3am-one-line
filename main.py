"""Write the mosquito's one line to /output/entry.txt.

Revision: v1 was a template any night could use. v2 names a precise
time (3:07 a.m.), a specific perch (the phone charger), and a precise
bite spot (left earlobe), and gives the mosquito a smug reviewer's
voice. 97 characters, inside the 100 limit.
"""
import os

LINE = (
    "3:07 a.m., parked on your phone charger, I bit your left "
    "earlobe — five stars, would haunt again."
)

assert 1 <= len(LINE) <= 100, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
