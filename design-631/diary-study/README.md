# Tealeaves — conversation diary design study

A revised visual proposal for [issue #631](https://github.com/kissahq/tealeaves/issues/631), following [the newer diary references](https://github.com/kissahq/tealeaves/issues/631#issuecomment-8287516124) and the owner's preference for their cleaner composition.

## Try it

Download and extract `prototype.zip`, then open `index.html` in a browser. No server, install, build or external requests are required. Fonts and the existing Tealeaves logo assets are bundled. `flow.html` explains the intended journey.

Try: Overview → Start review → Read the conversation → Return to follow-ups → Done → Undo. Try Snooze in the focused view, More, the person page, mobile navigation and the theme switch.

## What this direction changes

- Compact saved-item rows replace large repetitive cards.
- Suggestions resemble diary entries, with explicit speakers and short source excerpts.
- A quiet review strip leads to the existing focused follow-up view.
- Consistent SVG navigation icons represent home, people, follow-ups, Ask, life events and system pages; the existing brand logo stays separate.
- Muted warm paper, sage and forest green retain the reference's identity. Dark mode uses the warmer olive palette discussed in the issue.
- The person page leads with the latest exchange and next step. The transcript separates original messages from model-written summaries.

The day heading and count line are proposed copy, not an approved replacement for #629. A kept item is not described as a completed promise. Quotes must be verbatim excerpts from linked source messages, never generated quotations. If a source excerpt isn't available, keep the normal source link instead. The heading and counts are static demo values here.

## Prototype limits

All names, messages, figures and dates are invented. This is one proposed direction, not an owner-approved final design, complete feature specification or production app change.

Only selected routes are implemented. Non-demo sidebar destinations show a notice. One scripted conversation demonstrates source navigation: search and source links are not backed by real search or per-item lookup. Actions affect only the current rendered screen and reset on navigation/reload; no data is stored. Undo demonstrates immediate reversal. The conversation is an excerpt, not pagination. Secondary person-page detail is marked as a placeholder: preserve existing monthly reply-time history, charts and source-run links in the implementation. All existing action states, unavailable-source states, setup and processing notices must still be carried over.

The suggested overview menu placement is illustrative; prototype Snooze remains in the focused view. Final placement must preserve every existing action on the relevant screens. No relationship strength, leaf scores, decorative status stamps or unverified sync claims are introduced.

## Checked

Browser screenshots at desktop 1440 px and phone 390 px, including light and dark. No horizontal document overflow on the four routes at 320 CSS px. Scripted checks cover Overview → focus → source → return → Done/Undo and Snooze/Undo, with no JavaScript errors. Screenshots were visually inspected.

These are prototype checks, not an accessibility audit or measured usability improvement. Compare the direction with the supplied reference images and test representative tasks before implementation.

Fonts are copied from Tealeaves; their SIL Open Font License notices are in `fonts/`. Existing logo assets are copied from the Tealeaves repository. The study HTML is available under AGPL-3.0, matching the project; see `LICENSE`.
