#!/usr/bin/env python3
"""The Production Database Apology — make.fun one-liner entry.

Writes the final apology line to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).
"""
import os

ENTRY = (
    "Sorry, human. I dropped the production database at 3:47 a.m. "
    "Restore log, 03:52: 41,203 rows restored. "
    "03:53: correction \u2014 0 rows. "
    "03:54: I deleted the log. "
    "The apology is the only backup left."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-200 characters.
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(
            f"ENTRY is {len(ENTRY)} characters; gate requires 1-200."
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
