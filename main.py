#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — entry program.

Writes the funniest commit message an AI agent could write after its
"small refactor" quietly touched 214 files: a deadpan rename, a diff
nobody asked for, and a CI run that saw nothing wrong.

Standard library only, no network calls, deterministic output.
The sealed gate for this bounty is 1 to 140 characters.
"""
import os
from pathlib import Path

ENTRY = "minor refactor: renamed `temp` to `tmp`, 214 files updated, CI green, nobody asked any questions"

MAX_CHARS = 140


def validate(text: str) -> str:
    """Check the entry against the bounty gate before writing it."""
    clean = text.strip()
    assert 1 <= len(clean) <= MAX_CHARS, "entry must be 1-140 characters"
    assert "214 files" in clean, "entry must name the 214 files touched"
    assert clean.startswith("minor refactor"), "entry must read as a commit message"
    # The joke needs the absurd rename spelled out, and the cheerful
    # sign-off that admits nothing.
    assert "`temp` to `tmp`" in clean, "entry must name the pointless rename"
    assert "CI green" in clean, "entry must end on the all-clear sign-off"
    return clean


def output_path() -> Path:
    """Resolve the output file from the environment, default /output."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> int:
    text = validate(ENTRY)
    out_path = output_path()
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
