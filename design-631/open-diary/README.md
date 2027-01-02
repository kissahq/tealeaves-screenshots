# Open diary: a design study for kissahq/tealeaves#631

Everything in it is invented. It is a proposal, not an approved direction and not app code.

- Open `index.html` from the unpacked `prototype.zip`. No server or build. The bar at the bottom right switches between a usual, a quiet and a busy day, and the theme.
- `check.py` (Playwright) takes the pictures and checks every screen in light and dark at 1440, 390 and 320 px: nothing scrolls sideways, text has at least 4.5:1, and no script errors. It also runs Keep, Undo, the menu by keyboard, and Overview, review, source message, back, Done.
- Not drawn: groups, several pages of messages, messages without text, the folded sections of a person's page, and every page not named here.

Fonts: Newsreader and Figtree, SIL Open Font License (in `fonts/`). The leaf and menu icons follow Lucide (ISC). Code: AGPL-3.0.
