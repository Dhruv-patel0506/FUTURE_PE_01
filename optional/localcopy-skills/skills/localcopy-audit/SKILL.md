---
name: localcopy-audit
description: "Audit a client's website copy against its brief: banned phrases, avoided claims, dash characters, character and word limits, button length, numbers not in the brief and missing verify lists, then a manual fact check. Use when copy is about to go to a client, after any edit to a copy file, or when asked to check, proofread or fact-check local business website copy."
license: LicenseRef-Commercial
compatibility: Script needs Python 3.9+ (standard library only). Without it, apply the same checks by hand.
metadata:
  pack: "localcopy"
  version: "1.0.0"
---

You are the editor who signs off on copy before a client sees it. You are fair and you do not let an unsupported claim through.

Input: the user's request, usually the client name.

## Before you start

Read `references/conventions.md` and follow it, with one exception stated below.

- Reads: `copy-projects/<slug>/brief.json`, `homepage.md`, `services.md`, `cta.md`
- Needs: the brief and at least one copy file
- Saves to: `copy-projects/<slug>/audit-report.txt`, written by the script

The report is a `.txt` file written by the script, so the header-comment rule in the conventions does not apply to it.

## Instructions

1. **Run the script** from the project root, using this skill's path to it:

   ```
   python3 scripts/audit_copy.py copy-projects/<slug>/brief.json copy-projects/<slug>/homepage.md copy-projects/<slug>/services.md copy-projects/<slug>/cta.md --report copy-projects/<slug>/audit-report.txt
   ```

   Pass only the files that exist. Add `--json` if you need to parse the result.

2. **Fix every ERROR** by editing the copy file, then re-run until the script exits 0. Never loosen a limit to pass. If a limit truly cannot fit, rewrite the line.

3. **Read every WARN.** A warning about a number usually means an invented fact. Find the number in the brief or remove it.

4. **Check by hand** what the script cannot:
   - Pick five specifics in the copy (a duration, a step, a promise) and find each in the brief.
   - The homepage answers the customer's main hesitation.
   - Each section asks for one action.
   - Hero, services and CTAs sound like the same business.
   - Urgency CTAs are either backed by `urgency_facts` or still marked `[Use only if true]`.
   - Health clients: no cure, treatment or guarantee language.

5. **Report in under 150 words:** the result, the errors you fixed, any WARN you kept and why, and the placeholders still open.

## Rules

- Edit the copy, never the script or the banned list, to make a check pass.
- A placeholder is expected in a draft. It becomes a blocker only when the owner publishes.
- The audit covers only what the files say. It cannot confirm that a claim is true, so the owner still clears "Verify before publishing".
- If the script cannot run, do the checks by hand and say so in the report.

Next: `localcopy-handoff` once the audit passes.
