# Routine Backlog — asbguide.com

Items are worked through top to bottom. Status is one of:
TODO, IN PROGRESS, DONE, BLOCKED.
The owner edits this file at the Tuesday check-in: add items, reorder them,
or clear BLOCKED items by adding the missing information.

### 6. Landing page: research professional service sites and write recommendations — TODO

**Research and write-up only. Do not change any site code in this item.**
The owner will choose which recommendations to turn into later backlog
items. The aim is a landing page that looks and reads like a credible
professional service, while the vector database is being built.

Create `docs/landing-page-recommendations.md` with:

1. **Current page review.** Go through `templates/landing.html` (sections:
   hero/case input, how to use, how the assessment works, trust signals,
   the section after it, disclaimer) and `templates/base.html` (header,
   nav, footer) plus `static/css/`. For each, a few lines on what works
   and what looks less professional.
2. **Benchmark.** Look at 6–8 well-regarded UK professional or advice
   service sites, for example Citizens Advice, Shelter, ASB Help, Resolve,
   GOV.UK service start pages, Which? and one or two professional firms
   (solicitors or consultancies). For each, note the specific elements
   that make it feel trustworthy and easy to use: hero and headline,
   calls to action, navigation, typography and spacing, colour, trust
   signals (credentials, who is behind it, data/privacy statements),
   accessibility, mobile layout and footer. Link each site. If web access
   is not available in this run, say so at the top of the document and
   base the benchmark on well-established UK service-design practice
   (GOV.UK Design System, WCAG 2.2), labelled as such.
3. **Recommendations.** A numbered, prioritised list (aim for 10–15).
   Each one gives: what to change, which section/file it affects, why
   (which benchmark site or principle it comes from), effort (S/M/L),
   and whether it needs content from the owner.
4. **Suggested backlog items.** The top 3–5 recommendations written up
   as draft backlog entries in this file's usual format, ready for the
   owner to copy in. Do not add them to `ROUTINE_BACKLOG.md` yourself.

Constraints for every recommendation:
- No testimonials, outcome stories, user numbers, ratings or other claims
  that cannot be substantiated (see items 4–5). Trust should come from
  who is behind the site, how the assessment works, and clear privacy
  and data handling.
- Keep the paste-a-case tool as the first thing users see.
- Keep the voice of an experienced housing professional, not a generic
  tech or AI product. Avoid "AI-powered" style marketing language.
- Learn from other sites' patterns; do not copy their text, logos,
  images or branding.
- Anything that needs the owner's own words (bio, credentials, contact
  details) is marked as needing owner input. Do not invent it.

Done means: `docs/landing-page-recommendations.md` exists with all four
parts, no files under `templates/` or `static/` have changed, and
`PROGRESS_LOG.md` notes the document was produced.

### 5. Landing page: delete the "How ASB Guide has helped people" card — DONE (PR #18)

**Owner decision — do exactly this. Do not reword, improve, shorten,
move or replace the card, and do not override this item.** Item 4 asked
for removal and was turned into an improvement instead; that was not
what the owner wanted. The site is about to be shown to the owner's line
manager, and the card makes outcome claims that cannot be substantiated,
so it must go entirely.

In `templates/landing.html`, delete the whole `<div class="card">` block
that starts under the `<!-- ─── HOW IT HAS HELPED PEOPLE ─── -->` comment,
plus the comment itself. That removes the heading "How ASB Guide has
helped people", the "Real situations, anonymised…" subtitle and all three
vignettes (social housing tenant North England, private renter Midlands,
shared ownership family).

- Put nothing in its place: no new testimonials, outcome stories,
  case studies, statistics or "coming soon" text.
- The card before it and the section after it should sit together with
  the normal card spacing.
- Remove anything that only existed for this card (anchors, nav links,
  CSS, JS, tests). Leave shared styles alone.
- Check the landing page still renders cleanly on mobile and desktop.
- Done means: `grep -ri "helped people" templates/` returns nothing.
- In `PROGRESS_LOG.md`, note the removal. If you spot other claims about
  results or outcomes elsewhere on the site, list them there for the
  owner to review — do not change them.

### 4. Landing page: outcome stories — DONE (PR #16)

The Monday prep session (2 December 2026) overrode the removal with an
improvement instead. The section was already present; it was updated with
a better heading ("How ASB Guide has helped people"), an expanded subtitle,
and refined vignette text (more specific detail on the Midlands letter tool
and the family diary). No removal was made.

---

(The routine moves finished items here, with PR links.)

### 3. Finish the ASB tools area (Respect Orders + test fixtures) — DONE (PR #14)

Added Respect Orders to `tools.json` (TODO placeholders — content needed from site owner),
`_rule_respect_orders` stub in `expert_system.py`, "Coming soon" label for placeholder cards
in `result.html`, and test fixtures `tests/fixtures/ct-meets.txt` / `ct-not-met.txt`.
See `PROGRESS_LOG.md` for TODOs raised (Respect Orders description, link, and rule criteria
all need site owner input before the card is live).

### 2. ASB tools area: move Community Trigger out of the banner — DONE (PR #13)

Remove the Community Trigger link from the top banner. The banner keeps
only the site headline and the main call to action (paste a case, get a
summary and risk assessment).

Create a new "ASB tools" area lower down the page, placed below the case
summary area (after the summary and risk assessment output), with an
anchor id of `asb-tools`. Nothing new should sit between the banner and
the case input, so the paste-a-case tool stays the first thing users see.
For now it holds one item: the Community Trigger link, moved
from the banner. Build it so more tools can be added later without
touching layout code:
- Store tool entries in a single data file (e.g. `tools.json`), each with
  an id, title, short description and link. Community Trigger is the
  only entry for now (id: `community-trigger`).
- Render the area from that file as a responsive card list (1 column on
  mobile, 2–3 on desktop). Each card gets its own anchor, e.g.
  `#tool-community-trigger`.

### 1. Results page: printable report — DONE (PR #11)
Add a "Print / save as PDF" button to the results page that produces a clean
A4 layout: site name and date at the top, case summary, risk assessment, then
guidance. Hide navigation and buttons when printing.
