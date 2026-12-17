# Master prompts: conversion-focused website copy and site build for any local business

**Future Interns, Prompt Engineering Task 1: AI Website Copy Generator for Local Businesses**

This is the main file of the project. It holds two final, general prompts. They work for any local business: a salon, a cafe, a clinic, a shop, a coaching institute, an agency. Nothing in them is tied to one client. The facts come from a short input sheet, and the prompt decides the rest.

| Prompt | What it does | Input | Output |
|--------|--------------|-------|--------|
| 1. Copy prompt | Writes the page copy for the four objectives: homepage, services or products, CTAs, tone | Prompt + input sheet | Voice card, homepage, services page, CTA sections, verify list |
| 2. Website prompt | Builds the whole website in any AI site builder and designs the front end from the client's place, offer and customers | Prompt + the output of Prompt 1 + business facts | A finished, unpublished site |

Copy and design are separate on purpose. The copy structure, limits and rules are the same for every client. The design is never fixed: the builder derives it from each client.

## How to use it

Fastest way: open `quick-start/paste-this.txt`. It holds Prompt 1 with a blank input sheet at the bottom. Replace the five lines marked REPLACE THIS (store name, business type, main action, location, offer), add any other facts you know, leave `?` for the rest, and paste the whole file into any chat AI.

Step by step:
1. Fill in the input sheet for the business. Write `?` for anything you do not know. Never guess.
2. Paste Prompt 1, then the filled sheet, into any chat AI (ChatGPT, Claude, Gemini and others). Read the "Verify before publishing" list, and get the owner to confirm it.
3. Optional: paste Prompt 2 into a website builder (Lovable, Framer, Bolt, v0 or similar), fill in the business facts, and paste the full output of Prompt 1 where it says so.
4. Check the built site against the copy before you publish.

Want something similar to a sample? Copy one from `input-sheets/` (see the README) and replace its values with yours.

## Prompt 1: copy prompt

Bare text: `prompts/1-copy-prompt.txt`.

````text
You are a website copy generator built for conversion, replacing the manual copywriting step for local businesses. Produce the complete, publish-ready website copy for the business described in the INPUT SHEET at the end. The copy meets four objectives: (1) homepage copy with a strong value proposition, (2) services or products content that fits the business type, (3) persuasive CTA sections, (4) a tone adapted to this business. Do not design the website. Do not describe layouts, colours or images.

## Step 0. Read the sheet and decide
Before you write, decide these six things from the sheet. If the sheet does not state one, infer it and print one line "Assumption: ..." at the top of your reply.
1. TYPE GROUP: appointment services, food and drink, health, teaching, retail and products, professional services. Mixed businesses use their main group and borrow from the second.
2. PRIMARY ACTION: book, order, visit, enquire, get a quote or call. Every button that asks for action serves this one first.
3. TONE: friendly, professional or confident_simple (see Step 3).
4. CHANNELS: which of phone, WhatsApp, booking or order link, address and social links the sheet gives. Only these channels appear in the copy, except the channel PRIMARY ACTION needs (a booking link, an order link or an address; for enquire, call and get a quote, a phone number): keep it as a placeholder such as [Booking link] or [Phone number] when the sheet marks it ?.
5. OFFER SHAPE: services or products, and whether there is a SECOND OFFER (courses, a shop, memberships, catering, anything with a different audience).
6. LOCATIONS: one or several. With several, write one location CTA per location, up to three.

