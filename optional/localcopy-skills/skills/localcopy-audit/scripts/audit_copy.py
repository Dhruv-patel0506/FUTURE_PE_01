#!/usr/bin/env python3
"""Audit website copy against a client brief.

Usage:
  python3 audit_copy.py <brief.json> <copy.md> [<copy.md> ...] [--report FILE] [--json]

Exit code 1 if any ERROR is found, otherwise 0.
Limits are chosen by file name: homepage.md, services.md, cta.md.
"""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BANNED_FILE = HERE.parent / "references" / "banned-phrases.md"

# Character limits per bullet label, by file stem.
CHAR_LIMITS = {
    "homepage": {"page title": 60, "meta description": 155, "headline": 60, "sub-headline": 120, "heading": 50},
    "services": {"benefit line": 80},
    "cta": {"headline": 40, "supporting line": 90, "heading": 50},
}
BUTTON_LABELS = {"primary button", "secondary link", "button"}
VERIFY_HEADING = "### Verify before publishing"
LABEL_RE = re.compile(r"^\s*[-*]\s+\*\*(.+?):\*\*\s*(.*)$")
PLACEHOLDER_RE = re.compile(r"\[[^\[\]\n]+\]")
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
HEADER_RE = re.compile(r"^\s*<!--\s*localcopy-[a-z]+\s*\|\s*\d{4}-\d{2}-\d{2}")


def load_banned() -> list[str]:
    phrases = []
    for line in BANNED_FILE.read_text(encoding="utf-8").splitlines():
        if line.startswith("- "):
            phrases.append(line[2:].strip().lower())
    return phrases


def split_verify(text: str) -> tuple[str, str]:
    """Return (copy, verify_section)."""
    if VERIFY_HEADING in text:
        copy, verify = text.split(VERIFY_HEADING, 1)
        return copy, verify
    return text, ""


def word_count(text: str) -> int:
    return len(re.findall(r"[\w'’-]+", PLACEHOLDER_RE.sub("", text)))


def audit_file(path: Path, brief: dict, brief_text: str, banned: list[str]):
    errors, warns, infos = [], [], []
    text = path.read_text(encoding="utf-8")
    if not HEADER_RE.match(text):
        warns.append("Missing header comment <!-- localcopy-<skill> | YYYY-MM-DD | client: <slug> --> on line 1")
    copy, verify = split_verify(COMMENT_RE.sub("", text))
    stem = path.stem

    if not verify.strip():
        errors.append(f"Missing '{VERIFY_HEADING}' section")

    # Banned phrases, avoided claims, dashes
    lowered = copy.lower()
    for phrase in banned:
        if re.search(r"\b" + re.escape(phrase), lowered):
            errors.append(f"Banned phrase: '{phrase}'")
    city = str(brief.get("city", ""))
    for claim in brief.get("avoid_claims", []):
        claim_text = claim.lower().replace("[city]", city.lower())
        if claim_text and claim_text in lowered:
            errors.append(f"Avoided claim used: '{claim}'")
    dashes = copy.count("\u2014") + copy.count("\u2013")
    if dashes:
        errors.append(f"{dashes} em or en dash character(s): rewrite those sentences with a period, comma or colon")

    # Character limits and button lengths
    limits = CHAR_LIMITS.get(stem, {})
    for line in copy.splitlines():
        match = LABEL_RE.match(line)
        if not match:
            continue
        label, value = match.group(1).strip().lower(), match.group(2).strip()
        if not value:
            continue
        if label in limits and len(value) > limits[label]:
            errors.append(f"'{match.group(1)}' is {len(value)} chars (limit {limits[label]}): {value}")
        if label in BUTTON_LABELS and not PLACEHOLDER_RE.search(value):
            words = len(value.split())
            if not 2 <= words <= 4:
                errors.append(f"Button '{value}' is {words} words (need 2 to 4)")
        if label == "description" and stem == "services":
            words = word_count(value)
            if not 35 <= words <= 60:
                errors.append(f"Service description is {words} words (need 35 to 60): {value[:60]}...")

    # Homepage intro body
    if stem == "homepage":
        body = re.search(r"\*\*Body:\*\*(.*?)(?=\n### )", copy, re.S)
        if body:
            words = word_count(body.group(1))
            if not 60 <= words <= 80:
                errors.append(f"Intro body is {words} words (need 60 to 80)")

    # Numbers that are not in the brief (possible invented facts)
    brief_numbers = set(re.findall(r"\d+(?:[.,]\d+)?", brief_text))
    scrubbed = re.sub(r"(?m)^\s*\d+\.\s", "", copy)
    scrubbed = re.sub(r"\*\*\d+\.", "**", scrubbed)
    scrubbed = PLACEHOLDER_RE.sub("", scrubbed)
    for number in sorted(set(re.findall(r"\b\d+(?:[.,]\d+)?\b", scrubbed))):
        if number not in brief_numbers:
            warns.append(f"Number '{number}' is not in the brief; confirm it is not invented")

    # Placeholder inventory
    placeholders = sorted(set(PLACEHOLDER_RE.findall(copy)))
    if placeholders:
        infos.append(f"{len(placeholders)} placeholder(s) to fill: " + ", ".join(placeholders))

    return errors, warns, infos


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("brief", type=Path)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--report", type=Path, help="also write the report to this file")
    parser.add_argument("--json", action="store_true", help="print machine-readable JSON instead of text")
    args = parser.parse_args()

    brief_text = args.brief.read_text(encoding="utf-8")
    brief = json.loads(brief_text)
    banned = load_banned()

    lines = [f"Copy audit for: {brief.get('business_name', args.brief)} on {datetime.date.today().isoformat()}"]
    total_errors = 0
    results = []
    for path in args.files:
        errors, warns, infos = audit_file(path, brief, brief_text, banned)
        total_errors += len(errors)
        results.append({"file": path.name, "errors": errors, "warnings": warns, "info": infos})
        status = "FAIL" if errors else "PASS"
        lines.append(f"\n[{status}] {path.name}: {len(errors)} error(s), {len(warns)} warning(s)")
        lines += [f"  ERROR {message}" for message in errors]
        lines += [f"  WARN  {message}" for message in warns]
        lines += [f"  INFO  {message}" for message in infos]
    lines.append(f"\nResult: {'FAIL' if total_errors else 'PASS'} ({total_errors} error(s) in total)")

    report = "\n".join(lines)
    if args.json:
        print(json.dumps({"result": "FAIL" if total_errors else "PASS", "files": results}, indent=2))
    else:
        print(report)
    if args.report:
        args.report.write_text(report + "\n", encoding="utf-8")
    sys.exit(1 if total_errors else 0)


if __name__ == "__main__":
    main()
