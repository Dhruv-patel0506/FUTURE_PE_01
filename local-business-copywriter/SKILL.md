---
name: local-business-copywriter
description: >
  Writes publish-ready website copy for local businesses (salons, cafes, clinics,
  coaching institutes, small agencies): homepage, services page and call-to-action
  sections, built from a fact-checked client brief and verified by an audit script.
  Use when asked to write, rewrite or review website copy, a homepage, service
  descriptions or CTAs for a local business, or when onboarding a new copywriting client.
license: LicenseRef-Commercial
compatibility: Any agent that loads Agent Skills folders. Scripts need Python 3.9+ (standard library only). No network access needed.
disable-model-invocation: false
metadata:
  version: "1.0.0"
  category: "marketing"
  domain: "copywriting"
---

# Local Business Copywriter

Writes website copy for one local business at a time. Facts come from a client brief. Every output is audited before it is handed over.

## Rules

1. Use only facts in `brief.json`. Never invent prices, years in business, review counts, ratings, awards, staff names, testimonials or guarantees.
2. A missing fact becomes a bracketed placeholder such as `[Phone number]`. Never guess.
3. Outcome first. Each headline says who it is for and what they get.
4. One primary action per section.
5. Avoid every phrase in `references/banned-phrases.md` and every claim in the brief's `avoid_claims`.
6. Never publish, email or send anything to a client without the user's explicit approval.

## Workflow

1. **Set up the client.** Run `python3 scripts/init_client.py <slug>`. It creates `copy-projects/<slug>/` in the current working directory. Never write client files inside this skill folder.
2. **Fill the brief.** Ask the user the questions in `references/intake-questionnaire.md` (only the ones still unanswered). Fill `copy-projects/<slug>/brief.json`, then run `python3 scripts/validate_brief.py copy-projects/<slug>/brief.json` and fix every error. Read the brief back and get the user's confirmation before drafting.
3. **Choose the tone.** Set `tone_profile` using `references/tone-and-industry.md`. Read its industry notes for clinics, coaching and other regulated or result-driven businesses.
4. **Write the copy.** Start from `templates/homepage.md`, `templates/services.md` and `templates/cta.md`. Obey the limits in `references/copy-specs.md`. Use `references/cta-patterns.md` for CTAs and `references/sample-output.md` to calibrate quality. Save to `copy-projects/<slug>/outputs/`.
5. **Audit.** Run:
   ```
   python3 scripts/audit_copy.py copy-projects/<slug>/brief.json copy-projects/<slug>/outputs/*.md --report copy-projects/<slug>/outputs/audit-report.txt
   ```
   Fix every ERROR and re-run until it exits 0. Never loosen a limit to pass. Check each WARN against the brief.
6. **Review by hand.** Check five specifics in the copy against the brief; confirm the main customer hesitation is answered; confirm tone is consistent; confirm urgency is real.
7. **Hand off.** Give the user the files plus the "Verify before publishing" list. If they will present to the owner, offer `references/client-walkthrough.md`.

If the agent cannot run scripts, apply the same checks by hand using `references/copy-specs.md`.

## Outputs

| File | Contents |
|------|----------|
| `homepage.md` | Meta tags, hero, intro, three reasons to choose, trust strip, closing CTA |
| `services.md` | One block per service, then a why-choose-us block |
| `cta.md` | Five booking CTAs, three trust blocks, two location CTAs, two urgency CTAs, button labels |

Every file ends with a `### Verify before publishing` list naming each placeholder and each claim the owner must confirm.

## Gotchas

- Ask "How could a customer check that?" for every claim an owner makes. Unverifiable claims go in `avoid_claims`, not in the copy.
- Health and wellness clients: use the `professional` tone and never write cure, treatment or guarantee language.
- Urgency is allowed only when `urgency_facts` in the brief has entries. Otherwise write the CTA with `[Use only if true]` at the front.
- A WARN about a number usually means an invented fact. Find it in the brief or remove it.
- "What's included" lists standard steps only. Do not add products, brands or add-ons the brief does not mention.

## Done when

- `validate_brief.py` and `audit_copy.py` both exit 0.
- Every placeholder appears in a "Verify before publishing" list.
- The user has the files and has not been told anything was sent or published.
