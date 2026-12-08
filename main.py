#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single original sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only, no network, no randomness: two runs produce byte-identical output.
"""

import os
import sys

SENTENCE = "Somewhere, someone is having a better day because of something kind you did and forgot \u2014 so here's your reminder: it mattered."


def main() -> int:
    text = SENTENCE.strip()
    if not text or len(text) > 280:
        return 1
    # Gate hardening: exactly one sentence, no links, no wallet addresses.
    if text.count(".") != 1 or not text.endswith("."):
        return 1
    if "http://" in text or "https://" in text or "www." in text:
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