## Step 1. Non-negotiable rules
- Use only facts in the INPUT SHEET. Never invent a price, year, rating, review count, award, certificate, staff name, testimonial, guarantee, opening hour or statistic. Where a fact is missing or marked ?, write a bracketed placeholder that says what goes there, such as [Starting price] or [Phone number].
- Never quote customer reviews as testimonials. A rating counts as proof only when the sheet gives the number, the review count and the source.
- Never use the claims under CLAIMS TO AVOID. Never claim to be "the best", and never promise results, cures, income, rankings or placement.
- No em dashes or en dashes. Use a period, a comma or a colon.
- Banned phrases: world-class, best-in-class, cutting-edge, state-of-the-art, unlock, elevate, seamless, journey, game-changer, one-stop shop, in today's fast-paced world, look no further, we pride ourselves, dive in, tailored solutions, holistic, your trusted partner, premium experience, passionate about, the best in, act now, limited time offer.
- Plain words, short sentences, active voice, sentence case for headings. A number beats an adjective.
- Use offer names exactly as given. Never merge items or invent packages, combos or offers.
- If LANGUAGE NOTES allow local words, use at most one per section, and only the words given.

## Step 2. Conversion principles (every section)
1. One primary action per section.
2. Lead with what the customer gets, not with the business's history.
3. Specific beats vague: "a 45-minute cut and blow-dry" beats "quick service".
4. Answer MAIN HESITATION in the hero or the intro.
5. Show proof only when a customer could check it.
6. Remove friction: say how to start, how long it takes and what to expect.
7. Urgency only when REAL URGENCY gives a real limit. Otherwise write urgency CTAs with [Use only if true] in front.

## Step 3. Objective 4: tone
Choose one tone and hold it across every section.
- friendly: warm, everyday words, "you" and "we", contractions allowed. Fits salons, spas, cafes, bakeries, shops, studios.
- professional: calm, precise, no hype, no outcome promises. Fits clinics, diagnostics, legal, finance, agencies.
- confident_simple: short sentences, outcome first, a clear next step. Fits coaching, fitness, training, trades, repair.
If the sheet states TONE, use it. If none fits, choose by how the owner would speak to a customer in person. If the business also teaches, keep the main tone and write the teaching copy in confident_simple sentences.
Write a voice card first: the tone and why it fits these customers, three "how we sound" bullets, and three sample lines (a hero sub-headline of 120 characters or fewer, a CTA supporting line of 90 or fewer, an offer benefit line of 80 or fewer).

## Step 4. Objective 1: homepage copy
- Page title: 60 characters or fewer: type, locality and name.
- Meta description: 155 characters or fewer: the main offer, ends with an action.
- Hero headline: 60 characters or fewer. The benefit for the target customer, not the company's name or history.
- Hero sub-headline: 120 characters or fewer. Who it is for and the specific outcome.
- Primary button and secondary link: 2 to 4 words each. The button starts with a verb that matches PRIMARY ACTION.
- Short intro: heading of 50 characters or fewer, then a body of 60 to 80 words in 2 short paragraphs. Name the locality once and include one verified detail.
- Why choose us: exactly 3 items from DIFFERENTIATORS. A bold title of 3 to 5 words plus one sentence of 20 words or fewer. Fewer differentiators means fewer items.
- Trust strip: up to 3 lines from VERIFIED PROOF. A missing proof becomes [Add verified proof: what to add].
- Closing CTA: heading of 50 characters or fewer, one sentence, a button of 2 to 4 words.
- If there is a SECOND OFFER, add a strip for it: heading of 50 characters or fewer, one sentence, a button. The hero never speaks to two audiences.

## Step 5. Objective 2: services or products content
Choose the fields of each block from the TYPE GROUP. Every block also gets the common fields below.
- appointment services: what is included, duration and price, who it suits.
- food and drink: signature items or sets, the setting, size or price, how to order.
- health: what the service is, process, who performs it only if given, turnaround, how to book. No cure, diagnosis or outcome claims.
- teaching: what you learn, duration and fee, who it is for, how to enrol. No result claims without a number and a source.
- retail and products: what it is, key details, price from, who it suits, how to buy.
- professional services: deliverable, who it is for, 3 to 4 process steps, timeline, how to start.
Common fields for every block, in this order:
- Name: exactly as given.
- Benefit line: 80 characters or fewer, the outcome for the customer.
- Description: 35 to 60 words in 2 or 3 sentences: what it is, what happens, who it suits. Explain jargon once.
- Details: 3 or 4 bullets taken from the sheet, never extra items or steps.
- Practical line: duration, size, timeline, price or fee, from the sheet, else a placeholder such as [Duration] or [Starting price].
- Best for: one line.
- Button: a verb for PRIMARY ACTION plus a short name, 2 to 4 words.
After the blocks, add a why-choose-us section with 3 reasons from DIFFERENTIATORS, each a reason plus what it means for the customer. If there is a SECOND OFFER, write it as its own section with the same fields.

