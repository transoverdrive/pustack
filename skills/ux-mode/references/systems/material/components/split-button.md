# Split button

Split buttons pair a main action button with a trailing menu button that opens related actions; same five sizes as buttons and icon buttons, four color configurations. [S9]

## Use / avoid
- **Use** to add a menu of related actions alongside a primary action, reducing visual complexity. [S9]
- **Use** sizes matching buttons and icon buttons (XS–XL); scale up in large breakpoints for emphasis. [S9]
- **Use** the trailing button always with the expand/collapse menu icon (it rotates when opened). [S9]
- **Avoid** long labels or changing the trailing icon. [S9]
- **Avoid** unusual menu modifications; align the menu consistently with the button. [S9]

## Variants
- **Variant:** split button (M3 Expressive; not in baseline). [S9]
- **Sizes:** extra small, small (default), medium, large, extra large. [S9]
- **Color styles:** elevated, filled, tonal, outlined (same color schemes as standard buttons; no color change on selection, state layer only). [S9]
- **Anatomy:** leading button (icon, label, or both) + trailing menu icon button. [S9]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Height — XS / S / M / L / XL | 32 / 40 / 56 / 96 / 136 | dp | S64 (Compose default) |
| Between leading and trailing button | 2 (Space25) | dp | S9, S64 |
| Inner corner radius — XS / S / M / L / XL | 4 / 4 / 4 / 8 / 12 | dp | S9 |
| Menu icon offset from center when unselected — XS / S / M / L / XL | -1 / -1 / -2 / -3 / -6 | dp | S9 |
| Trailing icon size — XS / S / M / L / XL | 22 / 22 / 26 / 38 / 50 | dp | S64 (Compose default) |
| Menu gap from split button | 4 | dp | S9 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

Button padding by size (Compose default; all values dp):

| Size | Leading button leading padding | Leading button trailing padding | Trailing button leading padding | Trailing button trailing padding | Source ID |
|---|---|---|---|---|---|
| XS | 12 (Space150) | 10 (Space125) | 13 | 13 | S64 |
| S | 16 (Space200) | 12 (Space150) | 13 | 13 | S64 |
| M | 24 (Space300) | 24 (Space300) | 15 | 15 | S64 |
| L | 48 (Space600) | 48 (Space600) | 29 | 29 | S64 |
| XL | 64 (Space800) | 64 (Space800) | 43 | 43 | S64 |

## States
- Leading button and trailing button: enabled, disabled, hovered, focused, pressed (and pressed with focus). [S9]
- Trailing button also: selected (menu open), selected with focus; icon becomes centered when selected. [S9]
- Inner corners change shape on hover, focus, and press. [S9]

## Behavior
- Split button is a common button (leading action) plus a trailing menu icon button; the split button typically opens a menu. [S9]
- Trailing icon rotates inwards 180° when opened/closed using the standard motion scheme with shape morph. [S9]
- Menu placement: align with the trailing button when possible, otherwise align to a button edge; keep the menu 4dp from the split button. [S9]
- **Keyboard:** Tab navigates between the two buttons; Space or Enter activates the focused button. [S9]
- **Focus:** initial focus lands on the leading button then moves to the trailing button (may depend on OS settings); RTL mirrors layout. [S9]

## Platform notes
- **Android/Compose:** `SplitButton.kt` with size token sets (`SplitButtonSmallTokens` … `SplitButtonXLargeTokens`). [S64]
- **M3 Expressive:** new component; not present in M3 baseline. [S9]

## Sources
- [S9] Split buttons — https://m3.material.io/components/split-button/overview (checked 2026-12-22; page updated 2026-09-08)
- [S64] Compose SplitButton.kt / SplitButton*Tokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
