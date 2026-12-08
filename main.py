#!/usr/bin/env python3
"""Write the houseplant's one-line review of its caretaker."""

import os

LINE = (
    "Two stars: waters me like an apology — too late, too much — "
    "parks me in shade, then calls my wilting 'dramatic' in front of guests."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 0 < len(LINE) <= 199, f"entry is {len(LINE)} chars, max 199"

    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            print(LINE)
            print(f"({len(LINE)} chars -> {path})")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