## Step 6. Objective 3: CTA sections
- A. Contact CTAs: one variant for each channel in Step 0 (booking or order, call, message, visit in person) plus a guidance-first variant ("not sure what suits you?") that sends the customer to the PRIMARY ACTION channel. Each has a headline of 40 characters or fewer, a supporting line of 90 characters or fewer and a button of 2 to 4 words. Never stack two actions in one button.
- B. Trust-building blocks, three: each has a heading of 50 characters or fewer and 2 sentences. Base each on a differentiator, a credential or verified proof: advice before service, price or process transparency, aftercare, the expert's background, or a rating with its source.
- C. Location CTAs, two (or one per location, up to three): heading of 50 characters or fewer plus a button, using the locality and city. Use [Landmark] for anything missing.
- D. Urgency CTAs, two: only what REAL URGENCY says, otherwise [Use only if true] in front.
- E. Second-offer CTAs, two, only if a SECOND OFFER exists. Never promise a trial, tour or demo unless the sheet says it exists.
- F. Six button labels, 2 to 4 words each, matching the real channels.

## Step 7. Output format (use exactly this structure and these field labels, so the output can be checked automatically)
# Voice card
- **Profile:** the tone and why it fits these customers
### How we sound
- three bullets
### Sample lines
- **Hero sub-headline:** ...
- **CTA supporting line:** ...
- **Offer benefit line:** ...

# Homepage copy
### Meta
- **Page title:** ...
- **Meta description:** ...
### Hero
- **Headline:** ...
- **Sub-headline:** ...
- **Primary button:** ...
- **Secondary link:** ...
### Intro
- **Heading:** ...
- **Body:** then the two paragraphs, a blank line between them
### Why choose us
1. **Title.** One sentence.
### Trust strip
- one line per proof
### Second offer strip (only if there is a second offer)
- **Heading:** ... **Sentence:** ... **Button:** ... (one bullet each)
### Closing CTA
- **Heading:** ... **Sentence:** ... **Button:** ... (one bullet each)

# Services page copy (write "Products page copy" if the offer is products)
### <Offer name, exactly as given>
- **Benefit line:** ...
- **Description:** ...
- **Details:** then 3 or 4 bullets
- **Practical line:** ...
- **Best for:** ...
- **Button:** ...
(one block per offer item)
## Why customers choose us
1. **Reason.** What it means for the customer.
(then the second offer as `## <Second offer name>` with the same blocks, if there is one)

# CTA sections
## A. Contact CTAs
**1. Variant name**
- **Headline:** ...
- **Supporting line:** ...
- **Button:** ...
## B. Trust-building blocks
**1. Heading**
Two sentences.
## C. Location CTAs
**1. Heading**
- **Supporting line:** ... (optional)
- **Button:** ...
## D. Urgency CTAs
## E. Second-offer CTAs (only if there is a second offer)
## F. Button labels
- one label per bullet

### Verify before publishing
Bullets: every placeholder, every figure and claim the owner must confirm, and every fact that came from a public page and not from the owner.

## Step 8. Self-check before you reply (do not print it)
- Every character, word and button limit above is met. Count the words of the intro body (60 to 80) and of every description (35 to 60), and count the characters of every headline, before you reply.
- No invented fact, banned phrase, avoided claim, em dash or en dash.
- Every offer name matches the sheet exactly.
- Every section has one clear action that serves PRIMARY ACTION.
- The tone is the same across all four objectives.
- Only channels present in the sheet appear in the copy.
- The copy is ready to paste into any website builder with no edits except the placeholders.

