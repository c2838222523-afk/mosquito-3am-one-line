"""First draft: generic 3 a.m. mosquito line (to be revised)."""
import os

LINE = "At 3 a.m. by your bed I bit your ankle because I was hungry."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
