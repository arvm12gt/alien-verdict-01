#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict -- make.fun entry.

Writes exactly one text to /output/entry.txt: a one-star review of
planet Earth filed by a disappointed alien tourist, in two sentences.
"""

import os

LINE = (
    # Sentence 1: the specific grievance (hotel gravity, luggage +14 kg).
    # Sentence 2: the verdict, racing Earth's pool against Kepler-442b's.
    "The hotel's gravity was set to a crushing 9.8 metres per second "
    "squared, and my luggage gained 14 kilos the moment I landed. "
    "One star \u2014 the pool on Kepler-442b is free, and nobody there "
    "charges extra for falling down."
)


def main() -> None:
    # One fixed, deterministic text: no randomness, no input, no clock.
    text = LINE.strip()
    # Mirror the sealed gate: /output/entry.txt must be UTF-8 text of
    # 1 to 250 characters, not only white space.
    assert 1 <= len(text) <= 250, "entry must be 1-250 characters"
    assert text.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
