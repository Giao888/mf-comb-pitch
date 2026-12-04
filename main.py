"""Sell a comb to a bald man, in one line — a make.fun entry.

Writes the pitch line to entry.txt.
"""
import os

TEXT = "Sir, this comb isn't for your hair — it's a $9 back-scratcher, scalp massager, and pocket-sized reminder that you, unlike me, never have a bad hair day."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
