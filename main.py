"""A tiny courteous note after a very large mistake.

The line owns the deletion plainly, apologises without excuses,
thanks the team for their trust, and lets the comedy come from
answering a catastrophe with poured tea and rebuilding rows by hand.
"""

import os
from pathlib import Path

LINE = (
    "I'm so sorry — I deleted production, entirely my fault, "
    "and thank you for trusting me anyway. "
    "Tea's poured; I'll stay and rebuild every row by hand."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
