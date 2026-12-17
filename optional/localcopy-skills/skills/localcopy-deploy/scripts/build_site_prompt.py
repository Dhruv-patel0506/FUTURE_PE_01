#!/usr/bin/env python3
"""Build a paste-ready website builder prompt from an approved client folder.

Usage:
  python3 build_site_prompt.py <client-folder> --tool lovable|framer [--draft]
                               [--schema-type BeautySalon] [--site-url URL] [--style "..."] [--out FILE]

Reads brief.json, homepage.md, services.md and cta.md from the client folder.
Refuses to run while placeholders such as [Phone number] remain, unless --draft
is given. Draft prompts tell the builder to show placeholders as visible text,
so a test build can never look finished by accident.
"""
import argparse
import json
import re
import sys
import urllib.parse
from pathlib import Path

PLACEHOLDER = re.compile(r"\[[^\[\]\n]+\]")
COMMENT = re.compile(r"<!--.*?-->", re.S)
VERIFY = "### Verify before publishing"
DEFAULT_STYLE = ("Clean, warm and mobile-first. Generous white space, one accent colour, readable type. "
                 "Leave image areas as clearly labelled empty slots. Do not use stock photos of people.")


def clean(path: Path) -> str:
    text = COMMENT.sub("", path.read_text(encoding="utf-8"))
    text = text.split(VERIFY, 1)[0]
    return re.sub(r"\n---\s*\n?", "\n", text).strip()


def drop_urgency(cta: str, brief: dict) -> str:
    """Remove section D (urgency) when the brief holds no urgency facts."""
    if brief.get("urgency_facts"):
        return cta
    return re.sub(r"## D\. Urgency-based CTAs.*?(?=\n## E\.|\Z)", "", cta, flags=re.S).strip()


def digits(value: str) -> str:
    return re.sub(r"\D", "", value or "")


def json_ld(brief: dict, schema_type: str, site_url: str) -> dict:
    contact = brief.get("contact", {})
    data = {"@context": "https://schema.org", "@type": schema_type, "name": brief["business_name"]}
    address = contact.get("address", "")
    if address and not PLACEHOLDER.search(address):
        data["address"] = {"@type": "PostalAddress", "streetAddress": address, "addressLocality": brief.get("city", "")}
    phone = contact.get("phone", "")
    if phone and not PLACEHOLDER.search(phone):
        data["telephone"] = phone
    if site_url:
        data["url"] = site_url
    instagram = contact.get("instagram", "")
    if instagram and not PLACEHOLDER.search(instagram):
        data["sameAs"] = [instagram]
    return data


def wiring(brief: dict) -> list[str]:
    contact = brief.get("contact", {})
    lines = []
    phone = contact.get("phone", "")
    if phone and not PLACEHOLDER.search(phone):
        lines.append(f"- Call buttons open tel:+{digits(phone)}")
    else:
        lines.append("- Call buttons: phone number not supplied yet. Show the button text only.")
    whatsapp = contact.get("whatsapp", "")
    if whatsapp and not PLACEHOLDER.search(whatsapp):
        lines.append(f"- WhatsApp buttons open https://wa.me/{digits(whatsapp)}")
    else:
        lines.append("- WhatsApp buttons: number not supplied yet. Show the button text only.")
    booking = contact.get("booking_link", "")
    if booking and not PLACEHOLDER.search(booking):
        lines.append(f"- Booking buttons open {booking}")
    else:
        lines.append("- Booking buttons: no booking link yet. Point them to the contact section of the page.")
    address = contact.get("address", "")
    if address and not PLACEHOLDER.search(address):
        query = urllib.parse.quote_plus(f"{brief['business_name']} {address}")
        lines.append(f"- Directions buttons open https://www.google.com/maps/search/?api=1&query={query}")
    instagram = contact.get("instagram", "")
    if instagram and not PLACEHOLDER.search(instagram):
        lines.append(f"- Instagram links open {instagram}")
    return lines


def site_map(brief: dict) -> list[str]:
    pages = ["Home (homepage copy)", "Services (services copy)"]
    if brief.get("courses"):
        pages.append("Academy (the 'Academy courses' part of the services copy, plus the academy CTAs)")
    pages.append("Contact (location CTA, hours, address, buttons, map link)")
    return pages


