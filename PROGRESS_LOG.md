# Progress Log — asbguide.com

Entries added by the Tuesday routine. Most recent first.

---

## 2026-12-29 — Backlog item 6: Landing page prepared for the knowledge base

**Branch:** backlog/knowledge-base-landing

- `app.py`: new `KNOWLEDGE_BASE_LIVE` setting read from the environment (default off;
  "1/true/yes/on" turn it on), passed to all templates via a context processor.
- `templates/landing.html`: new "Why not just ask an AI chatbot?" card (id
  `practitioner-approach`) straight after "How the assessment works", with the
  four-row comparison table (scrolls sideways on narrow screens rather than stacking).
  One paragraph switches on `KNOWLEDGE_BASE_LIVE`: "being built" when off, "drawn from
  a knowledge base" when on. No document or case numbers.
- Hero sub-text reworded (two sentences, mentions an experienced practitioner's approach).
- "Who's behind this": the general-purpose-AI line is now one sentence linking to
  `#practitioner-approach`. "nineteen years" -> "twenty years"; footer in `base.html`
  "19 years" -> "20 years".
- `tests/test_landing.py` (new): page loads with switch off and on, and the "being built"
  wording shows only when off. All 3 tests pass. `grep` checks for "helped people",
  "nineteen" and "19 years" in `templates/` return nothing.

**To turn the switch on in Render:** Dashboard -> the asbguide service -> Environment ->
add `KNOWLEDGE_BASE_LIVE` = `true` -> save (Render redeploys). Remove it or set `false`
to turn it off. No code change needed.

**Decisions made:**
- Chose a table (allowed by the item) wrapped in `overflow-x:auto` instead of stacking
  cards, to keep the wording exactly in rows. I did not do a visual check in a browser.
- Added a hidden `<!-- OWNER: ... -->` comment in the "on" wording asking the owner to
  check it when the database is ready. Used "the site owner's own" rather than first person.

**BLOCKED:** none.

**Suggested next items:** none queued; the backlog has no further TODOs.

---

## 2026-12-09 — Backlog item 5: Delete "How ASB Guide has helped people" card

**Branch:** backlog/delete-helped-people-card-exec

Removed the entire `<!-- ─── HOW IT HAS HELPED PEOPLE ─── -->` comment and its
`<div class="card">` block from `templates/landing.html`. The block contained the
heading "How ASB Guide has helped people", the "Real situations, anonymised…"
subtitle, and three vignettes (social housing tenant North England; private renter
Midlands; shared ownership family).

Nothing was put in its place. The "How the assessment works" card and the "Trust
signals" card now sit together with normal card spacing.

`grep -ri "helped people" templates/` returns nothing. ✅

No shared styles, anchors, or JS existed solely for this card — nothing else removed.

**Other outcome claims noted for owner review:**
- `templates/terms-of-service.html:250` — liability disclaimer mentioning "outcome of an ASB case". This is a protective disclaimer, not an outcome claim; noted for completeness.
- `templates/asb/result.html:166` — "covering letter you can send as-is to your landlord, council, or housing officer." Functional description of the letter tool output. Not an outcome claim.

---

## 2026-11-24 — Backlog item 3: ASB tools continuation (Respect Orders + test fixtures)

**Branch:** feat/asb-tools-continuation

### Starting state

PR #13 (merged 2026-11-17) completed item 2 in full:
- Community Trigger removed from top banner ✅
- `data/tools.json` exists with the Community Trigger entry ✅
- `expert_system.py` has `_rule_community_trigger()` and `check_tool_links()` ✅
- `service.py` passes `tool_links` and `all_tools` to both free and premium result dicts ✅
- `result.html` renders the ASB tools card from `all_tools`, with `#tool-{id}` anchors,
  and shows tool links in the "What to do now" card ✅
- No test fixtures exist at `tests/fixtures/` — that directory is new ✅

This run adds:
- Respect Orders entry to `tools.json` (description + link are TODO placeholders)
- `_rule_respect_orders` stub in `expert_system.py` (always returns False)
- "Coming soon" label in `result.html` for cards with `link == "#"`
- `tests/fixtures/ct-meets.txt` and `tests/fixtures/ct-not-met.txt`

### TODOs raised

- **Respect Orders description and link**: placeholder `"TODO: description to be supplied"` and
  `"#"` are in `tools.json`. Content must come from the site owner before the card shows real
  information. See `data/tools.json`.
- **Respect Orders rule criteria**: `_rule_respect_orders()` in `expert_system.py` is stubbed
  as always-false. Criteria must come from the site owner. Do not invent.
- **Community Trigger rule — criteria not checked automatically** (documented in function
  docstring in `expert_system.py`):
  - Whether each complaint is a "qualifying complaint"
  - The one-month reporting window (incident → complaint)
  - The six-month application window (first complaint → trigger application)
  - Harm to the victim as a qualifying factor
  - Adequacy of the response (the trigger requires inadequate response, not just three complaints)
  These require per-incident date data the site does not currently capture.

### Done / Not Done

- [x] Banner has no Community Trigger link (done in PR #13)
- [x] `data/tools.json` holds two entries: Community Trigger (working link) and Respect Orders (Coming soon)
- [x] The ASB tools card renders both entries; Respect Orders shows "Coming soon" label, not a broken link
- [x] Grid uses `repeat(auto-fit,minmax(240px,1fr))` — 1/2/3 columns at narrow/medium/wide viewports
- [x] Adding a third entry to `tools.json` shows a third card with no code changes _(verified by design: all cards rendered from data)_
- [x] Community Trigger rule fires for `ct-meets.txt` case (4 prev incidents, complaint made, weekly) → link appears in overview
- [x] Community Trigger rule does not fire for `ct-not-met.txt` case (0 prev incidents, no prior action, one-off) → no link
- [x] No overview links to Respect Orders while its rule is stubbed (always returns False)
- [x] `tests/fixtures/ct-meets.txt` and `tests/fixtures/ct-not-met.txt` saved
- [x] PROGRESS_LOG.md has starting state, TODOs, and this checklist

---

## 2026-10-27 — Backlog item 1: printable report

**Branch:** feat/results-print  
**PR:** #11

Added print/PDF support to `templates/asb/result.html`:

- `{% block head %}` with `@media print` CSS — A4 page, hides nav/footer/buttons, cleans
  card styles, preserves badge colours with `print-color-adjust: exact`
- Print-only header: "ASB Guide / Case Assessment Report" left, "asbguide.com / [date]" right
- "Print / save as PDF" button in the hero action row (hidden on screen when printing)
- Payment upsell card marked `no-print`
- JS `beforeprint` handler opens all `<details>` elements so the methodology section
  prints in full; also fills in the date in the print header

70/70 tests passing. Analysis logic and LLM calls untouched.
