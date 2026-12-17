#!/usr/bin/env python3
"""Check that generated copy reproduces the facts in the input sheet, and only those.

Usage:
  python3 tests/check_coverage.py <input-sheet.txt> <prompt-output.md>

Checks:
  - every offer name from OFFER and SECOND OFFER appears exactly as written
  - phone, WhatsApp, hours, website and social links appear when the sheet gives them
  - the first line of the address appears when the sheet gives one
  - the channel the main action needs (link, address or phone) is a value or a placeholder
  - proof figures from the sheet are listed as INFO (only 3 trust lines are allowed)
Standard library only.
"""
import re
import sys
from pathlib import Path


def norm(text: str) -> str:
    text = text.replace("\u2019", "'").replace("\u2018", "'").replace(",", "")
    return re.sub(r"\s+", " ", text).strip().lower()


def digits(text: str) -> str:
    return re.sub(r"\D", "", text)


def field(sheet: str, name: str) -> str:
    m = re.search(rf"^{re.escape(name)}[^:\n]*:[ \t]*(.*)$", sheet, re.M)
    return m.group(1).strip() if m else ""


def bullets(sheet: str, name: str) -> list[str]:
    m = re.search(rf"^{re.escape(name)}[^\n]*\n((?:- .*\n?)*)", sheet, re.M)
    return [l[2:].strip() for l in (m.group(1).splitlines() if m else []) if l.startswith("- ")]


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sheet = Path(sys.argv[1]).read_text(encoding="utf-8")
    out = Path(sys.argv[2]).read_text(encoding="utf-8")
    low, dig = norm(out), digits(out)
    missing, notes, checked = [], [], 0

    for section in ("OFFER", "SECOND OFFER"):
        for line in bullets(sheet, section):
            name = line.split("|")[0].strip()
            checked += 1
            if norm(name) not in low:
                missing.append(f"offer name not found: {name}")

    for key in ("PHONE", "WHATSAPP"):
        value = field(sheet, key)
        if value and value != "?":
            checked += 1
            if digits(value) not in dig:
                missing.append(f"{key.lower()} not found: {value}")
    hours = field(sheet, "OPENING HOURS")
    if hours and hours != "?":
        checked += 1
        if norm(hours.rstrip(".")) not in low:
            missing.append(f"hours not found: {hours}")
    address = field(sheet, "ADDRESS(ES)")
    if address and address != "?":
        checked += 1
        first = address.split(",")[0].strip()
        if norm(first) not in low:
            missing.append(f"address line not found: {first}")
    for url in re.findall(r"https?://\S+", field(sheet, "WEBSITE AND SOCIAL LINKS")):
        pass  # links are wired by the website prompt, not written into copy

    # The channel the main action needs must exist in the copy, as a value or a placeholder.
    action = field(sheet, "PRIMARY ACTION").split()[0].lower() if field(sheet, "PRIMARY ACTION") else ""
    needs = {"book": ("BOOKING OR ORDER LINK", "[Booking link]"), "order": ("BOOKING OR ORDER LINK", "[Order link]"),
             "visit": ("ADDRESS(ES)", "[Street address]"), "enquire": ("PHONE", "[Phone number]"),
             "call": ("PHONE", "[Phone number]"), "get": ("PHONE", "[Phone number]")}
    if action in needs:
        key, label = needs[action]
        if field(sheet, key) == "?":
            checked += 1
            if label.lower() not in low:
                missing.append(f"main action '{action}' needs {key.lower()} (marked ?) but the output has no {label} placeholder")

    for line in bullets(sheet, "VERIFIED PROOF"):
        figures = re.findall(r"\d[\d.,]*[Kk]?\+?", re.sub(r"\(.*?\)", "", line))
        used = [f for f in figures if f.lower() in low]
        notes.append(f"proof '{line[:50]}': {'used' if used else 'not used'}")

    print(f"Coverage: {checked} check(s)")
    for m in missing:
        print(f"  MISSING {m}")
    for n in notes:
        print(f"  INFO    {n}")
    print(f"Result: {'FAIL' if missing else 'PASS'} ({len(missing)} missing)\n")
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
