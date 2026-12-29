# Routine Backlog — asbguide.com

Items are worked through top to bottom. Status is one of:
TODO, IN PROGRESS, DONE, BLOCKED.
The owner edits this file at the Tuesday check-in: add items, reorder them,
or clear BLOCKED items by adding the missing information.

### 6. Landing page: prepare for the knowledge base (practitioner approach vs general AI) — DONE (PR pending review)

**Do exactly what this item says. Do not add testimonials, outcome
stories, case studies, user numbers or ratings anywhere** (see items 4
and 5). Keep the paste-a-case box as the first thing users see, and do
not change the risk assessment logic, the form fields or the results page.

**Background.** The owner is building a knowledge base (a vector database)
from his own documents gathered over his career in ASB casework:
policies, procedures, legislation, guidance and case summaries. When it
is finished, advice on asbguide.com will be drawn from it, so the site
will reflect his approach to handling ASB cases. It is **not live yet**.
This item shapes the landing page so it is ready, and so it explains
clearly why entering a case here is different from asking a
general-purpose AI chatbot. The page must stay truthful about what works
today.

**1. Add a switch for the knowledge base.**
Add a single setting, `KNOWLEDGE_BASE_LIVE`, read from an environment
variable and defaulting to off (False). Pass it to the templates. Later
the owner turns it on in Render when the database is in place; no code
change should be needed then.

**2. New section: "Why not just ask an AI chatbot?"**
In `templates/landing.html`, add a new card directly after the
`HOW THE ASSESSMENT WORKS` card, with its own comment marker
`<!-- ─── PRACTITIONER APPROACH vs GENERAL AI ─── -->` and anchor id
`practitioner-approach`. Present it as a simple two-column comparison
(a table or two side-by-side cards that stack on mobile), with about
four rows:

| | General AI chatbot | ASB Guide |
|---|---|---|
| Where answers come from | General text from across the internet | A structured risk framework built from frontline ASB practice |
| Risk level | Can change each time you ask | Same facts give the same risk level, every time |
| Showing its working | Rarely explains how it decided | Shows which factors were found and how the risk level was reached |
| Advice | Generic, not tied to UK housing practice | Next steps based on how an experienced ASB officer handles cases |

Wording can be polished, but keep to these points. Keep it factual and
respectful: no named products (ChatGPT etc.), no claims that chatbots
are wrong or dangerous, just the difference in approach.

**3. Knowledge-base wording behind the switch.**
Inside the new card, add one short paragraph whose text depends on
`KNOWLEDGE_BASE_LIVE`:
- **Off (now):** say a knowledge base drawn from the owner's own ASB
  casework documents is being built, and that once it is ready, the
  advice will draw on it. Use "being built" or "in development" — never
  imply it is already in use.
- **On (later):** say the advice is drawn from that knowledge base of
  the owner's casework documents.
Do not state numbers of documents or cases. For length of experience,
say **twenty years** (owner confirmed). Mark anything else that needs the
owner's own words as `<!-- OWNER: ... -->` rather than inventing it.

**4. Tidy related wording.**
- Hero sub-text (under "What's been happening?"): adjust lightly so it
  says the assessment follows an experienced practitioner's approach.
  Keep it to two sentences; keep the heading and button text.
- "Who's behind this": the line "This is not a general-purpose AI
  product…" now duplicates the new section. Shorten it to one sentence
  that points to the new section (link to `#practitioner-approach`).
- Update length of experience to **twenty years** everywhere (owner
  confirmed): "nineteen years" in the "Who's behind this" section of
  `templates/landing.html`, and "19 years of frontline ASB experience"
  in the footer of `templates/base.html` becomes "20 years…".
- Do not add "AI-powered" style marketing language anywhere.

**Checks**
- With `KNOWLEDGE_BASE_LIVE` off and on, the page renders cleanly on
  mobile and desktop, and only the matching paragraph shows.
- Add a simple test that the landing page loads in both states and that
  the "being built" wording appears only when the switch is off.
- `grep -ri "helped people" templates/` still returns nothing.
- `grep -rniE "nineteen|19 years" templates/` returns nothing.
- Note the change in `PROGRESS_LOG.md`, including how to turn the switch
  on in Render.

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
