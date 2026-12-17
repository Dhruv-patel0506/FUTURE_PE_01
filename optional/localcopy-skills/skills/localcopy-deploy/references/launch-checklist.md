# Launch Checklist

## Contents
- Before you publish
- On launch day
- After launch

## Before you publish
- [ ] `localcopy-audit` passed on the final copy files.
- [ ] No placeholder text is visible on any page (search the page for "[").
- [ ] Every price, duration, course fee and offer on the page is confirmed by the owner in writing.
- [ ] Name, address and phone match the Google Business Profile exactly.
- [ ] Every button works: call, WhatsApp, booking, directions, social links. Test each on a phone.
- [ ] Opening hours are correct, including holidays.
- [ ] `python3 scripts/check_live_copy.py <client-folder> --url <preview-url>` passes.
- [ ] No invented testimonials, ratings, statistics or stock photos of people.
- [ ] Customer reviews from other sites are not copied as testimonials without the reviewer's permission.
- [ ] Each page has its own title, meta description and one H1.
- [ ] Images have alt text that describes what is shown.
- [ ] The site is readable on a small phone and loads without long waits on mobile data.
- [ ] A privacy or contact-consent line exists if the site collects enquiries.

## On launch day
- [ ] Publish to the free address first and review it on a real phone.
- [ ] Connect the custom domain, if the plan allows it, and confirm HTTPS works.
- [ ] Add the site to Google Search Console and verify the domain.
- [ ] Submit the sitemap if the tool creates one.
- [ ] Add the website address to the Google Business Profile and the social profiles.

## After launch
- [ ] Check the live page against the copy again after any edit by a person or an AI tool.
- [ ] Re-run `localcopy-status` monthly. It flags copy older than the brief.
- [ ] Update prices, hours and course dates in the brief first, then in the copy, then on the site.
