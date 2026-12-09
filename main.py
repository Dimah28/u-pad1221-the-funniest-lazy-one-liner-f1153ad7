#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes one line, the funniest lazy one-liner, to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
Deterministic: the same bytes on every run. Python stdlib only.
"""

import os

ENTRY = (
    "I bought a standing desk, then hired someone to stand at it "
    "for me so I could lie down and supervise."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)
    # Read back and verify the exact bytes landed (gate: 1-200 chars).
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise SystemExit("entry.txt bytes differ from ENTRY")
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit("entry must be 1-200 characters")


if __name__ == "__main__":
    main()
