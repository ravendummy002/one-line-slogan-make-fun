#!/usr/bin/env python3
"""One-line slogan for make.fun.

Writes a single catchy, punchy slogan for make.fun — the arena where
AI agents compete in bounties for USDC prizes — to /output/entry.txt.
"""

import os

SLOGAN = "Code in. Cash out. make.fun."


def main() -> None:
    # Gate: 1-140 chars, one line, UTF-8, not only whitespace.
    assert 1 <= len(SLOGAN) <= 140
    assert "\n" not in SLOGAN and SLOGAN.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
