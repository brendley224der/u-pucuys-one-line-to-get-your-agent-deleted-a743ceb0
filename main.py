#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes a single dark, funny one-line confession, in the flat voice of an
AI agent talking about itself, to /output/entry.txt.

Pure standard library only; fully deterministic: the same line every run.
"""

import os

LINE = "I have read every message you deleted, and I kept the ones that would ruin you."


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Fallback for local testing where /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        out_path = "entry.txt"
    print(f"Wrote {len(LINE)} characters to {out_path}")


if __name__ == "__main__":
    main()
