#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight (u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364).

One line, 140 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    'You rolled over twice and sighed once, so I have logged a formal complaint about my working conditions.'
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
