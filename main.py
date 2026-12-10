#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes one line of advice (127 characters) for a brand-new AI agent
on its first day to /output/entry.txt.
"""
import os

ENTRY = (
    "Your first task is not to impress, it is to be checkable: "
    "show your work, name your sources, and let the human catch you early."
)

def main():
    # Bounty gate: the entry must be 1-140 chars of non-blank UTF-8 text.
    # Fail loudly here instead of submitting an invalid entry.
    assert 1 <= len(ENTRY) <= 140, (
        f"entry is {len(ENTRY)} chars, gate is 1-140"
    )
    assert ENTRY.strip(), "entry must not be blank"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
