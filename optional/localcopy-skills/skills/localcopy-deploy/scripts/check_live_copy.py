#!/usr/bin/env python3
"""Check that a built website still says what the approved copy says.

Usage:
  python3 check_live_copy.py <client-folder> --file page-text.txt
  python3 check_live_copy.py <client-folder> --url https://example.com

Compares the visible text of the page with every labelled line in homepage.md,
services.md and cta.md. Reports copy lines missing from the page, banned
phrases on the page, and numbers on the page that are not in the brief
(possible invented statistics). Exit code 1 if anything is missing.
"""
import argparse
import json
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

LABEL = re.compile(r"^\s*[-*]\s+\*\*(.+?):\*\*\s*(.+)$")
SKIP_LABELS = {"what's included", "what you learn", "body"}
HERE = Path(__file__).resolve().parent
BANNED_FILE = HERE.parent / "references" / "banned-phrases.md"


class Visible(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript"):
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def norm(text: str) -> str:
    text = text.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", re.sub(r"\*\*|`", "", text)).strip().lower()


def copy_lines(folder: Path):
    for name in ("homepage.md", "services.md", "cta.md"):
        text = re.sub(r"<!--.*?-->", "", (folder / name).read_text(encoding="utf-8"), flags=re.S)
        text = text.split("### Verify before publishing", 1)[0]
        for line in text.splitlines():
            m = LABEL.match(line)
            if m and m.group(1).strip().lower() not in SKIP_LABELS:
                value = m.group(2).strip()
                if value and not re.search(r"\[[^\]]+\]", value):
                    yield name, m.group(1).strip(), value


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--file", type=Path, help="text copied from the built page, or saved HTML")
    source.add_argument("--url", help="public page to fetch")
    args = parser.parse_args()

    if args.url:
        request = urllib.request.Request(args.url, headers={"User-Agent": "localcopy-check/1.0"})
        raw = urllib.request.urlopen(request, timeout=20).read().decode("utf-8", "replace")
    else:
        raw = args.file.read_text(encoding="utf-8", errors="replace")
    if "<html" in raw.lower() or "<body" in raw.lower():
        parser_html = Visible()
        parser_html.feed(raw)
        raw = " ".join(parser_html.parts)
    page = norm(raw)

    brief_text = (args.folder / "brief.json").read_text(encoding="utf-8")
    json.loads(brief_text)
    missing, checked = [], 0
    for name, label, value in copy_lines(args.folder):
        checked += 1
        if norm(value) not in page:
            missing.append(f"{name} > {label}: {value}")

    banned = [l[2:].strip().lower() for l in BANNED_FILE.read_text(encoding="utf-8").splitlines() if l.startswith("- ")]
    found_banned = [b for b in banned if re.search(r"\b" + re.escape(b), page)]
    allowed = set(re.findall(r"\d+(?:[.,]\d+)?", brief_text))
    for name in ("homepage.md", "services.md", "cta.md"):
        allowed |= set(re.findall(r"\d+(?:[.,]\d+)?", (args.folder / name).read_text(encoding="utf-8")))
    extra_numbers = sorted({n for n in re.findall(r"\b\d+(?:[.,]\d+)?\b", page) if n not in allowed})

    print(f"Live copy check: {checked} copy line(s) compared")
    for item in missing:
        print(f"  MISSING {item}")
    for item in found_banned:
        print(f"  BANNED  '{item}' appears on the page")
    if extra_numbers:
        print("  WARN    numbers on the page that are not in the brief or copy: " + ", ".join(extra_numbers[:20]))
    print(f"Result: {'FAIL' if missing or found_banned else 'PASS'} ({len(missing)} missing, {len(found_banned)} banned)")
    sys.exit(1 if missing or found_banned else 0)


if __name__ == "__main__":
    main()