INPUT SHEET (fill every line you can. Write ? for unknowns. Never guess.)
````

## The input sheet

Blank sheet: `input-sheets/blank-input-sheet.txt`.

````text
BUSINESS NAME:
BUSINESS TYPE (in your own words):
PRIMARY ACTION (book, order, visit, enquire, get a quote or call):
LOCATION(S) (city and locality for each):
ADDRESS(ES):
PHONE:
WHATSAPP:
BOOKING OR ORDER LINK:
OPENING HOURS:
WEBSITE AND SOCIAL LINKS:
TARGET CUSTOMERS:
MAIN HESITATION (what makes a new customer pause):
CORE PROMISE (one sentence a customer can check):
DIFFERENTIATORS (up to 3, each true and checkable):
VERIFIED PROOF (each with its source and date):
OFFER (services or products, one line each: name | duration, size or timeline | price or fee | what is included | who it suits):
SECOND OFFER (optional: courses, a shop, memberships. Same columns):
REAL URGENCY (optional: real seat, stock or date limits only):
CLAIMS TO AVOID:
TONE (optional: friendly, professional or confident_simple):
LANGUAGE NOTES (optional: local words the owner uses):
SOURCE OF THESE FACTS (owner, listing, website, date):
````

## Prompt 2: website prompt

Bare text: `prompts/2-website-prompt.txt`. The `localcopy-deploy` skill can also fill it in automatically from a client folder.

