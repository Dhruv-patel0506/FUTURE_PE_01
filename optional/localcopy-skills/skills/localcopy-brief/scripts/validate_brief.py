#!/usr/bin/env python3
"""Validate a client brief before any copy is written.

Usage:
  python3 validate_brief.py <brief.json>

Exit code 1 if there are errors, otherwise 0.
Placeholders such as [Phone number] are allowed in contact, price and duration
fields. They are errors in fields the copy cannot work without.
"""

import json
import re
import sys
from pathlib import Path

TONES = {"friendly", "professional", "confident_simple"}
REQUIRED = ["business_name", "business_type", "city", "locality", "tone_profile", "target_customers",
            "core_promise", "differentiators", "services", "contact", "avoid_claims"]
MUST_BE_REAL = ["business_name", "business_type", "city", "locality", "target_customers", "core_promise"]
SERVICE_FIELDS = ["name", "duration", "price", "includes", "suits"]
GENERIC = ["friendly staff", "quality service", "best service", "affordable", "great service", "experienced team", "customer satisfaction"]
PLACEHOLDER = re.compile(r"^\s*\[[^\]]+\]\s*$")


def iter_strings(value):
    """Yield every string value in a nested JSON structure."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from iter_strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from iter_strings(item)


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = Path(sys.argv[1])
    try:
        brief = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        sys.exit(f"ERROR cannot read {path}: {exc}")

    errors, warns, infos = [], [], []

    for key in REQUIRED:
        if key not in brief:
            errors.append(f"Missing field: {key}")
    for key in MUST_BE_REAL:
        value = brief.get(key)
        if isinstance(value, str) and (not value.strip() or PLACEHOLDER.match(value) or value.strip().startswith("[")):
            errors.append(f"'{key}' is still a template placeholder: {value!r}")

    if brief.get("tone_profile") not in TONES:
        errors.append(f"tone_profile must be one of {sorted(TONES)}, got {brief.get('tone_profile')!r}")

    diffs = brief.get("differentiators", [])
    if not diffs:
        warns.append("No differentiators: copy will sound generic")
    for item in diffs:
        text = str(item).lower()
        if text.startswith("[") and "]" in text:
            errors.append(f"Differentiator is still a template placeholder: {item!r}")
        if "[verify" in text:
            warns.append(f"Differentiator needs owner confirmation: {item!r}")
        if any(g in text for g in GENERIC):
            warns.append(f"Differentiator is generic, a competitor could say it: {item!r}")

    services = brief.get("services", [])
    if not services:
        errors.append("services is empty")
    for index, service in enumerate(services, 1):
        label = service.get("name", f"service #{index}")
        for field in SERVICE_FIELDS:
            if field not in service or service[field] in ("", [], None):
                errors.append(f"Service '{label}' is missing '{field}'")
        if str(service.get("name", "")).startswith("["):
            errors.append(f"Service #{index} name is still a template placeholder")

    for index, course in enumerate(brief.get("courses", []), 1):
        label = course.get("name", f"course #{index}")
        for field in ["name", "duration", "fee", "includes", "suits"]:
            if field not in course or course[field] in ("", [], None):
                errors.append(f"Course '{label}' is missing '{field}'")
        if str(course.get("name", "")).startswith("["):
            errors.append(f"Course #{index} name is still a template placeholder")

    for item in brief.get("verified_proof", []):
        if "source" not in str(item).lower():
            warns.append(f"Proof item has no source noted, add '(source: ..., date)': {item!r}")
    if brief.get("verified_proof") and not brief.get("sources"):
        warns.append("verified_proof is set but sources is empty: record where each fact came from")

    if not brief.get("verified_proof"):
        infos.append("verified_proof is empty: the trust strip will use placeholders")
    if not brief.get("avoid_claims"):
        warns.append("avoid_claims is empty: add claims the business cannot or should not make")

    placeholders = sorted({found for text in iter_strings(brief) for found in re.findall(r"\[[^\[\]\n]+\]", text)})
    if placeholders:
        infos.append(f"{len(placeholders)} placeholder(s) still to collect: " + ", ".join(placeholders))

    print(f"Brief check: {brief.get('business_name', path)}")
    for message in errors:
        print(f"  ERROR {message}")
    for message in warns:
        print(f"  WARN  {message}")
    for message in infos:
        print(f"  INFO  {message}")
    print(f"Result: {'FAIL' if errors else 'PASS'} ({len(errors)} error(s))")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
