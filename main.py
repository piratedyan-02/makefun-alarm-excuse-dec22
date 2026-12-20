#!/usr/bin/env python3
"""Entry: Funniest Excuse for Sleeping Through Your Alarm.

Writes one line to entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
Deterministic, standard library only, no network.
"""
import os

LINE = (
    "I didn't ignore my alarm \u2014 I heard it in a dream, assumed it was "
    "the microwave, and waited for my toast to pop."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
