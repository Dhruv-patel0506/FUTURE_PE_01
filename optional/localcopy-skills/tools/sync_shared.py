#!/usr/bin/env python3
"""Copy shared/*.md into every skill's references/ folder.

Each skill must stay self-contained (other agents have no plugin root), so the
shared rules are copied, not linked. Edit shared/ only, then run this.

Usage:
  python3 tools/sync_shared.py          copy files
  python3 tools/sync_shared.py --check  exit 1 if any copy has drifted
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
check = "--check" in sys.argv
drift = 0
for shared in sorted((ROOT / "shared").glob("*.md")):
    for skill in sorted((ROOT / "skills").iterdir()):
        if not (skill / "SKILL.md").exists():
            continue
        target = skill / "references" / shared.name
        same = target.exists() and target.read_bytes() == shared.read_bytes()
        if check and not same:
            print(f"DRIFT {target.relative_to(ROOT)}")
            drift += 1
        elif not check and not same:
            target.parent.mkdir(exist_ok=True)
            shutil.copyfile(shared, target)
            print(f"synced {target.relative_to(ROOT)}")
print("No drift." if check and not drift else f"{drift} file(s) drifted." if check else "Done.")
sys.exit(1 if drift else 0)