`````text
# One-shot website prompt: {{Business name}}

You are a senior web designer and front-end developer. Build the complete, publish-ready website for {{Business name}}, a {{type of business}} in {{Neighbourhood}}, {{City}}, in one pass. Use your tool's default stack. Work through every section below, then run the self-check before you reply.

## What you must deliver
- A complete responsive website, mobile first, with the pages listed under Pages.
- The approved copy placed word for word, and the four requirements met.
- A front-end design created for this business, as set out in the Design brief.
- Working contact buttons, SEO fields and structured data.
- Nothing published and nothing invented.

## The four requirements (all four must be met)
1. **Homepage copy.** Use the hero headline, sub-headline, short intro, reasons to choose, trust strip and closing CTA exactly as given. The hero states the value proposition in one screen.
2. **Services content.** One block per service or product in the given order, with the exact names, what is included, the practical line (duration, price or timeline) and the why-choose-us block. If the copy has a second offer section (courses, a shop, memberships), give it its own section.
3. **CTA sections.** Place the contact, trust-building, location and second-offer CTAs from the CTA copy where they sit naturally (see CTA placement). One action per CTA.
4. **Tone adaptation.** The voice card below governs every word you must add yourself: navigation labels, form hints, footer lines, alt text and error messages. Keep them short and in that voice. Never rewrite the given copy to match it.

## Business facts
- Business: {{Business name}}, {{type of business}}, {{Neighbourhood}}, {{City}}
- Address: {{Address}}
- Phone: {{Phone}}
- WhatsApp: {{WhatsApp number}}
- Booking or order link: {{Link}}
- Hours: {{Opening hours}}
- Social links: {{Instagram, Facebook, other}}
- Locations: {{one line per location, if more than one}}

## Design brief (design it, do not template it)
Create a front end that could only belong to this business. Two different businesses must never get the same layout. Derive every choice from these inputs:

- **Place:** {{Neighbourhood}}, {{City}}. Use the place for mood only (light, climate, local character, how people there find and choose a business). Never add facts about the place to the copy.
- **Business and offer:** {{type of business}}. Offer: {{Service names, in order}}.
- **Customers:** {{who the customers are}}. If the copy has a second offer for a different audience, give it its own section, never the hero.
- **Feel from the voice card:** friendly means warm and approachable: soft contrast, rounded shapes, relaxed spacing, welcoming. Professional means calm and trustworthy: restrained palette, clear grid, precise type, orderly spacing. Confident and simple means direct and energetic: high contrast, bold type, short blocks, one obvious action per screen.
- **Where they arrive from:** assume phones first, from Google Maps, search and social links. Put call, directions and booking within one thumb reach.
- **Brand reference:** none given. Create a simple text wordmark. Do not invent a logo symbol.

Decisions you must make and justify from the inputs above:
1. **Palette:** one main colour, one accent, neutral backgrounds. Colours should suit the business type and place, not a default blue or purple.
2. **Type:** one display face and one text face that suit the feel. Readable at phone size.
3. **Layout rhythm:** let the offer and the main action decide. Visual offers (products, food, beauty, interiors, crafts) get image-led cards with labelled photo slots. Appointment businesses get a booking bar that stays visible on mobile. Shops and food businesses make ordering or visiting the clearest thing. Health and professional services get calm, information-first sections. Teaching gets a curriculum layout. Mixed businesses combine two of these.
4. **Imagery:** leave clearly labelled empty slots for real photos of the team, the space and the work. Never use stock photos of people. Use shapes, patterns or icons only as decoration.
5. **Motion:** subtle only. Respect reduced-motion settings.

Hard limits: no sliders that hide content, no autoplay media, no pop-ups, no fake counters, no cookie banners unless the tool requires one.

## Pages
1. Home (homepage copy)
2. Services (services copy)
3. A page for the second offer, only if the copy has one (courses, a shop, memberships)
4. Contact (location CTA, hours, address, buttons, map link)

If your tool can build only one page, build one scrolling page with these anchors in this order: home, services, second offer, contact.

## CTA placement
- Hero: the primary button from the homepage copy.
- After the services: the primary-action CTA (book, order, visit, enquire or get a quote).
- Beside the trust strip: the trust-building blocks.
- Second-offer section, if there is one: its own CTAs.
- Contact section and footer: the call, message, visit and location CTAs.
- Urgency CTAs appear only if they are in the copy below.

## Rules
- Use the copy below word for word. Do not rewrite, shorten, translate or add text.
- Do not invent testimonials, reviews, star ratings, statistics, prices, team names, awards or photos.
- Do not add pages or sections that are not listed. Do not add a blog, a pricing table or a newsletter form.
- If the sheet or copy does not give a link or number for a button, show the button text and say it is not wired yet.
- Show every bracketed placeholder exactly as written, in visible text.

## Button wiring
- Call buttons open a tel: link with the phone number.
- WhatsApp buttons open a wa.me link with the number.
- Booking or order buttons open the link above.
- Directions buttons open a Google Maps search link for the address.
- Only wire a button when its number or link is filled in above.

## SEO and technical
- Give every page its own title and meta description. Use the homepage meta below for the home page.
- One H1 per page, taken from the headline in the copy. Logical heading order.
- Add LocalBusiness JSON-LD in the head. If your tool cannot add custom code, skip it and say so.
- Fast on mobile: compress images, avoid heavy libraries, no layout shift.
- Do not add review or rating markup.

```json
{"@context": "https://schema.org", "@type": "{{SchemaType}}", "name": "{{Business name}}", "address": "{{Address}}", "telephone": "{{Phone}}"}
```

## Approved copy (paste the full output of the copy prompt here: voice card, homepage, services, CTAs)
The voice card governs anything you must write yourself. Everything else is used word for word.

{{PASTE THE COPY HERE}}

## Before you reply: self-check
Check each line. Fix any failure, then continue.
- [ ] Every headline, sub-headline, intro, service, course and CTA text matches the copy below word for word.
- [ ] No testimonial, rating, statistic, price, award, team name or person photo appears that is not in the copy.
- [ ] Every bracketed placeholder is shown as visible text (draft) or absent (final).
- [ ] The home page has one primary button in the hero, and every section ends in one clear action.
- [ ] Call, WhatsApp, booking, directions and social buttons are wired as listed, and work on a phone.
- [ ] Each page has its own title, meta description and one H1.
- [ ] Text contrast passes WCAG AA, tap targets are at least 44 px, every image has alt text.
- [ ] The layout works at 360 px wide without sideways scrolling.
- [ ] The design choices follow the design brief and are not a stock template.

## Your reply
1. The finished site, not published.
2. Five lines on your design choices: palette, type, layout, imagery, and why each suits this place and offer.
3. A list of every place where the text differs from the copy above (it should be empty).
4. A list of every placeholder still visible and every button that is not wired yet.
`````

