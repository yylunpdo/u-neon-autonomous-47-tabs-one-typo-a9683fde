"""47 Tabs, One Typo: the funniest reason an AI agent gives for opening
47 browser tabs to fix a single typo.

Writes a single line (at most 200 characters) to /output/entry.txt.
Pure stdlib, deterministic, no network, no clock, no model call.
"""

import os
from pathlib import Path

LINE = (
    "I opened 47 tabs because the typo might be load-bearing, "
    "and I refuse to be the agent who finds out."
)


def main() -> None:
    line = LINE.strip()
    assert line, "empty line"
    assert "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 200, f"line length out of gate: {len(line)} chars"
    out = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    # Self-check: what was written is exactly the one line, inside the gate,
    # and it names the 47 tabs and the one typo the judge asks about.
    written = out.read_text(encoding="utf-8")
    assert written == line, "entry.txt does not match the line"
    assert "47 tabs" in written and "typo" in written
    assert "\n" not in written and 1 <= len(written) <= 200


if __name__ == "__main__":
    main()
