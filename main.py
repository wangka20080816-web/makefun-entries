"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction (<=200 chars) to
/output/entry.txt, per the bounty brief.
"""
import os

LINE = (
    "By Dec 2027, AI agents will sign over a million small Bitcoin payments a month, "
    "but 9 in 10 spends above $50 will still wait for a human tap."
)

assert len(LINE) <= 200, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
print(len(LINE), "chars")
