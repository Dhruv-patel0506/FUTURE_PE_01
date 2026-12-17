# Repeatable prompts that replace manual copywriting for local businesses

Future Interns, Prompt Engineering Task 1 (2026): AI Website Copy Generator for Local Businesses.

## The problem

Hiring a professional copywriter is expensive, and most local business owners do not know what to write. Their websites end up with vague copy, no clear next step, or nothing at all.

## What this is

This project does not write copy by hand and it is not a one-off writing job. It replaces the copywriting step with a **structured, repeatable prompt system** that produces conversion-focused website copy for any local business. You give it the store name and the facts you have. It decides the business type, the main action, the tone and the contact channels, then writes:

- homepage copy: a strong value proposition, headline, sub-headline and short intro
- services or products content, with fields that change by business type
- CTA sections: contact and booking, trust-building, location and urgency
- a tone adapted to the business: friendly, professional or confident and simple
- a "Verify before publishing" list, so nothing invented reaches the site

The same prompt works for a salon, a cafe, a clinic, a shop, a coaching institute or an agency. It never invents prices, ratings, awards or testimonials: unknown facts become `[placeholders]`.

## Quick start: copy, paste, done

1. Open [`quick-start/paste-this.txt`](quick-start/paste-this.txt). It holds the prompt, with an input sheet at the bottom.
2. Replace the five lines marked `REPLACE THIS`: store name, business type, main action, location and offer (your services or products). Add anything else you know, such as phone, address, hours and what makes you different. Leave `?` for what you do not know. Never guess.
3. Copy the whole file into any AI chat (ChatGPT, Claude, Gemini or similar) and send it.
4. Read the "Verify before publishing" list at the end of the answer. Fill the placeholders with real facts and confirm the claims with the owner.
5. Optional: to build the website, paste [`prompts/2-website-prompt.txt`](prompts/2-website-prompt.txt) into an AI site builder (Lovable, Framer, Bolt, v0 or similar), fill in the business facts, and paste the copy from step 3 where it says so. The builder designs the front end from the client's place, offer and customers. No layout is fixed.

### What to give it

| Level | What you provide | What you get |
|-------|------------------|--------------|
| Minimum | Store name, type, main action, location, list of services or products | A complete copy skeleton with placeholders for every missing fact |
| Better | Add phone, address, hours, who the customers are, what is different | Copy with real contact details and a stronger value proposition |
| Best | Add checkable proof (rating with source, years, credentials), claims to avoid, real urgency | Copy with a trust strip, honest urgency and no risky claims |

## Want something similar? Start from a sample

Copy a sample sheet, replace its values with your own, and paste it under the prompt (or run `python3 tools/build_quick_start.py <sheet>` to join them).

| Sample sheet | Business type | Tone | Main action |
|--------------|---------------|------|-------------|
| [`the-shvet-salon-academy.txt`](input-sheets/the-shvet-salon-academy.txt) (real client) | Salon with an academy | friendly | book |
| [`cafe.txt`](input-sheets/examples-fictional/cafe.txt) (fictional) | Cafe and bakery | friendly | visit |
| [`clinic.txt`](input-sheets/examples-fictional/clinic.txt) (fictional) | Dental clinic | professional | book |
| [`coaching.txt`](input-sheets/examples-fictional/coaching.txt) (fictional, minimal) | Coaching institute | confident and simple | enquire |
| [`shop.txt`](input-sheets/examples-fictional/shop.txt) (fictional) | Plant nursery | friendly | visit |

[`input-sheets/blank-input-sheet.txt`](input-sheets/blank-input-sheet.txt) is the empty sheet.

## Check the result (optional)

The copy comes out in a fixed format, so a script can check it. Save the AI's answer as `answer.md`, then run:

```bash
python3 tests/check_prompt_output.py input-sheets/examples-fictional/cafe.txt answer.md
python3 tests/check_coverage.py input-sheets/examples-fictional/cafe.txt answer.md
```

The first checks the limits (headline 60 characters, intro 60 to 80 words, descriptions 35 to 60 words, buttons 2 to 4 words), banned phrases, claims to avoid and invented numbers. The second checks that every service or product name and every contact detail from the sheet appears in the copy, and that nothing the main action needs is missing. Use the sheet you pasted in place of the cafe sheet.

