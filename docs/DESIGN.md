# Design principles

Read this before you change how the site looks, moves or reads on a screen. The
site runs the Aurora theme (`kk-aurora`). This page says where the real values
live and what they are for.

## Where the real things live

| Thing | Source |
|---|---|
| Colour, type sizes, spacing and layout widths | [`theme/kk-aurora/theme.json`](../theme/kk-aurora/theme.json). This is the one place values are set |
| Names for those values in CSS | [`theme/kk-aurora/assets/css/02-tokens.css`](../theme/kk-aurora/assets/css/02-tokens.css). It points at `theme.json` and holds no values of its own |
| A readable summary of the palette and type | [Brand reference](../content/source-packs/content-architecture-2026/press-kit/brand-reference.md). It is generated, so change the theme and export again |
| How to prove a visual change | [Visual baseline runbook](current-state/AURORA-VISUAL-BASELINE-RUNBOOK.md) |

Older plans in `docs/` describe a neon, gradient-heavy look. That is history. The
live theme is warm paper, dark ink and burnt orange.

## Principles

1. **This is Kris's own identity.** Do not bring in BC + AI's navy and lime or
   Futureproof's festival art.
2. **Real photography leads.** Kris is a photographer. His pictures come before
   illustration and long before stock.
3. **Say what is generated.** A real photo and a generated image should never be
   confused. The [AI policy](../content/source-packs/ai-policy-2026/policy.md)
   covers disclosure.
4. **Reading comes first.** Type, line length and contrast serve the words.
5. **Change a token, not a page.** If a value is wrong, fix it in `theme.json`. Do
   not patch one template with a literal.
6. **The CSS does not grow for free.** New rules count against the budget that
   `make css-inventory-check` enforces. Remove something if you can.
7. **Look before you merge.** Theme changes go through the pixel gate when the
   runbook asks for it, and Kris says yes before they merge.

## Accessibility

- The target is WCAG 2.1 AA ([CONTRIBUTING.md](../CONTRIBUTING.md)). Do not claim
  the site fully meets it. The site's own accessibility statement says what is
  true today.
- Headings go in order, and images that carry meaning have alt text.
- Everything works from a keyboard. Focus is instant and easy to see.
- Motion respects the reader's reduced-motion setting. Nothing important waits
  for an animation.
