# Radio button

Radio buttons let people select one option from a set; use them (not switches) when only one item can be selected from a list. [S23]

## Use / avoid
- **Use** for a single selection from a list of options, exposing all options; use when there are five or fewer options. [S23]
- **Use** vertically stacked options with clear inline labels; one option should always be pre-selected. [S23]
- **Use** checkboxes for multi-select, switches for standalone settings, or a dropdown menu when space is constrained. [S23]
- **Avoid** nesting radio buttons, horizontal lists, or selecting multiple options. [S23]
- **Avoid** applying density by default; see a11y.md. [S23]

## Variants
- **State:** selected / unselected icon; radio group. [S23]
- **Layout:** stacked vertically with adjacent label text. [S23]
- **Color:** selected primary; unselected on-surface-variant; label on-surface. [S23]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Icon size | 20 | dp | S23, S64 |
| State layer size | 40 | dp | S23, S64 |
| Adjacent label text color | on-surface | — | S23 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- States: enabled, hover, focus, pressed, disabled. [S23]
- Selected icon uses primary; unselected uses on-surface-variant; focus indicator secondary. [S23, S64]

## Behavior
- Selecting one radio deselects others; a group can start with one selected or none selected. [S23]
- Once selected, group cannot be deselected unless a "Not applicable"/"No" option or separate clear action is provided. [S23]
- Selecting either the radio icon or the adjacent label selects the option; takes effect immediately (unless in a dialog/page requiring save). [S23]
- **Keyboard (M3 table):** Tab moves focus into the group to the selected radio (or first if none); Shift+Tab focuses selected or last if none; arrow keys move focus and select previous/next, wrapping between first/last; Space selects a focused radio (does nothing if already selected). [S23]
- Accessibility role: radio group; group label matches group title; the accessibility label for an individual radio button is typically the same as its adjacent text label. [S23]

## Platform notes
- **Android/Compose:** `RadioButton.kt` / `RadioButtonTokens.kt`; KDoc says combine radio buttons with Text in `Row`/`Column`; Compose guide wraps them in `Modifier.selectableGroup()` for radio-group accessibility semantics. [S64] [S57]
- **M3:** new color mappings compatible with dynamic color. [S23]

## Sources
- [S23] Radio button — https://m3.material.io/components/radio-button/overview (checked 2026-12-22; page updated 2026-08-04)
- [S64] Compose RadioButton.kt / RadioButtonTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
