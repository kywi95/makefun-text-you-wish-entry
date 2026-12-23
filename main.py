import os

ENTRY = "Mom, I should have called sooner; I'm coming home this weekend."

os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")



