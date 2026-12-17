# Lovable or Framer: choosing for a local business site

## Contents
- Facts to verify before you quote anything
- Side by side
- Which one to pick
- What both tools get wrong with copy

## Facts to verify before you quote anything

Plans, prices and limits change. The notes below were true in December 2026. Before telling an owner a price or a limit, open the live pricing page of each tool and confirm it.

## Side by side

| Question | Lovable | Framer |
|----------|---------|--------|
| How you build | Describe the site in chat. The AI writes the code. | Describe the layout to the AI, then edit on a visual canvas. |
| Best when | You want a working site fast from one prompt, and you are comfortable fixing it by chat. | You want visual control over spacing, fonts and sections, and the owner may edit later. |
| Editing later | By chat, or in the code through GitHub sync. | Click the text and type. No code needed. |
| Free preview or URL | Publishing gives a free lovable.app address with HTTPS. | A free Framer subdomain on the free plan. |
| Own domain | Needs a paid plan. | Needs a paid site plan. |
| Cost to publish | Publishing itself does not use credits. Chat edits do. | Free plan has monthly AI credits and limits. Paid plans raise limits. |
| Code ownership | Two-way sync to GitHub. You can move the code elsewhere. | Hosted in Framer. Export is limited. |
| SEO controls | Set through prompts and the page code. Check titles, descriptions and headings after the build. | Built-in fields for title, description, slug and indexing on each page. |
| Structured data (JSON-LD) | Ask in chat to add it to the head. | Add through custom code in site settings, if the plan allows it. |
| Forms and CMS | Possible with a backend, set up through chat. | Built-in CMS collections on paid plans. Simple forms. |
| Main risk | The AI rewrites copy or invents sections. | The AI layout may need manual tidy-up on mobile. |

## Which one to pick

- **Owner will change prices, hours or text often, and is not technical:** Framer.
- **You want the code on GitHub, or a custom feature later:** Lovable.
- **Speed matters most and a test build is enough:** Lovable.
- **The owner is particular about how it looks:** Framer.
- **Budget is zero for now:** both publish to a free address. Ask the owner to decide on a domain before launch.
- **Unsure:** build the same copy in both and score them with `templates/tool-comparison.md`.

## What both tools get wrong with copy

- They rewrite your headings "to sound better". The build prompt says to use the copy verbatim, and `scripts/check_live_copy.py` catches it if they do not.
- They add testimonials, star ratings, statistics and "trusted by" logos that are not true. Delete every one of them.
- They add pages or sections nobody asked for, such as a blog or a pricing table.
- They fill empty image slots with stock photos of people. Replace these with real photos of the business.
- They drop the placeholders you left in on purpose, or fill them with invented values.
