#!/usr/bin/env python3
"""Build ONE self-contained prompt that makes any AI website builder produce the whole site.

Usage:
  python3 build_one_shot_prompt.py <client-folder> [--draft] [--schema-type BeautySalon]
                                   [--site-url URL] [--reference-site URL] [--out FILE]
  python3 build_one_shot_prompt.py --blank --out universal-one-shot-prompt.md

The prompt carries the four requirements (homepage, services, CTAs, tone), the
verbatim copy, the business facts, and a design brief that tells the builder to
DESIGN the front end from the business's place, offer, customers and tone
instead of using a fixed template. It works in Lovable, Framer, Bolt, v0 and
other prompt-to-site tools. --blank writes a fill-in version for any business.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_site_prompt as base  # noqa: E402

FEEL = {
    "friendly": "warm and approachable: soft contrast, rounded shapes, relaxed spacing, welcoming",
    "professional": "calm and trustworthy: restrained palette, clear grid, precise type, orderly spacing",
    "confident_simple": "direct and energetic: high contrast, bold type, short blocks, one obvious action per screen",
}

SELF_CHECK = [
    "Every headline, sub-headline, intro, service, course and CTA text matches the copy below word for word.",
    "No testimonial, rating, statistic, price, award, team name or person photo appears that is not in the copy.",
    "Every bracketed placeholder is shown as visible text (draft) or absent (final).",
    "The home page has one primary button in the hero, and every section ends in one clear action.",
    "Call, WhatsApp, booking, directions and social buttons are wired as listed, and work on a phone.",
    "Each page has its own title, meta description and one H1.",
    "Text contrast passes WCAG AA, tap targets are at least 44 px, every image has alt text.",
    "The layout works at 360 px wide without sideways scrolling.",
    "The design choices follow the design brief and are not a stock template.",
]


def build(brief: dict, home: str, services: str, cta: str, tone: str, args, blank: bool) -> str:
    name, kind, city = brief["business_name"], brief["business_type"], brief["city"]
    place = ", ".join(x for x in (brief.get("locality", ""), city) if x)
    courses = brief.get("courses", [])
    offer = [s["name"] for s in brief.get("services", [])]
    course_names = [c["name"] for c in courses]
    contact = brief.get("contact", {})
    feel = FEEL.get(brief.get("tone_profile", "friendly"), FEEL["friendly"])

    o = [f"# One-shot website prompt: {name}", ""]
    if args.draft and not blank:
        o += ["> DRAFT: placeholders are still open. Use for a test build only. Do not publish.", ""]
    o += [f"You are a senior web designer and front-end developer. Build the complete, publish-ready website for "
          f"{name}, a {kind} in {place}, in one pass. Use your tool's default stack. Work through every section "
          "below, then run the self-check before you reply.", ""]

    o += ["## What you must deliver",
          "- A complete responsive website, mobile first, with the pages listed under Pages.",
          "- The approved copy placed word for word, and the four requirements met.",
          "- A front-end design created for this business, as set out in the Design brief.",
          "- Working contact buttons, SEO fields and structured data.",
          "- Nothing published and nothing invented.", ""]

    o += ["## The four requirements (all four must be met)",
          "1. **Homepage copy.** Use the hero headline, sub-headline, short intro, reasons to choose, trust strip and closing CTA exactly as given. The hero states the value proposition in one screen.",
          "2. **Services content.** One block per service or product in the given order, with the exact names, what is included, the practical line (duration, price or timeline) and the why-choose-us block." +
          (" Add a section for the second offer (" + ", ".join(course_names) + ")." if course_names else
           (" If the copy has a second offer section (courses, a shop, memberships), give it its own section." if blank else "")),
          "3. **CTA sections.** Place the contact, trust-building, location and second-offer CTAs from the CTA copy where they sit naturally (see CTA placement). One action per CTA.",
          "4. **Tone adaptation.** The voice card below governs every word you must add yourself: navigation labels, form hints, footer lines, alt text and error messages. Keep them short and in that voice. Never rewrite the given copy to match it.", ""]

    o += ["## Business facts"]
    o += [f"- Business: {name}, {kind}, {place}"]
    for label, key in (("Address", "address"), ("Phone", "phone"), ("Hours", "hours")):
        if contact.get(key):
            o.append(f"- {label}: {contact[key]}")
    if contact.get("instagram"):
        o.append(f"- Instagram: {contact['instagram']}")
    if blank:
        o += ["- Address: {{Address}}", "- Phone: {{Phone}}", "- WhatsApp: {{WhatsApp number}}", "- Booking or order link: {{Link}}",
              "- Hours: {{Opening hours}}", "- Social links: {{Instagram, Facebook, other}}", "- Locations: {{one line per location, if more than one}}"]
    o.append("")

    o += ["## Design brief (design it, do not template it)",
          "Create a front end that could only belong to this business. Two different businesses must never get the same layout. Derive every choice from these inputs:", "",
          f"- **Place:** {place}. Use the place for mood only (light, climate, local character, how people there find and choose a business). Never add facts about the place to the copy.",
          f"- **Business and offer:** {kind}. Offer: {', '.join(offer) if offer else '{{services or products, from the copy}}'}." +
          (f" Second offer: {', '.join(course_names)}." if course_names else ""),
          f"- **Customers:** {brief.get('target_customers', '{{customers}}')}." +
          (" A second audience is served by the second offer: give it its own section and page, never the hero." if courses else (" If the copy has a second offer for a different audience, give it its own section, never the hero." if blank else "")),
          (f"- **Feel from the voice:** {feel}." if not blank else
           "- **Feel from the voice card:** friendly means " + FEEL["friendly"] + ". Professional means " + FEEL["professional"] + ". Confident and simple means " + FEEL["confident_simple"] + "."),
          f"- **Where they arrive from:** assume phones first, from Google Maps, search and social links. Put call, directions and booking within one thumb reach.",
          (f"- **Brand reference:** if you can open {args.reference_site}, take only the logo and brand colours from it. Never copy its text or layout." if getattr(args, "reference_site", "") else
           "- **Brand reference:** none given. Create a simple text wordmark. Do not invent a logo symbol."), "",
          "Decisions you must make and justify from the inputs above:",
          "1. **Palette:** one main colour, one accent, neutral backgrounds. Colours should suit the business type and place, not a default blue or purple.",
          "2. **Type:** one display face and one text face that suit the feel. Readable at phone size.",
          "3. **Layout rhythm:** let the offer and the main action decide. Visual offers (products, food, beauty, interiors, crafts) get image-led cards with labelled photo slots. Appointment businesses get a booking bar that stays visible on mobile. Shops and food businesses make ordering or visiting the clearest thing. Health and professional services get calm, information-first sections. Teaching gets a curriculum layout. Mixed businesses combine two of these.",
          "4. **Imagery:** leave clearly labelled empty slots for real photos of the team, the space and the work. Never use stock photos of people. Use shapes, patterns or icons only as decoration.",
          "5. **Motion:** subtle only. Respect reduced-motion settings.", "",
          "Hard limits: no sliders that hide content, no autoplay media, no pop-ups, no fake counters, no cookie banners unless the tool requires one.", ""]

    pages = base.site_map(brief)
    if blank:
        pages.insert(2, "A page for the second offer, only if the copy has one (courses, a shop, memberships)")
    o += ["## Pages"] + [f"{i}. {p}" for i, p in enumerate(pages, 1)]
    o += ["",
          "If your tool can build only one page, build one scrolling page with these anchors in this order: home, services" +
          (", second offer" if (courses or blank) else "") + ", contact.", "",
          "## CTA placement",
          "- Hero: the primary button from the homepage copy.",
          "- After the services: the primary-action CTA (book, order, visit, enquire or get a quote).",
          "- Beside the trust strip: the trust-building blocks.",
          "- Second-offer section, if there is one: its own CTAs.",
          "- Contact section and footer: the call, message, visit and location CTAs.",
          "- Urgency CTAs appear only if they are in the copy below.", ""]

    o += ["## Rules",
          "- Use the copy below word for word. Do not rewrite, shorten, translate or add text.",
          "- Do not invent testimonials, reviews, star ratings, statistics, prices, team names, awards or photos.",
          "- Do not add pages or sections that are not listed. Do not add a blog, a pricing table or a newsletter form.",
          "- If the sheet or copy does not give a link or number for a button, show the button text and say it is not wired yet.",
          "- Show every bracketed placeholder exactly as written, in visible text." if (args.draft or blank)
          else "- There are no placeholders left. If you find one, stop and tell me.", ""]

    o += ["## Button wiring"] + (base.wiring(brief) if not blank else
          ["- Call buttons open a tel: link with the phone number.", "- WhatsApp buttons open a wa.me link with the number.",
           "- Booking or order buttons open the link above.", "- Directions buttons open a Google Maps search link for the address.",
           "- Only wire a button when its number or link is filled in above."])
    o += ["", "## SEO and technical",
          "- Give every page its own title and meta description. Use the homepage meta below for the home page.",
          "- One H1 per page, taken from the headline in the copy. Logical heading order.",
          "- Add LocalBusiness JSON-LD in the head. If your tool cannot add custom code, skip it and say so.",
          "- Fast on mobile: compress images, avoid heavy libraries, no layout shift.",
          "- Do not add review or rating markup."]
    if blank:
        o += ["", "```json", '{"@context": "https://schema.org", "@type": "{{SchemaType}}", "name": "{{Business name}}", "address": "{{Address}}", "telephone": "{{Phone}}"}', "```"]
    else:
        o += ["", "```json", json.dumps(base.json_ld(brief, args.schema_type, args.site_url), indent=2, ensure_ascii=False), "```"]

    if blank:
        o += ["", "## Approved copy (paste the full output of the copy prompt here: voice card, homepage, services, CTAs)",
              "The voice card governs anything you must write yourself. Everything else is used word for word.", "", "{{PASTE THE COPY HERE}}", ""]
    else:
        o += ["", "## Voice card (governs anything you must write yourself)", tone, "",
              "## Copy: Home", home, "", "## Copy: Services", services, "", "## Copy: CTA blocks", cta, ""]

    o += ["## Before you reply: self-check",
          "Check each line. Fix any failure, then continue."] + [f"- [ ] {s}" for s in SELF_CHECK]
    o += ["", "## Your reply",
          "1. The finished site, not published.",
          "2. Five lines on your design choices: palette, type, layout, imagery, and why each suits this place and offer.",
          "3. A list of every place where the text differs from the copy above (it should be empty).",
          "4. A list of every placeholder still visible and every button that is not wired yet."]
    return "\n".join(o) + "\n"


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("folder", type=Path, nargs="?")
    p.add_argument("--blank", action="store_true", help="write a fill-in prompt for any business")
    p.add_argument("--draft", action="store_true")
    p.add_argument("--schema-type", default="LocalBusiness")
    p.add_argument("--site-url", default="")
    p.add_argument("--reference-site", default="", help="the client's current site, for logo and brand colours only")
    p.add_argument("--out", type=Path)
    args = p.parse_args()

    if args.blank:
        brief = {"business_name": "{{Business name}}", "business_type": "{{type of business}}", "city": "{{City}}",
                 "locality": "{{Neighbourhood}}", "tone_profile": "friendly", "target_customers": "{{who the customers are}}",
                 "services": [{"name": "{{Service names, in order}}"}], "contact": {}}
        text = build(brief, "{{Paste homepage.md here, without the header comment and the Verify list}}",
                     "{{Paste services.md here, same way}}", "{{Paste cta.md here, same way}}",
                     "{{Paste tone.md here}}", args, blank=True)
    else:
        if not args.folder:
            sys.exit("Give a client folder, or use --blank.")
        f = args.folder
        for need in ("brief.json", "homepage.md", "services.md", "cta.md"):
            if not (f / need).exists():
                sys.exit(f"ERROR missing {f / need}. Run the writing skills first.")
        brief = json.loads((f / "brief.json").read_text(encoding="utf-8"))
        home, services = base.clean(f / "homepage.md"), base.clean(f / "services.md")
        cta = base.drop_urgency(base.clean(f / "cta.md"), brief)
        tone = base.clean(f / "tone.md") if (f / "tone.md").exists() else f"Tone profile: {brief.get('tone_profile', 'friendly')}"
        open_items = set(base.PLACEHOLDER.findall("\n".join([home, services, cta])))
        if open_items and not args.draft:
            print(f"REFUSED: {len(open_items)} placeholder(s) still open:")
            for item in sorted(open_items):
                print(f"  {item}")
            print("Fill them in the brief and copy, or add --draft for a test build that is never published.")
            sys.exit(1)
        text = build(brief, home, services, cta, tone, args, blank=False)
    if args.out:
        args.out.write_text(text, encoding="utf-8")
        print(f"Wrote {args.out} ({len(text.split())} words)")
    else:
        print(text)


if __name__ == "__main__":
    main()
