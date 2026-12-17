#!/usr/bin/env python3
"""Check the output of the copy prompt against its own limits and rules.

Usage:
  python3 tests/check_prompt_output.py <input-sheet.txt> <prompt-output.md>

Splits the output into voice card, homepage, services and CTA files, builds a
small brief from the sheet, and runs the optional audit script on the three
copy files. Also checks the voice card's sample lines. Standard library only.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "optional" / "localcopy-skills" / "skills" / "localcopy-audit" / "scripts" / "audit_copy.py"
VERIFY = "### Verify before publishing"


def field(sheet: str, name: str) -> str:
    m = re.search(rf"^{re.escape(name)}[^:\n]*:\s*(.*)$", sheet, re.M)
    return m.group(1).strip() if m else ""


def section(text: str, title: str) -> str:
    m = re.search(rf"^# {title}[^\n]*\n(.*?)(?=^# |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sheet = Path(sys.argv[1]).read_text(encoding="utf-8")
    out = Path(sys.argv[2]).read_text(encoding="utf-8")
    if VERIFY not in out:
        print("FAIL: output has no '### Verify before publishing' section")
        sys.exit(1)
    body, verify = out.split(VERIFY, 1)
    name = Path(sys.argv[2]).stem
    problems = []

    parts = {
        "homepage": section(body, "Homepage copy"),
        "services": section(body, "(?:Services|Products) page copy"),
        "cta": section(body, "CTA sections"),
    }
    for key, text in parts.items():
        if not text.strip():
            problems.append(f"missing section for {key}")
    voice = section(body, "Voice card")
    if not voice.strip():
        problems.append("missing Voice card")
    for label, limit in (("Hero sub-headline", 120), ("CTA supporting line", 90), ("Offer benefit line", 80)):
        m = re.search(rf"\*\*{label}:\*\*\s*(.+)", voice)
        if not m:
            problems.append(f"voice card has no '{label}'")
        elif len(m.group(1).strip()) > limit:
            problems.append(f"voice card '{label}' is {len(m.group(1).strip())} chars (limit {limit})")

    brief = {
        "business_name": field(sheet, "BUSINESS NAME"),
        "city": re.split(r"[,(]", field(sheet, "LOCATION(S)"))[0].strip(),
        "avoid_claims": [c.strip() for c in field(sheet, "CLAIMS TO AVOID").split(",") if c.strip()],
        "_sheet": sheet,
    }
    import json
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "brief.json").write_text(json.dumps(brief), encoding="utf-8")
        files = []
        for key, text in parts.items():
            f = tmp / f"{key}.md"
            f.write_text(f"<!-- localcopy-{key} | 2026-12-17 | client: test -->\n{text.strip()}\n\n{VERIFY}{verify}", encoding="utf-8")
            files.append(str(f))
        result = subprocess.run([sys.executable, str(AUDIT), str(tmp / "brief.json"), *files], capture_output=True, text=True)
    print(f"== {name} ==")
    print(result.stdout.strip())
    for p in problems:
        print(f"  PROBLEM {p}")
    ok = result.returncode == 0 and not problems
    print(f"Overall: {'PASS' if ok else 'FAIL'}\n")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