## Business chosen

**The Shvet Salon & Academy**, a unisex beauty salon and hair academy in Nizampura, Vadodara, Gujarat. Services: hair color, styling, bridal and occasion makeup, men's grooming and salon treatments. It also runs an academy with three modules.

- Sheet: [`input-sheets/the-shvet-salon-academy.txt`](input-sheets/the-shvet-salon-academy.txt)
- Generated copy: [`copy-projects/the-shvet-salon-academy/`](copy-projects/the-shvet-salon-academy/) (`tone.md`, `homepage.md`, `services.md`, `cta.md`, `audit-report.txt`, `handoff.md`)
- Website build prompts: [`copy-projects/the-shvet-salon-academy/outputs/`](copy-projects/the-shvet-salon-academy/outputs/)

All facts came from the business's public Google listing and its own website, read in November and December 2026. The owner has not confirmed them. Prices, course fees and durations, the WhatsApp number and the booking link were not public and stay as `[placeholders]`. Customer reviews are not quoted as testimonials.

## Prompt logic

| Part | Why it is there |
|------|-----------------|
| Step 0: decide first | The model reads the sheet and fixes business type, main action, tone, channels, offer shape and locations before it writes, so the prompt adapts instead of assuming one kind of business. |
| Rules | AI fills gaps with believable false details. Placeholders, a banned-phrase list and a "no invented facts" rule keep the copy publishable. |
| Conversion principles | One action per section, outcome first, specific beats vague, answer the customer's hesitation, checkable proof only, remove friction, honest urgency. |
| Tone | One tone is chosen before writing and held across every section. |
| Four objective modules | Homepage, services, CTAs and tone each have limits that can be checked. |
| Output format | Fixed headings and labels, so every client's result looks the same, is easy to paste and can be checked by script. |
| Self-check | The model counts words and characters and checks its own rules before it replies. |
| Design brief (website prompt) | The builder designs from place, offer, customers and voice, and may not invent proof or use stock photos of people. |

The full prompt, the "how it adapts" map and the task mapping are in [`MASTER-PROMPT.md`](MASTER-PROMPT.md).

## Tools used

- **Claude (Claude Code)** to write and refine the prompts, the input sheets and the Shvet copy.
- **Web search and page reading** to gather the public facts about the business.
- **Lovable and Framer AI** are the planned site builders for the website prompt.
- Python scripts (standard library only) for the checks.

## Tests

The copy prompt was run on four sheets of different types (cafe, clinic, minimal coaching, and the Shvet salon) and checked by two scripts. See [`tests/README.md`](tests/README.md) for the method, the results, what the tests found and what changed. The website prompt has not been tested in a site builder yet.

## Optional extras

Everything below is optional. The prompts above are the main deliverable.

| Folder | What it is |
|--------|------------|
| [`optional/localcopy-skills/`](optional/localcopy-skills/) | The same rules as reusable agent skills (brief, tone, homepage, services, CTA, audit, handoff, status, and a Lovable and Framer deploy guide), with scripts. |
| [`copy-projects/`](copy-projects/) | The Shvet client folder that those skills read and write. |
| [`tests/`](tests/) | Test outputs and the two checker scripts. |
| [`tools/`](tools/) | `build_quick_start.py`, which joins the prompt and any sheet into one paste-ready file. |

## Deployment status

Not deployed yet. Update this section after the site is built on Lovable or Framer, with the live link and what you found.

## Limits

- The prompts were tested by following them and checking the output by script. They have not been run in ChatGPT, Gemini or a fresh Claude chat, so the tests show the format and limits can be met, not how every model behaves.
- The Shvet copy came from the optional skills, not from pasting the prompt. It passes the same checks.
- With very little input the copy is mostly placeholders and repeats itself. More facts give better copy.
- The checks confirm what the copy says. They cannot confirm that a claim is true. The owner must confirm every fact and fill every placeholder before anything goes live. Check each site builder's current pricing page before quoting a cost.
