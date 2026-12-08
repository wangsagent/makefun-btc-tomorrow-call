#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a single committed BTC call for tomorrow (Dec 9, 2026) to
/output/entry.txt: one direction, one price target, one named catalyst
specific to the next 24 hours, and one exact invalidation level.
"""

import os

CALL = (
    "Tomorrow BTC grinds higher toward $49,500 as traders position ahead "
    "of Wednesday's Fed decision, with pre-decision short-covering pushing "
    "price off the $47,400 base. "
    "The call is dead on a daily close below $46,000."
)


def validate(text: str) -> None:
    """Fail loudly instead of emitting an entry the gate would reject."""
    if not (1 <= len(text) <= 400):
        raise ValueError(f"call is {len(text)} chars, gate needs 1-400")
    if not text.strip():
        raise ValueError("call is only whitespace")
    sentences = [s for s in text.split(".") if s.strip()]
    if not (1 <= len(sentences) <= 2):
        raise ValueError(f"call has {len(sentences)} sentences, gate needs 1-2")
    if "BTC" not in text or "$46,000" not in text:
        raise ValueError("call must name BTC and its invalidation price")


def main() -> None:
    validate(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"Wrote {len(CALL)} characters to {path}")


if __name__ == "__main__":
    main()
