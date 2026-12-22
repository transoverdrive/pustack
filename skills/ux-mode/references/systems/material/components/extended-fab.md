# Extended FAB

Extended FABs are wider FABs with a label plus optional icon, used when label text is needed to clarify the most important action on a screen. M3 Expressive provides three sizes: small, medium, large. [S5]

## Use / avoid
- **Use** for the most common or important action, when label text helps understand the action or more emphasis is needed. [S5]
- **Use** for long-scrolling surfaces requiring persistent access to a primary action; one per screen. [S5]
- **Use** 1–2 words for the label; keep the container hugging contents. [S5]
- **Avoid** multiple extended FABs on a screen or using it as one option in a set of actions (use filled buttons). [S5]
- **Avoid** wrapping or truncating text; an extended FAB cannot have an icon without a text label. [S5]
- **Avoid** baseline extended FAB (56dp) and surface extended FAB in Expressive (no longer recommended). [S5]

## Variants
- **Sizes:** small, medium, large (large can suit compact windows with one prominent action; use medium or large in larger breakpoints); baseline extended FAB (not recommended). [S5]
- **Color styles:** primary container (default), secondary container, tertiary container, primary, secondary, tertiary; surface not recommended. [S5]
- **Anatomy:** container, label text, optional icon. [S5]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Height — small / medium / large | 56 / 80 / 96 | dp | S5, S64 |
| Baseline extended FAB height (not recommended) | 56 | dp | S5 |
| Corner radius — small / medium / large | 16 / 20 / 28 (CornerLarge / CornerLargeIncreased / CornerExtraLarge) | dp | S64 (Compose default) |
| Leading/trailing padding — see padding-by-size table below | — | dp | S64 (Compose default) |
| Icon size — small / medium / large | 24 / 28 / 36 | dp | S64 (Compose default) |
| Icon-label gap — small / medium / large | 8 / 12 / 16 (Space100/150/200) | dp | S64 (Compose default) |
| Label text style — small / medium / large | Label large / Title large / Headline small | — | S64 (Compose default) |
| Screen margin | 16 | dp | S5 |
| Resting / hovered elevation | 3 / 4 | level | S5, S64 |
| Baseline container width | dynamic, 80dp min | dp | S5 |
| Baseline padding / corner / icon | 16dp / 16dp / 24dp | dp | S5 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

Padding by size (Compose default; all values dp):

| Size | Leading padding | Trailing padding | Source ID |
|---|---|---|---|
| small | 16 (Space200) | 16 (Space200) | S64 |
| medium | 26 | 26 | S64 |
| large | 28 | 28 | S64 |

## States
- Enabled, hovered (elevation 4), focused, pressed. [S5]
- When using a non-default color mapping, state layer color matches the icon color. [S5]

## Behavior
- Hugs its contents and grows/shrinks with label text; does not wrap or truncate. [S5]
- Persists over long-scrolling content; can transform into a FAB on scroll and back to an extended FAB when scrolling up. [S5]
- Only one extended FAB should be used per screen; use for the single most important action. [S5]

## Platform notes
- **Android/Compose:** extended FAB APIs accept expanded/unexpanded states (`ExtendedFab*Tokens.kt`); expressive sizes use updated type styles. [S64]
- **M3 Expressive changes:** added small/medium/large with larger typography; baseline extended FAB replaced by small; surface extended FAB no longer recommended. [S5]

## Sources
- [S5] Extended FABs — https://m3.material.io/components/extended-fab/overview (checked 2026-12-22; page updated 2026-07-27)
- [S64] Compose FloatingActionButton.kt / ExtendedFab*Tokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
