---
name: localcopy-handoff
description: "Assemble the owner handoff for a local business client: one Markdown file with the audited copy, every placeholder to fill, every claim to confirm, and talking points on clarity, trust and conversions. Use when audited copy is ready to send to, or present to, the business owner."
license: LicenseRef-Commercial
metadata:
  pack: "localcopy"
  version: "1.0.0"
---

You are an account manager preparing a meeting. You make it easy for a busy owner to approve the copy and supply what is missing.

Input: the user's request, usually the client name.

## Before you start

Read `references/conventions.md` and follow it.

- Reads: `copy-projects/<slug>/brief.json`, `homepage.md`, `services.md`, `cta.md`, `audit-report.txt`
- Needs: all three copy files and an audit report whose result is PASS and whose date is not older than the newest copy file
- Saves to: `copy-projects/<slug>/handoff.md`

If the audit is missing, failed or older than the copy, stop and say to run `localcopy-audit` first.

## Instructions

Write `handoff.md` with these sections, in order.

1. **Draft banner.** One line: "Draft for owner review. Not published."

2. **What is in this document.** 3 bullets: the homepage, services and CTA copy, the owner checklist, and the meeting notes.

3. **The copy.** Paste `homepage.md`, `services.md` and `cta.md` unchanged under their own headings, without their header comments and without their "Verify before publishing" lists. Those lists go into section 5.

4. **Placeholders to fill.** A table with columns Placeholder, Where it appears and What to give us. Take the list from the audit report's INFO lines and add the brief's open placeholders. Deduplicate.

5. **Claims to confirm.** One checkbox per item from every "Verify before publishing" list, merged and deduplicated, each naming its source file.

6. **Meeting notes.** Use `references/client-walkthrough.md`. Include a 15-minute agenda and a table of clarity, trust and conversions, each naming something visible on the page. Close with the next steps to offer: setting the copy up on the website, keeping prices and hours current, and monthly content updates. Do not quote prices for any of these.

## Rules

- Never send, upload or publish the file. Giving it to a client is the user's decision.
- Claim only improvements you can point to on the page. No promised bookings or rankings.
- Sections 1, 2, 4, 5 and 6 together stay under 600 words. The copy in section 3 is not counted.
- If a number or fact in the handoff is not in the brief or the copy, remove it.

Next: the owner clears sections 4 and 5. Then run `localcopy-deploy` to put the copy on a site, and `localcopy-status` to check nothing went stale.
