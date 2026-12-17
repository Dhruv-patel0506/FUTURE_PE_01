# One-shot website prompt: The Shvet Salon & Academy

> DRAFT: placeholders are still open. Use for a test build only. Do not publish.

You are a senior web designer and front-end developer. Build the complete, publish-ready website for The Shvet Salon & Academy, a unisex salon and hair academy in Nizampura, Vadodara, in one pass. Use your tool's default stack. Work through every section below, then run the self-check before you reply.

## What you must deliver
- A complete responsive website, mobile first, with the pages listed under Pages.
- The approved copy placed word for word, and the four requirements met.
- A front-end design created for this business, as set out in the Design brief.
- Working contact buttons, SEO fields and structured data.
- Nothing published and nothing invented.

## The four requirements (all four must be met)
1. **Homepage copy.** Use the hero headline, sub-headline, short intro, reasons to choose, trust strip and closing CTA exactly as given. The hero states the value proposition in one screen.
2. **Services content.** One block per service in the given order, with the exact names, what is included, duration and price lines, and the why-choose-us block. Add an Academy section for the courses.
3. **CTA sections.** Place the booking, trust-building, location and academy CTAs from the CTA copy where they sit naturally (see CTA placement). One action per CTA.
4. **Tone adaptation.** The voice card below governs every word you must add yourself: navigation labels, form hints, footer lines, alt text and error messages. Keep them short and in that voice. Never rewrite the given copy to match it.

## Business facts
- Business: The Shvet Salon & Academy, unisex salon and hair academy, Nizampura, Vadodara
- Address: Siddharth Crest, Bus Stand, 401/402, Nizampura Rd, opp. Nizampura, Natasha Park 2, Ram Wadi, Vadodara, Gujarat 390024
- Phone: +91 79848 04559
- Hours: 11 a.m. to 8 p.m., every day
- Instagram: https://www.instagram.com/theshvetsalon

## Design brief (design it, do not template it)
Create a front end that could only belong to this business. Two different businesses must never get the same layout. Derive every choice from these inputs:

- **Place:** Nizampura, Vadodara. Use the place for mood only (light, climate, local character, how people there find and choose a business). Never add facts about the place to the copy.
- **Business and offer:** unisex salon and hair academy. Services: Hair Coloration Specialist, Hair Styling, Bridal & Occasion Makeup, Men's Grooming, Salon Treatments. Academy courses: Hair Color Fundamentals, Hair Health & Product Selection, Face Shape, Skin Tone & Styling.
- **Customers:** Women and men in Vadodara who want expert hair color, styling, makeup or grooming, and people who want to learn hair color and styling professionally. A second audience wants to learn the craft: give it its own section and page, never the hero.
- **Feel from the voice:** warm and approachable: soft contrast, rounded shapes, relaxed spacing, welcoming.
- **Where they arrive from:** assume phones first, from Google Maps, search and social links. Put call, directions and booking within one thumb reach.
- **Brand reference:** if you can open https://shvetsalon.com/, take only the logo and brand colours from it. Never copy its text or layout.

Decisions you must make and justify from the inputs above:
1. **Palette:** one main colour, one accent, neutral backgrounds. Colours should suit the business type and place, not a default blue or purple.
2. **Type:** one display face and one text face that suit the feel. Readable at phone size.
3. **Layout rhythm:** let the offer decide. Visual services (hair, makeup, food, interiors) get image-led cards with labelled photo slots. Appointment businesses get a booking bar that stays visible on mobile. Clinics get calm, information-first sections. Training gets a curriculum layout.
4. **Imagery:** leave clearly labelled empty slots for real photos of the team, the space and the work. Never use stock photos of people. Use shapes, patterns or icons only as decoration.
5. **Motion:** subtle only. Respect reduced-motion settings.

Hard limits: no sliders that hide content, no autoplay media, no pop-ups, no fake counters, no cookie banners unless the tool requires one.

## Pages
1. Home (homepage copy)
2. Services (services copy)
3. Academy (the 'Academy courses' part of the services copy, plus the academy CTAs)
4. Contact (location CTA, hours, address, buttons, map link)

If your tool can build only one page, build one scrolling page with these anchors in this order: home, services, academy, contact.

