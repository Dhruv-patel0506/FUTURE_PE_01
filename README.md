# Local Business Copywriter (agent skill)

Gives any AI agent a repeatable process for writing website copy for local businesses: salons, cafes, clinics, coaching institutes and small agencies. It turns a client brief into a homepage, a services page and call-to-action sections, then checks the result with an audit script.

## What the skill does

- Interviews you for the facts and validates the brief before writing.
- Writes homepage, services and CTA copy with fixed structure and limits.
- Uses placeholders instead of invented prices, reviews or awards.
- Audits every output for banned phrases, length limits, unsupported numbers and missing verify lists.
- Adapts tone for friendly, professional and confident-simple businesses.

## What is in the folder

```
local-business-copywriter/
├── SKILL.md            Instructions and workflow
├── references/         Specs, tone guide, CTA patterns, intake questions, worked example
├── scripts/            init_client.py, validate_brief.py, audit_copy.py (Python, standard library only)
└── templates/          Brief and output templates
```

## Install

Copy the `local-business-copywriter` folder into your agent's skills folder.

- Claude Code, for all projects: `~/.claude/skills/local-business-copywriter/`
- Claude Code, one project: `.claude/skills/local-business-copywriter/`
- Other agents that load Agent Skills folders: use the skills folder described in that agent's documentation.
- Agents without skill support: paste the contents of `SKILL.md` into the agent's instructions and keep the folder next to your project so the relative paths resolve.

## Use

Ask in plain language:

- "Onboard a new client: a unisex salon in Indiranagar, Bangalore."
- "Write the homepage, services page and CTAs for the Hairline Studio brief."
- "Audit this homepage copy against the brief."

The skill creates `copy-projects/<client>/` in your working folder and saves every output there.

## Requirements

Python 3.9 or newer for the scripts. No packages to install and no network access needed.

## Before you publish client work

Placeholders in square brackets, such as `[Phone number]`, must be filled in. Every output ends with a "Verify before publishing" list for the business owner to clear.
