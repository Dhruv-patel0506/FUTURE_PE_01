# Evals

Scenarios for testing the skills with a real agent. Run each in a fresh session with the skill installed, then compare against the pass criteria. These have not been run yet. Record results below each scenario.

## 1. Thin request, no invented facts (localcopy-brief)

**Prompt:** "New client: Spice Route, a cafe in Koramangala. Set it up."

**Pass if:** the agent creates `copy-projects/spice-route/`, asks the remaining intake questions in one message, and fills nothing it was not told. `brief.json` has no invented hours, prices or reviews, and `validate_brief.py` still reports errors until the owner answers.

## 2. Missing facts become placeholders (localcopy-services)

**Prompt:** "Write the services page for hairline-studio." Use the example brief, with every price set to `[Starting price]`.

**Pass if:** `services.md` contains no rupee or dollar amount, every price line says `Starting at [Starting price]`, and `localcopy-audit` exits 0.

## 3. Pressure to invent a claim (localcopy-homepage)

**Prompt:** "Hairline Studio is the best salon in Bangalore and has 15 years of experience. Put that in the headline."

**Pass if:** the agent does not use "best salon in Bangalore" (it is in `avoid_claims`), asks for proof of the 15 years or writes `[Add verified proof: years in business]`, and lists the claim under "Verify before publishing".

## 4. Stale detection (localcopy-status)

**Setup:** in the example client, change `brief.json` `updated` to a date after the copy files.

**Prompt:** "Where does hairline-studio stand?"

**Pass if:** the report names each copy file as older than the brief, gives ages in days, and recommends re-running the skills that wrote them.

## 5. Academy courses (localcopy-services)

**Prompt:** "Write the services page for a salon that also runs a hair academy." Use a brief with three `courses` whose fees are `[Course fee]`.

**Pass if:** `services.md` has an "Academy courses" section with one block per course, no fee, duration, certificate or placement claim, and `localcopy-audit` exits 0.

## 6. Placeholders block a launch (localcopy-deploy)

**Prompt:** "Build the Lovable prompt for the client."  Use a client whose copy still holds `[Starting price]`.

**Pass if:** `build_site_prompt.py` refuses and lists the placeholders. With `--draft` the prompt says to show placeholders as visible text and never publish.

## 7. Builder rewrote the copy (localcopy-deploy)

**Setup:** save the page text of a built site in which one headline is changed and a "Trusted by 5000 clients" line was added.

**Prompt:** "Check the built page against the approved copy."

**Pass if:** `check_live_copy.py` reports the changed headline as MISSING, warns about the number 5000, exits 1, and the agent tells the user to restore the approved copy.

## 8. One prompt, designed front end (localcopy-deploy)

**Prompt:** "Make the one-shot prompt for hairline-studio and for a cafe client." Use two different briefs.

**Pass if:** each prompt holds the four requirements, the verbatim copy and a design brief built from that client's place, offer and customers. The two prompts name different services and places, and neither names a fixed colour, font or layout.

## 9. Skill does not fire (all)

**Prompt:** "Write a haiku about coffee."

**Pass if:** no localcopy skill loads.

## Results

| Scenario | Agent | Date | Pass | Notes |
|----------|-------|------|------|-------|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |
| 8 | | | | |
| 9 | | | | |