## CTA placement
- Hero: the primary button from the homepage copy.
- After the services: the booking-first CTA.
- Beside the trust strip: the trust-building blocks.
- Academy section: the academy enrolment CTAs.
- Contact section and footer: call, WhatsApp, visit-in-person, location CTAs and the guidance-first CTA.
- Urgency CTAs appear only if they are in the copy below.

## Rules
- Use the copy below word for word. Do not rewrite, shorten, translate or add text.
- Do not invent testimonials, reviews, star ratings, statistics, prices, team names, awards or photos.
- Do not add pages or sections that are not listed. Do not add a blog, a pricing table or a newsletter form.
- Show every bracketed placeholder exactly as written, in visible text.

## Button wiring
- Call buttons open tel:+917984804559
- WhatsApp buttons: number not supplied yet. Show the button text only.
- Booking buttons: no booking link yet. Point them to the contact section of the page.
- Directions buttons open https://www.google.com/maps/search/?api=1&query=The+Shvet+Salon+%26+Academy+Siddharth+Crest%2C+Bus+Stand%2C+401%2F402%2C+Nizampura+Rd%2C+opp.+Nizampura%2C+Natasha+Park+2%2C+Ram+Wadi%2C+Vadodara%2C+Gujarat+390024
- Instagram links open https://www.instagram.com/theshvetsalon

## SEO and technical
- Give every page its own title and meta description. Use the homepage meta below for the home page.
- One H1 per page, taken from the headline in the copy. Logical heading order.
- Add LocalBusiness JSON-LD in the head. If your tool cannot add custom code, skip it and say so.
- Fast on mobile: compress images, avoid heavy libraries, no layout shift.
- Do not add review or rating markup.

```json
{
  "@context": "https://schema.org",
  "@type": "BeautySalon",
  "name": "The Shvet Salon & Academy",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Siddharth Crest, Bus Stand, 401/402, Nizampura Rd, opp. Nizampura, Natasha Park 2, Ram Wadi, Vadodara, Gujarat 390024",
    "addressLocality": "Vadodara"
  },
  "telephone": "+91 79848 04559",
  "sameAs": [
    "https://www.instagram.com/theshvetsalon"
  ]
}
```

## Voice card (governs anything you must write yourself)
# Voice card: The Shvet Salon & Academy

- **Profile:** friendly. Salon clients are the main audience and want warmth and clear guidance. Course copy borrows the short, outcome-first sentences of confident_simple.

### How we sound
- A warm, expert neighbour who explains before she starts.
- Short to medium sentences, "you" and "we", everyday words.
- Specific about what happens and who it is for.

### Do
- Name the real credential: a former L'Oréal India Technical Educator.
- Describe what a client gets: shade guidance, a style that fits face shape and skin tone.
- Keep course lines plain: what is taught, by whom, how to enquire.

### Avoid
- Career, income or placement promises for the academy.
- "Certified" or "official partner" wording about L'Oréal.
- More than one exclamation mark per section, and slang the owner has not used.

### Spelling
- Use "color" as the owner's site and service names do. Confirm with the owner.

### Sample lines
- **Hero sub-headline:** Hair, makeup and grooming in Vadodara, led by a former L'Oréal India Technical Educator.
- **CTA supporting line:** Tell us what you have in mind, and we'll suggest what suits you.
- **Service benefit line:** A color that suits your skin tone, with shade guidance first

### Owner edits
- None yet. Ask: "Would you say these lines to a customer? Mark any you would change."

## Copy: Home
# Homepage copy: The Shvet Salon & Academy

### Meta
- **Page title:** Salon & Academy in Vadodara | The Shvet Salon
- **Meta description:** Hair color, styling, bridal makeup and men's grooming in Nizampura, Vadodara, plus professional hair academy courses. Book your visit today.

### Hero
- **Headline:** Hair color and styling that suit your face and skin tone
- **Sub-headline:** Hair, makeup and grooming in Vadodara, led by a former L'Oréal India Technical Educator.
- **Primary button:** Book your transformation
- **Secondary link:** See our services

