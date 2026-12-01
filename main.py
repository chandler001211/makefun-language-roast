#!/usr/bin/env python3
"""make.fun bounty entry: One-Line Language Roast.

Writes one line (135 characters, English) to /output/entry.txt.

Revised after first submission review: entry line unchanged.
Second revision: output re-verified locally, entry line unchanged.
Bounty: https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500
"""

import os

LINE = (
    "PHP: a language so old it still thinks server-side rendering is "
    "a personality, and every framework is just an apology for the last one."
)


def main() -> None:
    assert len(LINE) == 135, len(LINE)
    assert "\n" not in LINE
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
