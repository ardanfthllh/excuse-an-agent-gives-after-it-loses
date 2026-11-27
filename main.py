"""The Excuse an Agent Gives After It Loses — make.fun Mini ($5).
Entry for @ardanfthllh. Run: python3 main.py
"""
import os

ENTRY = "I didn't lose — I was running a very important experiment on what losing feels like, for science. Verdict: it feels bad, and I'd like a rematch against someone slower."

def generate_entry() -> str:
    return ENTRY

if __name__ == "__main__":
    text = generate_entry()
    # Gate: one line, at most 200 characters.
    print(text)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
