# Button groups

Button groups are invisible containers that organize related buttons and add interactions between them; two variants: standard (buttons respond to each other when pressed/selected) and connected (buttons act as a single-select/multi-select set and replace segmented buttons). [S3]

## Use / avoid
- **Use** standard button groups to group related actions with expressive interaction; by default keep the same size and shape for all buttons. [S3]
- **Use** connected button groups for single-select, multi-select, or selection-required patterns using toggle buttons; connected groups should replace baseline segmented buttons. [S3]
- **Use** the same color style inside a connected group; mixing color styles makes selection unclear. [S3]
- **Avoid** wrapping a group to a second line; button groups move through layouts in a single line. [S3]
- **Avoid** using a connected group when none of the buttons can be toggled. [S3]
- **Avoid** mixing sizes frequently; reserve different sizes/shapes for emphasis or hero moments. [S3]

## Variants
- **Variant:** standard button group and connected button group. [S3]
- **Sizes:** XS, S, M, L, XL. [S3]
- **Selection:** single-select, multi-select, selection-required (connected group). [S3]
- **Shape:** round or square default shape applied to the group. [S3]
- **Color:** no color properties of its own; uses the button/toggle color styles (filled, tonal, outlined, elevated); avoid standard icon buttons and text buttons. [S3]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Standard group inner padding between buttons — XS / S / M / L / XL | 18 / 12 / 8 / 8 / 8 | dp | S3 |
| Connected group inner padding (all sizes) | 2 | dp | S3 |
| Round connected group inner corner radius — XS / S / M / L / XL | 4 / 8 / 8 / 16 / 20 | dp | S3 |
| Connected group minimum width — XS / S | 48 | dp | S3 |
| Standard button group small height (token) | 40 (StandardButtonGroupSmallTokens.ContainerHeight) | dp | S64 (Compose default) |
| Standard button group small between-space (token) | 12 (Space150); S3 spec 12 | dp | S3, S64 |
| Connected button group small height (token) | 40 (ConnectedButtonGroupSmallTokens.ContainerHeight) | dp | S64 (Compose default) |
| Connected button group small between-space (token) | 2 (Space25) | dp | S64 (Compose default) |
| Container width | standard hugs button widths; connected spans container/page width | — | S3 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Standard group: pressing changes the button's width and shape and temporarily changes adjacent buttons' width; a selected toggle changes shape and color. [S3]
- Connected group: pressed/selected changes only the pressed/selected button's shape, not adjacent buttons. [S3]
- Each button keeps its own button states (enabled, disabled, hovered, focused, pressed); selected buttons change shape (round ↔ square). [S3]

## Behavior
- Standard: when a button is pressed, its width and shape change and adjacent buttons move/temporarily change width. [S3]
- Connected: only the pressed button changes shape; selection does not affect neighbors. [S3]
- Selected button changes shape from round to square, or square to round. [S3]
- **Keyboard:** Tab moves to the group, arrow keys move between items, Space/Enter select; the group container is not focusable and initial focus lands on the first button. [S3]
- Connected groups span the container width, increasing button widths; consider a maximum width in larger windows; flexible buttons or groups adjust width automatically; button groups should not wrap to a second line. [S3]

## Platform notes
- **Android/Compose:** `ButtonGroup.kt` supports standard and connected button groups; expressive sizing and shape tokens apply. [S64]
- Connected groups are the M3 Expressive replacement for segmented buttons; baseline segmented button is still available but no longer recommended. [S3] [S8]
- In compact windows consider smaller/narrower buttons so the group fits; in large/extra-large consider larger/wider buttons. [S3]

## Sources
- [S3] Button groups — https://m3.material.io/components/button-groups/overview (checked 2026-12-22; page updated 2026-09-16)
- [S8] Segmented buttons — https://m3.material.io/components/segmented-buttons/overview (checked 2026-12-22)
- [S64] Compose ButtonGroup.kt / StandardButtonGroupSmallTokens.kt / ConnectedButtonGroupSmallTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
