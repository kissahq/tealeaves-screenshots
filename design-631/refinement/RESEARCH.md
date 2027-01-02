# Titles and alignment — proposed revision

## Research

- [W3C: Headings and Labels](https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels.html): headings should describe the topic or purpose and help readers predict their contents, including out of context in a heading list.
- [Microsoft: Style and voice](https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice): use familiar conversational language, put useful keywords early and provide only enough wording for a confident decision.
- [GOV.UK: Headings](https://design-system.service.gov.uk/styles/headings/): consistent hierarchy and sentence case.
- [GOV.UK: Spacing](https://design-system.service.gov.uk/styles/spacing/): use a shared spacing scale with responsive adjustments.

These are writing and layout principles, not evidence that one exact Tealeaves label has been validated with users.

## Proposed wording

| Previous | Proposed | Reason |
|---|---|---|
| Kept by you | Saved follow-ups | Names the objects and their state; covers manually created and retained follow-ups |
| Spotted in your chats | Suggested follow-ups | Names what is offered without making it sound confirmed |
| A useful visit, with a clear way back | Reviewing a follow-up | States the diagram's purpose |
| The conversation (above the transcript) | Messages | Distinguishes source messages from the summary |

Alternative: Your follow-ups / Suggestions, if the repeated noun feels heavy. Prefer the explicit pair initially. Avoid Promises, Commitments or To do: a follow-up can be a possible plan, an unanswered question or something awaited from another person.

If Saved follow-ups is selected, review the action vocabulary consistently: Keep -> Save, Keep again -> Save again, Kept -> Saved. This is a proposed terminology change only; existing stored states and behaviour stay. The prototype retains existing action verbs until the wording direction is chosen. Model and uncertainty labels remain explicit. The diary tone can come from typography, day headings and actual excerpts without making functional headings poetic.

Suggested check: show headings without card contents and ask where a model suggestion belongs, where a manually saved follow-up belongs, and where a snoozed item returns. Confirm users understand that saving does not complete a task or verify a model claim.

## Comparison scope

comparison-original.png places the exact supplied reference screenshot beside the previous prototype; content and framing differ. comparison-bubbles.png uses the same invented three-message exchange in the previous and reference-inspired layouts. B is an interpretation, not an exact reproduction. Both preserve sender names and a visible source marker. No read receipts or live messaging capability are added.

Person-page cards now have equal columns, shared padding and matching top/bottom boundaries. Browser measurements: both 450 px wide and 249.30 px high at 1440 px viewport. On mobile they stack without a forced shared height. Bubble widths follow their content, with a capped reading width; metadata sits below each bubble. Summary and transcript share the same outer alignment.

Checks: four prototype routes have no horizontal document overflow at 320 CSS px; source -> return -> Done/Undo passes with no JavaScript errors. These are limited prototype checks, not a usability study or a full accessibility audit.
