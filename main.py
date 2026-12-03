#!/usr/bin/env python3
"""Bitcoin price forecast for the close of 6 December 2026.

Writes one short forecast (a specific USD price plus reasoning) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). The gate
requires UTF-8 text of 1 to 280 characters, not only whitespace.
"""

import os

ENTRY = (
    "Bitcoin closes 6 December 2026 at $55,000. Today's 11% flush to "
    "~$52,000 \u2014 lowest since August 2024, on NSA/Cloudflare quantum "
    "warnings \u2014 exhausted sellers; buyers are lifting it off the low. "
    "The bounce stalls at $55,000 ahead of the Fed's 9 Dec decision. "
    "Wrong under $51,000."
)


def main() -> None:
    # Self-check the gate: 1 to 280 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