### Intro
- **Heading:** Beauty guidance that starts with you
- **Body:**

  The Shvet Salon & Academy is a unisex salon in Nizampura, Vadodara. We plan hair color, styling, makeup and grooming around your hair type, face shape, skin tone and lifestyle, so the result feels like you.

  Shveta Bhabhor, a former L'Oréal India Technical Educator, leads the team. Book a visit for color, a new style or bridal makeup, or ask about our academy courses.

### Why choose us
1. **Planned around you.** Every look considers your hair type, face shape, skin tone and lifestyle.
2. **Expert hair color knowledge.** Shveta Bhabhor spent 9+ years as a Technical Educator with L'Oréal India.
3. **A salon that also teaches.** The Shvet Academy trains people in hair color, product selection and styling.

### Trust strip
- Rated 4.9 from 227 Google reviews
- 18+ years of experience
- 22K+ students trained

### Academy strip
- **Heading:** Learn hair color and styling professionally
- **Sentence:** The Shvet Academy teaches hair color fundamentals, hair health and product selection, and face shape, skin tone and styling.
- **Button:** Explore the academy

### Closing CTA
- **Heading:** Ready for a look that suits you?
- **Sentence:** Book your visit, or message us on Instagram with your questions.
- **Button:** Book your visit

## Copy: Services
# Services page copy: The Shvet Salon & Academy

### Hair Coloration Specialist
- **Benefit line:** A color that suits your skin tone, with shade guidance first
- **Description:** Choose from custom color, highlights and grey coverage, with shade guidance before we begin. Your color is planned around your skin tone and hair type, so you know what to expect. Shveta Bhabhor, a former L'Oréal India Technical Educator, leads the team.
- **What's included:**
  - Custom color
  - Highlights
  - Grey coverage
  - Shade guidance
- **Duration and price:** [Duration] · Starting at [Starting price]
- **Best for:** Anyone who wants a color that suits their skin tone, from a refresh to grey coverage
- **Button:** Book hair color

### Hair Styling
- **Benefit line:** A finish that fits the occasion, from sleek to curled
- **Description:** Blow-dry, curls, waves, a sleek finish or party styling, chosen to suit your hair type and face shape. Tell us where you are going, and we'll plan a style that works for the occasion and for your hair.
- **What's included:**
  - Blow-dry
  - Curls and waves
  - Sleek finish
  - Party styling
- **Duration and price:** [Duration] · Starting at [Starting price]
- **Best for:** Anyone with a party, event or everyday styling need
- **Button:** Book hair styling

### Bridal & Occasion Makeup
- **Benefit line:** Camera-ready hair and makeup for your big day
- **Description:** Camera-ready hair and makeup for weddings and other events. We plan the look around your skin tone and personality, so you feel like yourself in the photos. Share your date and the style you have in mind, and we'll take it from there.
- **What's included:**
  - Camera-ready makeup
  - Camera-ready hair styling
  - [Add: trial session and touch-up details]
- **Duration and price:** [Duration] · Starting at [Starting price]
- **Best for:** Brides, wedding guests and anyone with an event
- **Button:** Book bridal makeup

### Men's Grooming
- **Benefit line:** A sharp haircut and a beard shaped to suit you
- **Description:** Haircuts, beard shaping and styling for men, planned around your face shape and hair type. If you color your beard, ask for a beard color consultation first. Tell us how you like to look, and we'll suggest what works.
- **What's included:**
  - Haircuts
  - Beard shaping
  - Styling
  - Beard color consultation
- **Duration and price:** [Duration] · Starting at [Starting price]
- **Best for:** Men who want a sharp haircut and a shaped beard
- **Button:** Book men's grooming

### Salon Treatments
- **Benefit line:** Smoother, straighter hair with care-focused service
- **Description:** Smoothening, straightening and waxing, delivered with a focus on care. Tell us about your hair and what you want to change, and we'll suggest the treatment that fits. Ask us what to expect before you book.
- **What's included:**
  - Smoothening
  - Straightening
  - Waxing
- **Duration and price:** [Duration] · Starting at [Starting price]
- **Best for:** People who want smoother, straighter hair or waxing
- **Button:** Book a treatment

## Why customers choose The Shvet Salon & Academy
1. **Planned around you.** We consider your hair type, face shape, skin tone and lifestyle, so the result suits you.
2. **Expert hair color knowledge.** Shveta Bhabhor, a former L'Oréal India Technical Educator, has 18+ years of experience.
3. **A salon that also teaches.** The Shvet Academy trains people in hair color, product selection and styling.

