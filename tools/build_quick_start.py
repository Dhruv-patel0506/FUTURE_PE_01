#!/usr/bin/env python3
"""Build one paste-ready file: the copy prompt followed by an input sheet.

Usage:
  python3 tools/build_quick_start.py                          writes quick-start/paste-this.txt (blank sheet)
  python3 tools/build_quick_start.py input-sheets/examples-fictional/cafe.txt
                                                              prints the prompt plus that sheet to the screen
  python3 tools/build_quick_start.py SHEET --out FILE         writes it to FILE

Open the file, replace the values in the sheet at the bottom with your own,
then copy the whole file into any AI chat.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = {"BUSINESS NAME": "REPLACE THIS with the store name",
            "BUSINESS TYPE": "REPLACE THIS, for example salon, cafe, clinic, shop, coaching",
            "PRIMARY ACTION": "REPLACE THIS: book, order, visit, enquire, get a quote or call",
            "LOCATION(S)": "REPLACE THIS with the city and area",
            "OFFER": "REPLACE THIS with one line per service or product"}


def blank_sheet() -> str:
    """The blank sheet with '?' after every optional label and a REPLACE hint after the five required ones."""
    lines = []
    for line in (ROOT / "input-sheets" / "blank-input-sheet.txt").read_text(encoding="utf-8").splitlines():
        hint = next((v for k, v in REQUIRED.items() if line.startswith(k)), None)
        lines.append(f"{line} {hint}" if hint else f"{line} ?")
    return "\n".join(lines)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("sheet", nargs="?", type=Path)
    p.add_argument("--out", type=Path)
    a = p.parse_args()
    prompt = (ROOT / "prompts" / "1-copy-prompt.txt").read_text(encoding="utf-8").rstrip()
    sheet = a.sheet.read_text(encoding="utf-8").rstrip() if a.sheet else blank_sheet()
    text = f"{prompt}\n{sheet}\n"
    out = a.out or (None if a.sheet else ROOT / "quick-start" / "paste-this.txt")
    if out:
        out.parent.mkdir(exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print(f"Wrote {out}")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