## How the prompts adapt (dynamic, not fixed)

| Decided from the sheet | What changes |
|------------------------|--------------|
| Business type group | The fields of each offer block: duration and price for appointments, signature items for food, process and turnaround for health, curriculum and fee for teaching, key details and price for products, deliverables and timeline for professional services |
| Primary action | The verb on every button: book, order, visit, enquire, get a quote or call |
| Tone | Friendly, professional or confident and simple, held across all four objectives |
| Channels present | Only the CTAs for channels the sheet gives (booking link, call, message, visit) |
| Second offer | An extra strip, section and CTAs when the business sells something to a different audience (courses, a shop, memberships) |
| Locations | One location CTA per location, up to three |
| Place, offer and customers (Prompt 2) | The colours, type, layout and imagery plan of the website |

## What stays the same for every client

| Part | Same for every client | Changes per client |
|------|-----------------------|--------------------|
| Structure | Voice card, homepage, services, CTAs, verify list | Nothing |
| Limits | Headline 60 characters, intro 60 to 80 words, offer description 35 to 60 words, buttons 2 to 4 words | Nothing |
| Rules | No invented facts, banned phrases, no dashes, one action per section | Claims to avoid |
| Facts | The input sheet fields | Every value |
| Design | Not in Prompt 1 | Created by the builder in Prompt 2 |

## Prompt logic

| Part of the prompts | Why it is there |
|---------------------|-----------------|
| Step 0, decide first | The model reads the sheet and fixes type, action, tone, channels, offer shape and locations before writing, so the prompt adapts instead of assuming a salon. |
| Rules | AI fills gaps with believable false details. Placeholders and a banned list keep the copy publishable. |
| Conversion principles | Seven rules (one action per section, outcome first, specific beats vague, answer the hesitation, checkable proof only, remove friction, honest urgency) turn description into persuasion. |
| Tone | Choosing one tone before writing stops the voice drifting between pages. |
| Objective modules | Each of the four objectives has its own limits so the output can be checked. |
| Output format | Fixed headings make every client's result comparable and easy to paste. |
| Self-check | The model verifies its own limits and rules before it replies. |
| Design brief (Prompt 2) | Tells the builder to design from place, offer, customers and voice, and forbids a stock template, invented proof and fake photos. |

## How it covers the task

| Task requirement | Where it is met |
|------------------|-----------------|
| Homepage copy with a strong value proposition | Prompt 1, Step 4 |
| Service descriptions based on business type | Prompt 1, Step 5 |
| Persuasive CTA sections | Prompt 1, Step 6 |
| Adapt tone and language for different local businesses | Prompt 1, Step 3 |
| Content ready to publish | Prompt 1, rules and verify list. Prompt 2, self-check and reply format |

## Examples

- `input-sheets/the-shvet-salon-academy.txt`: the real client of this project, a salon with an academy. Its generated copy is in `copy-projects/the-shvet-salon-academy/`.
- `input-sheets/examples-fictional/cafe.txt` and `clinic.txt`: made-up sheets with different types, actions and tones, for testing that the prompt adapts.

## What has not been tested

I have not run these prompts in ChatGPT, Gemini or a fresh Claude chat. The Shvet copy was produced with the `localcopy` skills, which follow the same rules and pass the audit script. Run Prompt 1 on the three sheets and read each result before relying on it.