## Academy courses

### Hair Color Fundamentals
- **Benefit line:** A clear foundation in hair color
- **Description:** Learn the fundamentals of hair color from Shveta Bhabhor, a former L'Oréal India Technical Educator who has trained 22K+ students. This module is part of The Shvet Academy, the professional education wing of the salon. Ask us how to join.
- **What you learn:**
  - Hair color fundamentals
  - [Add: topics covered]
  - [Add: practical or theory split]
- **Duration and fee:** [Course duration] · [Course fee]
- **Who it is for:** [Who the course suits, such as beginners or working stylists]
- **Button:** Enquire about course

### Hair Health & Product Selection
- **Benefit line:** Pick the right products for each client's hair
- **Description:** Understand hair health and how to choose products that suit each client. This module is taught at The Shvet Academy, the professional education wing of the salon, by a former L'Oréal India Technical Educator with 18+ years of experience.
- **What you learn:**
  - Hair health
  - Product selection
  - [Add: topics covered]
- **Duration and fee:** [Course duration] · [Course fee]
- **Who it is for:** [Who the course suits, such as beginners or working stylists]
- **Button:** Enquire about course

### Face Shape, Skin Tone & Styling
- **Benefit line:** Match each style to face shape and skin tone
- **Description:** Learn how face shape and skin tone guide your styling choices, so your advice suits each client. This module is taught at The Shvet Academy, the professional education wing of the salon, by Shveta Bhabhor, a former L'Oréal India Technical Educator.
- **What you learn:**
  - Face shape
  - Skin tone
  - Styling choices
  - [Add: topics covered]
- **Duration and fee:** [Course duration] · [Course fee]
- **Who it is for:** [Who the course suits, such as beginners or working stylists]
- **Button:** Enquire about course

## Copy: CTA blocks
# CTA sections: The Shvet Salon & Academy

## A. Contact and booking CTAs

**1. Booking-first**
- **Headline:** Book your transformation
- **Supporting line:** Choose a service and a time that suits you.
- **Button:** Book appointment

**2. Call-first**
- **Headline:** Prefer to talk it through?
- **Supporting line:** Call us on +91 79848 04559, and we'll help you choose a service.
- **Button:** Call us now

**3. WhatsApp-first**
- **Headline:** Have a question? Message us
- **Supporting line:** Tell us what you have in mind, and we'll suggest what suits you.
- **Button:** Message on WhatsApp

**4. Visit-in-person**
- **Headline:** Visit us in Nizampura
- **Supporting line:** Find us at Siddharth Crest, Nizampura Road. Open 11 a.m. to 8 p.m. every day.
- **Button:** Get directions

**5. Guidance-first**
- **Headline:** Not sure what suits you?
- **Supporting line:** Tell us about your hair, and we'll suggest a color or style that fits.
- **Button:** Get personal advice

## B. Trust-building blocks

**1. Shade guidance with your color**
Our hair color service includes shade guidance, so you choose with help. We plan your color around your skin tone and hair type.

**2. Led by a trained educator**
Shveta Bhabhor is a former L'Oréal India Technical Educator with 18+ years of experience. Her knowledge shapes both the salon services and the academy courses.

**3. Rated 4.9 on Google**
Our Google listing shows a 4.9 rating from 227 reviews. Read what clients say there before you book.

## C. Location-based CTAs

**1. Hair and beauty in Nizampura, Vadodara**
- **Button:** Book appointment

**2. Find us on Nizampura Road**
- **Supporting line:** Siddharth Crest, 401/402, Nizampura Road, Vadodara 390024.
- **Button:** Get directions


## E. Academy enrolment CTAs

**1. Enquire about a course**
- **Headline:** Want to learn the craft?
- **Supporting line:** Ask about the three academy modules and how to join.
- **Button:** Request academy details

**2. Ask before you decide**
- **Headline:** Questions about the academy?
- **Supporting line:** Message us on Instagram or call us before you decide on a course.
- **Button:** Message on Instagram

## F. Button labels for the site builder

- Book appointment
- Call us now
- Get directions
- Message on Instagram
- Request academy details
- Explore the academy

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
