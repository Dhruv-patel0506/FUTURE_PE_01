# AI Website Copy Generator for Local Businesses

Future Interns, Prompt Engineering Task 1 (2026).

## The problem

Hiring a professional copywriter is expensive, and most local business owners do not know what to write. Their websites end up with vague copy, no clear next step, or nothing at all.

This is where prompt engineering and AI website tools create value. This project is a structured prompt system that generates high-quality website copy for local businesses, the same kind of work web agencies sell to clients. It is not random content generation. It is a repeatable prompt that produces **conversion-focused** website copy: one clear action per section, outcome-first headlines, only facts a customer could check, and honest calls to action.

**Goal:** a repeatable prompt framework that produces conversion-focused website copy for any local business, with the copy ready to publish.

## Start here (the main deliverable)

**[`MASTER-PROMPT.md`](MASTER-PROMPT.md)** holds two final, general prompts:

1. **Copy prompt** ([`prompts/1-copy-prompt.txt`](prompts/1-copy-prompt.txt)): fill in a short input sheet, paste both into any chat AI, and get a complete copy set:
   - homepage copy: headline, sub-headline, short intro and value proposition
   - services or products content, with fields that change by business type
   - CTA sections: contact and booking, trust-building, location and urgency
   - a tone adapted to the business: friendly, professional or confident and simple
2. **Website prompt** ([`prompts/2-website-prompt.txt`](prompts/2-website-prompt.txt)): paste it into an AI site builder (Lovable, Framer, Bolt, v0 and similar) together with the copy. The builder designs the front end from the client's place, offer and customers. No layout is fixed.

The prompts read the business type, the main action, the contact channels and the offer from the input sheet and adapt. The copy structure, limits and rules stay the same for every client. Only the facts change.

## Business chosen

**The Shvet Salon & Academy**, a unisex beauty salon and hair academy in Nizampura, Vadodara, Gujarat. Services: hair color, styling, bridal and occasion makeup, men's grooming and salon treatments. It also runs an academy with three modules.

- Sheet used: [`input-sheets/the-shvet-salon-academy.txt`](input-sheets/the-shvet-salon-academy.txt)
- Generated copy: [`copy-projects/the-shvet-salon-academy/`](copy-projects/the-shvet-salon-academy/) (`tone.md`, `homepage.md`, `services.md`, `cta.md`, `audit-report.txt`, `handoff.md`)
- Website build prompts: [`copy-projects/the-shvet-salon-academy/outputs/`](copy-projects/the-shvet-salon-academy/outputs/)

All facts came from the business's public Google listing and its own website, read in November and December 2026. They are not yet confirmed by the owner. Prices, course fees and durations, the WhatsApp number and the booking link were not public. They stay as `[placeholders]`. Customer reviews are not quoted as testimonials.

## Prompt logic

| Part | Why it is there |
|------|-----------------|
| Step 0: decide first | The model reads the sheet and fixes business type, main action, tone, channels, offer shape and locations before it writes, so the prompt adapts and does not assume one kind of business. |
| Rules | AI fills gaps with believable false details. Placeholders, a banned-phrase list and a "no invented facts" rule keep the copy publishable. |
| Conversion principles | Seven rules: one action per section, outcome first, specific beats vague, answer the customer's hesitation, checkable proof only, remove friction, honest urgency. |
| Tone | One tone is chosen before writing and held across every section. |
| Four objective modules | Homepage, services, CTAs and tone each have limits that can be checked (for example a 60-character headline and 35 to 60 word service descriptions). |
| Output format | Fixed headings, so every client's result looks the same and is easy to paste. |
| Self-check | The model checks its own limits and rules before it replies. |
| Design brief (website prompt) | The builder designs from place, offer, customers and voice, and may not invent proof or use stock photos of people. |

The full table, the "how it adapts" map and the task mapping are in [`MASTER-PROMPT.md`](MASTER-PROMPT.md).

## Tools used

- **Claude (Claude Code)** to write and refine the prompts, the input sheets and the Shvet copy.
- **Web search and page reading** to gather the public facts about the business.
- **Lovable and Framer AI** are the planned site builders for the website prompt.
- Python scripts (standard library only) for the audit and the checks in the optional folder.

## Deployment status

Not deployed yet. Update this section after the site is built on Lovable or Framer, with the live link and what you found.

## What is optional

Everything outside the main files above is optional extra material.

| Folder | What it is |
|--------|------------|
| [`optional/localcopy-skills/`](optional/localcopy-skills/) | The same rules as reusable agent skills: brief, tone, homepage, services, CTA, audit, handoff, status and a deploy guide for Lovable and Framer. Includes checking scripts. |
| [`copy-projects/`](copy-projects/) | The Shvet client folder that those skills read and write. |
| [`tests/`](tests/) | The prompt test outputs and the checker script. |

To run the optional audit on the Shvet copy:

```bash
python3 optional/localcopy-skills/skills/localcopy-audit/scripts/audit_copy.py copy-projects/the-shvet-salon-academy/brief.json copy-projects/the-shvet-salon-academy/homepage.md copy-projects/the-shvet-salon-academy/services.md copy-projects/the-shvet-salon-academy/cta.md
```

## Tests

The copy prompt was run on two fictional sheets of different types (a cafe and a dental clinic) and checked by script. See [`tests/README.md`](tests/README.md) for the method, the results (one first-run failure, now fixed) and the prompt changes that came out of it. The website prompt has not been tested in a site builder yet.

## What has not been tested

The prompts have not been run in ChatGPT, Gemini or a fresh Claude chat, so the tests show the format and limits can be met, not how every model behaves. The Shvet copy was produced with the optional skills and passes the same audit script. Run the copy prompt on the sheets in `input-sheets/` and read each result before relying on it.

## Before anything goes live

The owner must confirm every fact and fill every placeholder. Read `copy-projects/the-shvet-salon-academy/handoff.md`. Check each site builder's current pricing page before quoting a cost.
