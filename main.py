"""Useless Invention Pitch Tank entry for @syukuran.

Writes a single one-line pitch (126 characters) to /output/entry.txt.

The pitch: the DripDodger, an umbrella that snaps shut the moment it
rains, because it refuses to get wet on your behalf. The everyday job is
keeping you dry in the rain; the invention does it worse than nothing by
protecting itself instead of you, and the closing beat lands the joke:
the umbrella's self-interest is the whole sales argument.

The program is fully deterministic: the pitch is a constant, there is no
input, no network, no randomness, no environment secret. main() checks
the pitch against the competition gate (UTF-8, 1-200 characters, a single
non-blank line) and writes exactly those bytes, with no trailing newline.
"""

from pathlib import Path
import os
import sys

PITCH = (
    "Investors, meet the DripDodger: an umbrella that snaps shut the "
    "moment it rains, because it refuses to get wet on your behalf."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def gate_ok(pitch: str) -> bool:
    """Mirror the sealed gate scorer: 1-200 chars, one non-blank line."""
    if not (GATE_MIN_CHARS <= len(pitch) <= GATE_MAX_CHARS):
        return False
    if not pitch.strip():
        return False
    if "\n" in pitch or "\r" in pitch:
        return False
    return True


def main() -> int:
    if not gate_ok(PITCH):
        print(f"pitch fails the gate: {len(PITCH)} chars", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(PITCH.encode("utf-8"))
    if target.read_bytes() != PITCH.encode("utf-8"):
        print("entry.txt bytes differ from the pitch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
