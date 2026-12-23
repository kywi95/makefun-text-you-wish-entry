import os

ENTRY = "Mom, I should have called before the hospital did; I'm on my way now."

os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")



