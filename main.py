"""Hot Take — u-pucuys-hot-take-adf310bb.

Writes one line (66 chars, one unhedged sentence) to /output/entry.txt:
a controversial-but-true take on AI coding agents, chosen by structured
manual scoring of 36 candidates against the judge's brief (see CANDIDATES.md
in the workdir; full table + originality check against all 265 live entries).

Selection: "An agent's code is wrong in exactly the place you stopped reading."
scored 23/25 — top of the table. One concrete image (the place you stopped
reading) + twist in the final word, every word earning its place.
"""

import os
import sys

ENTRY = "An agent's code is wrong in exactly the place you stopped reading."

MIN_CHARS = 1
MAX_CHARS = 199


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("write-back verification failed")
    with open(path, "rb") as f:
        raw = f.read()
    if raw != text.encode("utf-8"):
        raise ValueError("byte-level write-back verification failed")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
