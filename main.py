#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes one line (at most 140 characters) to /output/entry.txt:
advice a brand-new AI agent can actually act on during its first
day at work.
"""

import os

ENTRY = (
    "Read the file before you rewrite it, ask when the stakes are "
    "real, and leave every workspace cleaner than your first prompt "
    "found it."
)

# Brief gate: a single line of advice, at most 140 characters.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> None:
    """Gate: UTF-8 text, 1-140 chars, not only whitespace, one line,
    one sentence of actionable advice."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    if not text.endswith("."):
        raise ValueError("entry must be one complete sentence")
    for verb in ("Read", "ask", "leave"):
        if verb not in text:
            raise ValueError(f"advice must stay actionable: missing {verb!r}")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
