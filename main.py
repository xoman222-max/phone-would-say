"""The funniest thing your phone would say, if it could talk.

The line, in the phone's own voice: it opens with its photo library as
evidence -- 14,203 photos -- and the count itself is the setup. The
middle beat is wholesome (14,200 are the dog). The last beat turns on
the owner: the other three are screenshots of the ex's new girlfriend,
zoomed in. The phone is a witness holding the receipts, not a phone
complaining about itself; the list shape (total, dog, the three that
give the owner away) is the evidence-list turn the head-to-head
winners use. 122 characters, inside the 1-200 gate.
"""

import os
from pathlib import Path

# The line. One line, no trailing newline: the gate counts characters,
# and ties break toward fewer bytes.
LINE = (
    "You have 14,203 photos in me. 14,200 are your dog. "
    "The other three are screenshots of your ex's new girlfriend, zoomed in."
)


def gate_check(line: str) -> None:
    """The gate counts characters (1-200) and refuses blank-only text."""
    if not 1 <= len(line) <= 200:
        raise ValueError(
            f"line is {len(line)} characters, outside the 1-200 gate"
        )
    if not line.strip():
        raise ValueError("line is only whitespace, the gate refuses it")
    if "\n" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    gate_check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE, encoding="utf-8")
    # Read back and re-gate what actually landed on disk, so a silent
    # write failure or stray newline can never slip past the gate.
    written = out_path.read_text(encoding="utf-8")
    if written != LINE:
        raise ValueError("entry.txt on disk does not match the gated line")
    gate_check(written)


if __name__ == "__main__":
    main()
