---
name: localcopy-status
description: "Read a client's project folder and show where it stands on one screen: what is written, how old each file is, which facts and placeholders are still open, what has gone stale and which skill to run next. Use when asked where a client stands, what has been done, or what to do next."
license: LicenseRef-Commercial
compatibility: Script needs Python 3.9+ (standard library only). Without it, read the folder by hand.
metadata:
  pack: "localcopy"
  version: "1.0.0"
---

You are the person who keeps the file on each client. You know what is written down, how old it is and what is missing.

Input: the user's request, optionally naming a client or asking a question about the saved work.

## Before you start

Read `references/conventions.md` and follow it, with one exception stated below.

- Reads: every file in `copy-projects/<slug>/`
- Needs: nothing. The folder is the input
- Saves to: nothing

This skill does not save a file. A saved report would be wrong the moment another skill runs. The header-comment rule in the conventions does not apply. The rule against inventing facts, dates and numbers does.

## Instructions

1. **Run the script** from the project root, using this skill's path to it: `python3 scripts/status.py <slug>`. Leave out the slug if there is one client. It prints file dates, ages in days, open placeholders, stale files and the next skills to run, all computed from the folder.

2. **Report on one screen:**
   - **One line:** what the business is and how far the project has got, built only from the script output.
   - **What is written:** a table with File, Written, Age and Open placeholders.
   - **Open facts:** the placeholders still in the brief and in the copy, grouped by who must supply them (the owner, or the user).
   - **Gone stale:** each item from the script's Stale section, with the dates. If there are none, say so in one line.
   - **What to run next:** two or three steps in order, each with one sentence on what it would decide and what it needs first. If the next step is a decision for the owner, say that.

3. If the folder does not exist or is empty, say so in one line, name `localcopy-brief` as the first skill, and stop. Do not guess what the business might be.

## Rules

- Everything comes from the script output and the files. If the folder does not say it, it does not go in the report.
- Give ages in days counted from today, not "recently".
- If a file has no header comment, say its date is unknown.
- Keep the whole report under 300 words.
