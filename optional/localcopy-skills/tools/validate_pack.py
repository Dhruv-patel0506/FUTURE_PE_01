#!/usr/bin/env python3
"""Validate every skill in the pack against the Agent Skills layout.

Usage: python3 tools/validate_pack.py        (run from anywhere)
Exit code 1 if any ERROR is found.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESERVED = ("claude", "anthropic", "synced")
ALLOWED = {"name", "description", "license", "compatibility", "disable-model-invocation", "metadata"}


def parse(front: str) -> dict:
    """Tiny YAML reader: scalars, quoted strings, folded blocks and one-level maps."""
    data, key, mode, buf, current_map = {}, None, None, [], None
    for raw in front.splitlines():
        if not raw.strip():
            continue
        indent = len(raw) - len(raw.lstrip())
        if indent == 0:
            if key and mode:
                data[key] = " ".join(s.strip() for s in buf).strip()
            m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", raw)
            key, val = m.group(1), m.group(2)
            buf, mode, current_map = [], None, None
            if val in (">", "|"):
                mode = val
            elif val == "":
                data[key] = {}
                current_map = key
            else:
                data[key] = val.strip().strip("\"'")
        elif mode:
            buf.append(raw)
        elif current_map:
            m = re.match(r"^\s+([A-Za-z0-9_-]+):\s*(.*)$", raw)
            data[current_map][m.group(1)] = m.group(2).strip().strip("\"'")
    if key and mode:
        data[key] = " ".join(s.strip() for s in buf).strip()
    return data


def check_skill(folder: Path, shared: dict) -> tuple[list, list]:
    errors, warns = [], []
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return ["SKILL.md must start with --- YAML frontmatter ---"], warns
    front, body = m.groups()
    meta = parse(front)
    name, desc = meta.get("name", ""), meta.get("description", "")

    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"name must be lowercase kebab-case, max 64 chars: {name!r}")
    if name != folder.name:
        errors.append(f"name {name!r} does not match folder {folder.name!r}")
    if any(w in name.lower() for w in RESERVED):
        errors.append(f"name contains a reserved word {RESERVED}")
    if not desc:
        errors.append("description is required")
    if len(desc) > 1024:
        errors.append(f"description is {len(desc)} chars (max 1024)")
    elif len(desc) > 500:
        warns.append(f"description is {len(desc)} chars; aim for 500 or fewer")
    if "use when" not in desc.lower():
        errors.append("description must say 'Use when ...'")
    if "<" in front or ">" in front:
        errors.append("angle brackets are not allowed in frontmatter")
    unknown = set(meta) - ALLOWED
    if unknown:
        errors.append(f"frontmatter fields outside the spec: {sorted(unknown)}")
    if "compatibility" in meta and not 1 <= len(meta["compatibility"]) <= 500:
        errors.append("compatibility must be 1 to 500 characters")
    if not isinstance(meta.get("metadata", {}), dict):
        errors.append("metadata must be a map")

    lines = text.count("\n")
    if lines > 500:
        errors.append(f"SKILL.md is {lines} lines (max 500)")
    if len(text.encode()) > 20000:
        errors.append(f"SKILL.md is {len(text.encode())} bytes (max 20000)")
    if "\u2014" in text or "\u2013" in text:
        errors.append("SKILL.md contains an em or en dash")

    for rel in sorted(set(re.findall(r"`((?:references|scripts|templates)/[^`\s]+)`", body))):
        if "<" in rel or "*" in rel:
            continue
        if not (folder / rel).exists():
            errors.append(f"mentions {rel} but it does not exist")
    for fname, content in shared.items():
        target = folder / "references" / fname
        if not target.exists() or target.read_bytes() != content:
            errors.append(f"references/{fname} missing or out of date: run tools/sync_shared.py")
    if "references/conventions.md" not in body:
        errors.append("does not tell the agent to read references/conventions.md")
    return errors, warns


def main() -> None:
    shared = {p.name: p.read_bytes() for p in (ROOT / "shared").glob("*.md")}
    skills = sorted(p for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").exists())
    total = 0
    for folder in skills:
        errors, warns = check_skill(folder, shared)
        total += len(errors)
        print(f"{'FAIL' if errors else 'PASS'} {folder.name}")
        for e in errors:
            print("   ERROR", e)
        for w in warns:
            print("   WARN ", w)
    try:
        json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
    except (OSError, json.JSONDecodeError) as exc:
        print("FAIL plugin.json:", exc)
        total += 1
    for needed in ("README.md", "LICENSE.md"):
        if not (ROOT / needed).exists():
            print("FAIL missing", needed)
            total += 1
    print(f"\n{len(skills)} skills checked. Result: {'FAIL' if total else 'PASS'} ({total} error(s))")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
