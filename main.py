import os

TEXT = "It's Friday, the tests are green, and I'll be online all weekend anyway — what could possibly go wrong?"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
