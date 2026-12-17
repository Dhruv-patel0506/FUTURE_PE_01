# localcopy (optional extra)

This folder is the optional, advanced part of the project. The main deliverable is the master prompt at the repo root (`MASTER-PROMPT.md`). These skills automate the same rules with scripts, checks and a deploy guide. The real client's outputs are in `copy-projects/` at the repo root.

9 skills for writing website copy for local businesses and getting it onto a live site: salons, cafes, clinics, coaching institutes and small agencies. A client brief goes in. Homepage, services and CTA copy come out in the right voice, audited, with an owner checklist and a paste-ready prompt for Lovable or Framer.

The core five: `localcopy-homepage`, `localcopy-services`, `localcopy-cta`, `localcopy-tone` and `localcopy-deploy`. The other four (brief, audit, handoff, status) keep the facts straight and the work checked.

Each skill saves its output to `copy-projects/<client>/` and reads what earlier skills saved, so `localcopy-homepage` reuses the voice card `localcopy-tone` wrote. `localcopy-status` reads that folder back and says what is done, what has gone stale and which skill to run next.

## The skills

| Skill | Use it to | Saves |
|-------|-----------|-------|
| `localcopy-brief` | Turn the owner's answers into a validated brief | `brief.json` |
| `localcopy-tone` | Pick the voice and get the owner's sign-off on 3 sample lines | `tone.md` |
| `localcopy-homepage` | Write meta, hero, intro, reasons to choose, trust strip, closing CTA | `homepage.md` |
| `localcopy-services` | Write one block per service plus a why-choose-us block | `services.md` |
| `localcopy-cta` | Write booking, trust, location and honest urgency CTAs | `cta.md` |
| `localcopy-audit` | Check the copy against the brief before a client sees it | `audit-report.txt` |
| `localcopy-handoff` | Package copy, owner checklist and meeting notes | `handoff.md` |
| `localcopy-deploy` | Choose Lovable or Framer, build the site prompt, check the built page against the copy, run the launch checklist | `outputs/*-prompt.md`, `outputs/tool-comparison.md` |
| `localcopy-status` | Show where a client stands and what to run next | nothing |

Typical order: brief, tone, homepage, services, cta, audit, handoff, deploy. Run status at any point.

Businesses that also teach (a salon with an academy, a clinic with training) add `courses` to the brief. The services, homepage and CTA skills then write the academy sections too.

## Ready-made prompts

`localcopy-deploy` writes one prompt that any prompt-to-site tool (Lovable, Framer, Bolt, v0 and others) can turn into the whole website:

```
python3 skills/localcopy-deploy/scripts/build_one_shot_prompt.py copy-projects/<client> --out copy-projects/<client>/outputs/one-shot-prompt.md
```

The prompt carries:
- the four requirements: homepage copy, services content, CTA sections and tone adaptation
- the approved copy, word for word, and the business facts (address, phone, hours, links)
- a design brief: the builder designs the front end from the client's place, services or products, customers and voice, so no two clients get the same layout
- button wiring, SEO fields, JSON-LD and a self-check the builder must pass before it replies

No client files yet? Fill in `skills/localcopy-deploy/templates/universal-one-shot-prompt.md` by hand. It works for any business.

## Install

Copy the folders inside `skills/` into your agent's skills folder. Each skill is self-contained.

- Claude Code, all projects: `~/.claude/skills/<skill-name>/`
- Claude Code, one project: `.claude/skills/<skill-name>/`
- Claude Code plugin: this folder is also a plugin (`.claude-plugin/plugin.json`).
- Other agents that load Agent Skills folders: use the skills folder in that agent's documentation.
- Agents without skill support: paste a `SKILL.md` into the agent's instructions and keep its folder beside your project so relative paths resolve.

The scripts need Python 3.9 or newer and no packages.

## Use it

Ask in plain language:

- "Start a new client: a unisex salon in Indiranagar, Bangalore."
- "Write the homepage for hairline-studio."
- "Audit the copy for hairline-studio."
- "Where does hairline-studio stand?"
- "Build the Lovable prompt for hairline-studio."
- "Compare Lovable and Framer for this client."

A finished example client is in `examples/hairline-studio/`. It is fictional.

## What is in this folder

- `skills/`: one folder per skill, each with `SKILL.md`, and where needed `references/`, `scripts/` and `templates/`
- `shared/`: the rules every skill follows (`conventions.md`) and the banned phrases. Copied into each skill's `references/` by `tools/sync_shared.py`
- `tools/`: `sync_shared.py` and `validate_pack.py`, for whoever maintains the pack
- `examples/` and `evals/`: a worked client and test scenarios

## Before you publish client work

Square-bracket placeholders such as `[Phone number]` must be filled in. Every output ends with a "Verify before publishing" list for the owner to clear. The audit checks what the files say. It cannot check that a claim is true.

## License

See `LICENSE.md`.