def build(args, brief: dict, folder: Path) -> str:
    home = clean(folder / "homepage.md")
    services = clean(folder / "services.md")
    cta = drop_urgency(clean(folder / "cta.md"), brief)
    contact = brief.get("contact", {})
    name = brief["business_name"]
    title = re.search(r"\*\*Page title:\*\*\s*(.+)", home)
    desc = re.search(r"\*\*Meta description:\*\*\s*(.+)", home)
    facts = [f"- Business: {name}, {brief['business_type']}, {brief.get('locality', '')}, {brief['city']}"]
    for label, key in (("Address", "address"), ("Phone", "phone"), ("Hours", "hours")):
        if contact.get(key):
            facts.append(f"- {label}: {contact[key]}")
    ld = json.dumps(json_ld(brief, args.schema_type, args.site_url), indent=2, ensure_ascii=False)

    rules = [
        "Use the copy below word for word. Do not rewrite, shorten, translate or add text.",
        "Do not invent testimonials, reviews, star ratings, statistics, prices, team names, awards or photos.",
        "Do not add pages, sections or navigation items that are not listed.",
        "Show every bracketed placeholder exactly as written, in visible text." if args.draft
        else "There are no placeholders left. If you find one, stop and tell me.",
        "Every page needs one clear primary button, and the booking and contact buttons stay reachable on mobile.",
    ]
    out = [f"# Build prompt for {name} ({args.tool})", ""]
    if args.draft:
        out += ["> DRAFT: placeholders are still open. Use for a test build only. Do not publish.", ""]

    if args.tool == "lovable":
        out += [f"Build a responsive website for {name}, a {brief['business_type']} in {brief['city']}. "
                "Use your default stack. Follow every rule below.", ""]
    else:
        out += [f"## Part 1: layout prompt (paste into Framer's AI)", "",
                f"Create a responsive website for {name}, a {brief['business_type']} in {brief['city']}, "
                "with the pages and sections listed below. Build the layout and section structure only. "
                "Use the text in Part 2 for every text layer. Follow every rule below.", ""]

    out += ["## Pages"] + [f"{i}. {p}" for i, p in enumerate(site_map(brief), 1)]
    out += ["", "## Business facts"] + facts
    out += ["", "## Design direction", args.style or DEFAULT_STYLE]
    out += ["", "## Rules"] + [f"- {r}" for r in rules]
    out += ["", "## Button wiring"] + wiring(brief)
    out += ["", "## SEO"]
    out += [f"- Home page title: {title.group(1).strip() if title else '[Page title]'}",
            f"- Home meta description: {desc.group(1).strip() if desc else '[Meta description]'}",
            "- Give every page its own title and description in the page settings.",
            "- One H1 per page, taken from the headline in the copy.",
            f"- Add this JSON-LD to the site head. If the plan or tool does not allow custom code, skip it and tell me:",
            "```json", ld, "```"]

    if args.tool == "framer":
        out += ["", "## Part 2: copy deck (place each block in its section, verbatim)"]
    else:
        out += ["", "## Copy (use verbatim)"]
    out += ["", "### Home", home, "", "### Services", services, "", "### CTA blocks", cta]
    if args.tool == "lovable":
        out += ["", "## When the build is done",
                "List every place where the text differs from the copy above. Do not publish. I will review first."]
    else:
        out += ["", "## When the layout is done",
                "Check every text layer against Part 2, fix differences, and do not publish. I will review first."]
    return "\n".join(out) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--tool", required=True, choices=["lovable", "framer"])
    parser.add_argument("--draft", action="store_true", help="allow open placeholders (test builds only)")
    parser.add_argument("--schema-type", default="LocalBusiness", help="schema.org type, e.g. BeautySalon, HairSalon")
    parser.add_argument("--site-url", default="", help="address of the NEW site, for the JSON-LD url field (leave out until known)")
    parser.add_argument("--style", default="", help="design direction in one or two sentences")
    parser.add_argument("--out", type=Path, help="write the prompt to this file")
    args = parser.parse_args()

    folder = args.folder
    for needed in ("brief.json", "homepage.md", "services.md", "cta.md"):
        if not (folder / needed).exists():
            sys.exit(f"ERROR missing {folder / needed}. Run the writing skills first.")
    brief = json.loads((folder / "brief.json").read_text(encoding="utf-8"))

    open_items = set()
    for name in ("homepage.md", "services.md", "cta.md"):
        open_items.update(PLACEHOLDER.findall(drop_urgency(clean(folder / name), brief)))
    if open_items and not args.draft:
        print(f"REFUSED: {len(open_items)} placeholder(s) still open:")
        for item in sorted(open_items):
            print(f"  {item}")
        print("Fill them in the brief and copy, or add --draft for a test build that is never published.")
        sys.exit(1)

    prompt = build(args, brief, folder)
    if args.out:
        args.out.write_text(prompt, encoding="utf-8")
        print(f"Wrote {args.out} ({len(prompt.split())} words, {len(open_items)} open placeholder(s))")
    else:
        print(prompt)


if __name__ == "__main__":
    main()
