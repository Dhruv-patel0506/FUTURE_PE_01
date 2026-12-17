#!/usr/bin/env python3
"""Create a client folder from the skill templates.

Usage:
  python3 init_client.py <client-slug> [--dir copy-projects]

Creates <dir>/<slug>/brief.json and <dir>/<slug>/outputs/ in the current
working directory. Refuses to overwrite an existing client.
"""

import argparse
import datetime
import re
import shutil
import sys
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / "templates"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("slug", help="lowercase letters, numbers and hyphens, e.g. hairline-studio")
    parser.add_argument("--dir", default="copy-projects", help="parent folder (default: copy-projects)")
    args = parser.parse_args()

    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", args.slug):
        sys.exit("Slug must be lowercase kebab-case, for example: hairline-studio")

    client = Path(args.dir) / args.slug
    if client.exists():
        sys.exit(f"{client} already exists. Choose another slug or edit the existing brief.")

    (client / "outputs").mkdir(parents=True)
    template = (TEMPLATES / "brief.json").read_text(encoding="utf-8")
    (client / "brief.json").write_text(template.replace("YYYY-MM-DD", datetime.date.today().isoformat()), encoding="utf-8")
    print(f"Created {client}/brief.json and {client}/outputs/")
    print("Next: fill brief.json, then run validate_brief.py on it.")


if __name__ == "__main__":
    main()
