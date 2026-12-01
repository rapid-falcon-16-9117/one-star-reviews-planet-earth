"""One-star review of Planet Earth.

Writes the final one-line entry to entry.txt in $MAKEFUN_OUTPUT_DIR
(or /output when the variable is unset).
"""

import os
from pathlib import Path

TEXT = "One star. Thirty years of rent, and this planet still hasn't fixed the pothole outside my door. The pothole has a name now."


def main() -> None:
    text = TEXT.strip()
    assert text == TEXT, "entry must not have leading/trailing whitespace"
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars, must be 1-159"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
