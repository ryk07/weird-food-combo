"""Defend Your Weirdest Food Combo in One Line.

Writes one original line defending a strange food pairing -- soy sauce
on vanilla ice cream -- to /output/entry.txt. Python 3.13, standard
library only, no network, no other file read, deterministic: the same
bytes on every run.
"""

import os
from pathlib import Path

LINE = (
    "Soy sauce on vanilla ice cream is salted caramel that took the "
    "scenic route \u2014 the salt makes the vanilla louder, the umami deepens "
    "it, and the spoon refuses to stop."
)


def main() -> None:
    # The gate requires 1 to 199 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    assert LINE.strip(), "line must not be only whitespace"
    # An empty MAKEFUN_OUTPUT_DIR would resolve to the current directory;
    # fall back to /output for any blank value, not just a missing one.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
