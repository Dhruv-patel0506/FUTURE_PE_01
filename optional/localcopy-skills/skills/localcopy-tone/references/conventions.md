# Rules every localcopy skill follows

Each skill reads its copy of this file (`references/conventions.md`) before it starts. When a skill's own instructions are stricter, the skill wins.

## 1. The client folder

Skills share context through one folder per client, at `copy-projects/<client-slug>/` in the current working directory. Never write client files inside a skill folder.

- `brief.json` holds every fact about the business. It is the only source of facts. Its `updated` field is the date of the last change.
- Every other file is the latest output of one skill: `tone.md`, `homepage.md`, `services.md`, `cta.md`, `audit-report.txt`, `handoff.md`.

Choosing the client: if the user names one, use it. If `copy-projects/` holds exactly one client, use it. If it holds several and the user did not say which, ask which, once.

Before you start:

1. Read `brief.json` and each file the skill lists under "Reads". A missing file is normal. Don't mention it.
2. If the user's input contradicts the brief, the input wins. Say which saved fact it replaces, and update the brief.

When you finish:

1. Save your output to `copy-projects/<slug>/<file>`, replacing any earlier version. The first line of every `.md` file is a comment: `<!-- localcopy-<skill> | YYYY-MM-DD | client: <slug> -->`.
2. Add any new facts the owner stated in this run to `brief.json`, and set `updated`. Only facts the owner gave you. Never your estimates.
3. End your reply with the path you saved to and, at most, two other skills that would use this output next.

## 2. Missing input

Before you ask the user anything, read the files under the skill's "Reads" line. Asking for something already in `brief.json` is the one mistake this folder exists to prevent.

If the input is empty and the brief has nothing that answers the skill's "Needs" line, ask for those items in one message and stop. Say what you did find, so the user knows you looked.

If only some items are missing, go ahead. Use a bracketed placeholder for each gap. List your assumptions at the top of the output, each starting with "Assumption:".

## 3. Facts about the business

Never invent a price, year in business, review count, rating, award, certification, staff name, testimonial, client name, guarantee or opening hour. When the copy needs one and the brief lacks it, write a bracketed placeholder that says what goes there, for example `[Phone number]` or `[Add verified proof: review count and rating]`.

| If you think | Do this instead |
|--------------|-----------------|
| "Salons like this usually have years of experience" | Placeholder. The owner supplies the year. |
| "A typical price is about this much" | `[Starting price]` |
| "A short testimonial would help here" | Placeholder that says what a real quote would cover |
| "The owner will surely agree to this promise" | Put it in "Verify before publishing" |
| "Everyone says best in the city" | It is a banned claim. Leave it out |

## 4. Claims about the outside world

No statistics, rankings, awards or competitor comparisons unless the owner gave them with a source. No travel times, parking details or landmarks the brief does not contain: use `[Landmark]` or `[Parking details]`. Regulated businesses (clinics, diagnostics, health and wellness): no cure, treatment or outcome promises.

## 5. Writing

- Plain words. A number beats an adjective. Short sentences, active voice.
- Sentence case for headings.
- No em dashes or en dashes (U+2014, U+2013). Use a period, a comma or a colon. Before you reply or save a file, search your text for both characters and rewrite every sentence that contains one.
- Never use a phrase from `references/banned-phrases.md`.
- Don't end with a summary of what you already said.
- Stay under the skill's word limit.
