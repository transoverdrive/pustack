# Scroll fields

Scroll fields are an M3 Expressive component for selecting values from a scrolling list, best used for numbers (distance, weight, temperature) in scroll or text-input modes. [S24]

## Use / avoid
- **Use** for choosing from a list of numbers/options; pair with other controls or use inline for measurement settings; supports small (1–2 digits), medium (3 digits), large (4 digits). [S24]
- **Use** inline when possible; when space is limited, scroll fields can be placed in a popup container like a non-modal dialog; modal dialogs should be used rarely, when the UI is too cluttered for a non-modal dialog. [S24]
- **Use** paired with a text-input toggle for keyboard users (built into scroll time pickers). [S24]
- **Avoid** very long lists such as consecutive values with 5+ digits; add intervals or use a text field for precise entry. [S24]
- **Avoid** using scroll fields to choose time; use a time picker instead. [S24]

## Variants
- **Modes:** scroll and input (text input). [S24]
- **Sizes:** small (1–2 digits), medium (3 digits), large (4 digits). [S24]
- **List behavior:** finite or infinitely looping. [S24]
- **Modes:** inline, non-modal dialog, modal dialog. [S24]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Minimum width — small (1–2 digits) | 100 | dp | S24 |
| Minimum width — medium (3 digits) | 144 | dp | S24 |
| Minimum width — large (4 digits) | 186 | dp | S24 |
| Minimum corner radius (customization) | 16 | dp | S24 |
| Recommended max digits | 4 | digits | S24 |
| Compose default height | 120 (ScrollFieldDefaults.ScrollFieldHeight) | dp | S64 (Compose default) |
| Compose item slot height | 52 (ItemHeight; centers 52dp apart, 16dp visual gap between default items) | dp | S64 (Compose default) |
| Compose default shape | ShapeDefaults.Large (16dp corner) | dp | S64 (Compose default) |
| Colors (Compose default) | surface container lowest container; outline inactive value; on-surface active value | — | S64 (Compose default) |
| Active / inactive value typography (Compose) | display large emphasized / display medium | — | S64 (Compose default) |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Enabled (inactive), hovered (inactive), focused (inactive), disabled (inactive); enabled (active), hovered (active), focused (active), disabled (active). [S24]
- High contrast mode supported. [S24]

## Behavior
- **Scrolling:** swipe the field or tap the inactive value above/below to move; items snap vertically centered; active value darker and larger. [S24]
- **Input mode:** switch to text input; numeric or standard keyboard selects values; strings auto-complete from initial character; errors appear below highlighting incorrect value. [S24]
- **Keyboard:** Tab focuses scroll field; Space or Enter activates; Up/Down selects option above/below. [S24]
- **Placement/adaptation:** fields can expand to fill larger containers or fixed size; visually crop inactive values to indicate that more values are available by scrolling; corner radius ≥16dp. [S24]

## Platform notes
- **Android/Compose:** `ScrollField.kt` (`ScrollFieldDefaults.ScrollFieldHeight = 120.dp`, `ItemHeight = 52.dp`, `shape = ShapeDefaults.Large`). [S64]
- **M3 Expressive:** introduced in expressive update; scroll time picker uses scroll fields with built-in input toggle. [S24] [S37]

## Sources
- [S24] Scroll fields — https://m3.material.io/components/scroll-fields/overview (checked 2026-12-22; page updated 2026-11-17)
- [S37] Time pickers — https://m3.material.io/components/time-pickers/overview
- [S64] Compose ScrollField.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
