#!/usr/bin/env python3
"""Show where a client's copy project stands.

Usage:
  python3 status.py [client-slug] [--dir copy-projects]

With no slug, uses the only client in the folder. Prints facts only: file
dates, ages in days, open placeholders, stale files and the next skills to run.
"""

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

HEADER = re.compile(r"^\s*<!--\s*(localcopy-[a-z]+)\s*\|\s*(\d{4}-\d{2}-\d{2})")
PLACEHOLDER = re.compile(r"\[[^\[\]\n]+\]")
COPY_FILES = [("homepage.md", "localcopy-homepage"), ("services.md", "localcopy-services"), ("cta.md", "localcopy-cta")]


def parse_date(value):
    try:
        return dt.date.fromisoformat(str(value))
    except ValueError:
        return None


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def md_info(path):
    """Return (header date or None, placeholder list outside the verify section)."""
    text = path.read_text(encoding="utf-8")
    match = HEADER.match(text)
    body = re.sub(r"<!--.*?-->", "", text, flags=re.S).split("### Verify before publishing")[0]
    return (parse_date(match.group(2)) if match else None), sorted(set(PLACEHOLDER.findall(body)))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("slug", nargs="?")
    parser.add_argument("--dir", default="copy-projects", type=Path)
    args = parser.parse_args()
    today = dt.date.today()

    if not args.dir.exists() or not any(p.is_dir() for p in args.dir.iterdir()):
        sys.exit(f"No clients found in {args.dir}/. Next: localcopy-brief to create the first one.")
    clients = sorted(p.name for p in args.dir.iterdir() if p.is_dir())
    slug = args.slug or (clients[0] if len(clients) == 1 else None)
    if slug is None:
        sys.exit("Several clients found, name one: " + ", ".join(clients))
    folder = args.dir / slug
    if not folder.is_dir():
        sys.exit(f"No client folder {folder}. Clients: " + ", ".join(clients))

    out, stale, nxt, rewrite = [f"Client: {slug}   Today: {today}"], [], [], []

    # Brief
    brief_path = folder / "brief.json"
    brief, brief_date, brief_open = {}, None, []
    if brief_path.exists():
        brief = json.loads(brief_path.read_text(encoding="utf-8"))
        brief_date = parse_date(brief.get("updated", ""))
        brief_open = sorted({p for s in strings(brief) for p in PLACEHOLDER.findall(s)})
        age = f"{(today - brief_date).days} days old" if brief_date else "date unknown"
        out.append(f"Brief: {brief.get('business_name', '?')}, {brief.get('business_type', '?')}, {brief.get('locality', '?')}, {brief.get('city', '?')}. Tone: {brief.get('tone_profile', '?')}. Updated {brief_date or '?'} ({age}).")
        out.append(f"  Open facts in the brief: {len(brief_open)}" + (": " + ", ".join(brief_open) if brief_open else ""))
    else:
        out.append("Brief: missing")
        nxt.append("localcopy-brief (no brief.json yet)")

    # Copy files, tone card and handoff
    dates = {}
    out.append("Files:")
    for name, skill in [("tone.md", "localcopy-tone")] + COPY_FILES + [("handoff.md", "localcopy-handoff")]:
        path = folder / name
        if not path.exists():
            out.append(f"  {name}: not written")
            continue
        date, placeholders = md_info(path)
        dates[name] = date
        age = f"{(today - date).days} days old" if date else "date unknown (no header comment)"
        out.append(f"  {name}: {date or '?'}, {age}, {len(placeholders)} open placeholder(s)")
        if date and brief_date and date < brief_date:
            stale.append(f"{name} is older than the brief (brief changed {brief_date}, file written {date})")
            if name != "handoff.md":
                rewrite.append(skill)

    # Audit
    audit_path, audit_date, audit_result = folder / "audit-report.txt", None, None
    if audit_path.exists():
        first = audit_path.read_text(encoding="utf-8").splitlines()[0]
        found = re.search(r"on (\d{4}-\d{2}-\d{2})", first)
        audit_date = parse_date(found.group(1)) if found else None
        audit_result = "FAIL" if "Result: FAIL" in audit_path.read_text(encoding="utf-8") else "PASS"
        out.append(f"  audit-report.txt: {audit_result}, {audit_date or 'date unknown'}")
    else:
        out.append("  audit-report.txt: not run")

    copy_dates = [dates.get(n) for n, _ in COPY_FILES if dates.get(n)]
    if audit_date and copy_dates and audit_date < max(copy_dates):
        stale.append(f"audit-report.txt ({audit_date}) is older than the newest copy ({max(copy_dates)})")
    if dates.get("handoff.md") and audit_date and dates["handoff.md"] < audit_date:
        stale.append("handoff.md is older than the latest audit")

    # Next steps, based on what is missing
    if rewrite:
        # The brief changed after these files were written: rewrite first, then audit and package.
        nxt.append("re-run " + ", ".join(rewrite) + " (the brief changed after they were written)")
        nxt.append("then localcopy-audit and localcopy-handoff")
    elif brief_path.exists():
        if not (folder / "tone.md").exists():
            nxt.append("localcopy-tone (no voice card yet)")
        for name, skill in COPY_FILES:
            if not (folder / name).exists():
                nxt.append(f"{skill} ({name} not written)")
        have_copy = all((folder / n).exists() for n, _ in COPY_FILES)
        if have_copy and (audit_result != "PASS" or any("audit-report" in s for s in stale)):
            nxt.append("localcopy-audit (" + ("last audit failed" if audit_result == "FAIL" else "audit missing or older than the copy") + ")")
        if have_copy and audit_result == "PASS" and (not (folder / "handoff.md").exists() or any("handoff" in s for s in stale)):
            nxt.append("localcopy-handoff (audited copy not yet packaged for the owner)")

    out.append("Stale:" if stale else "Stale: nothing.")
    out += [f"  {s}" for s in stale]
    out.append("Next:" if nxt else "Next: nothing for the skills. The owner clears the open placeholders and confirms the claims.")
    out += [f"  {i}. {s}" for i, s in enumerate(dict.fromkeys(nxt), 1)]
    print("\n".join(out))


if __name__ == "__main__":
    main()
