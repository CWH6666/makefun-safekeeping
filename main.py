"""Safekeeping

I considered “Hospitality” and “Revised Policy”. “Safekeeping” won for the
physical scene of someone putting two drops of coffee away for later.

Revision note — I kept “Hope you don't mind.” on its own so the courtesy
gets a beat before the real reason comes out.
"""

import os
from pathlib import Path


ENTRY = "I put your two drops in the fridge. Hope you don't mind. I needed the pot."
assert 0 < len(ENTRY) <= 180


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)}/180 characters")
    print("Both drops accounted for. The pot is back in circulation.")


if __name__ == "__main__":
    main()
