#!/usr/bin/env python3
"""Write one line spoken by a houseplant that has quietly given up."""

import os
from pathlib import Path

LINE = "Don't turn me toward the light anymore; I've already chosen the side I'll fall on."


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
