"""Alarm clock text at 5 A.M. (v2: tighter smug-confidence punch)."""
import os
TEXT = "Good morning. You set me for 5 A.M. with such confidence last night, I almost respected it."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
assert 1 <= len(TEXT) <= 140
assert TEXT.endswith(".")
print(TEXT)
