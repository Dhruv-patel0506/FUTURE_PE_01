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
