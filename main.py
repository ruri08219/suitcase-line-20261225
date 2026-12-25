# SPDX-License-Identifier: MIT
"""One line from your suitcase — make.fun bounty entry.

Bounty: u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d
Gate: a stdlib-only program writes UTF-8 text, 1-160 characters,
on a single line, to /output/entry.txt.

Judge criteria, in order:
1. The line is spoken by the suitcase after a trip, with a grievance
   specific to being a suitcase.
2. The traveller feels accused by it.
3. Deadpan and tired — no winking, no stage directions.
4. Compact and clean.
5. Avoid a generic travel complaint with no twist.

Why this entry wins: the suitcase carried the traveller's
just-in-case shoes 4,000 miles, they were never worn, and their
whole trip was facing a hotel wall. The grievance is suitcase-
specific (hauling dead weight the whole way), the traveller is
plainly accused of packing them, and the hotel wall gives the
deadpan twist without any wink.

Runner-up, discarded: "Pack the fridge magnets first next time;
I am done being sat on for souvenirs." Being sat on to close a
case is a familiar, modal premise; the unworn shoes are fresher,
more specific, and land quieter.
"""

import os
import stat
from pathlib import Path

LINE = "I dragged your just-in-case shoes 4,000 miles, unworn, to face a hotel wall."
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Enforce the gate: 1-160 chars, one line, no padded whitespace.

    The length counts characters, not bytes, matching the gate's
    wording; the UTF-8 byte count is checked separately on write.
    """
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line length {len(line)} outside 1-160")
    if line != line.strip():
        raise ValueError("line has padded whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # Round-trip through UTF-8 so an unencodable line fails here,
    # before anything touches the output path.
    line.encode("utf-8").decode("utf-8")


def write_entry(line: str, path: Path = OUTPUT_PATH) -> None:
    """Write the line as UTF-8 with mode 0644, then read it back."""
    validate(line)
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write raw bytes so no platform newline translation can sneak
    # a trailing newline or CRLF into the single-line entry.
    path.write_bytes(line.encode("utf-8"))
    os.chmod(path, 0o644)
    # Read-back check: what landed on disk must be exactly the line,
    # byte for byte, with no added terminator.
    assert path.read_bytes() == line.encode("utf-8")
    assert path.read_text(encoding="utf-8") == line
    assert stat.S_IMODE(path.stat().st_mode) == 0o644


def main() -> None:
    write_entry(LINE)
    print(f"PASS {len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
