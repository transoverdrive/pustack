# Buttons

Common buttons prompt actions across the UI; M3 provides five color styles, five size recommendations, round/square shapes, and default or toggle (selection) behavior. [S2]

## Use / avoid
- **Use** for discrete, instantaneous actions; place them in dialogs, forms, cards, toolbars, and button groups. [S2]
- **Use** treated filled buttons for the single most important final action (Save, Join now, Confirm); use them sparingly. [S2]
- **Use** tonal for lower-priority actions needing slightly more emphasis than outline; outlined for medium-emphasis secondary actions; text for low-emphasis actions; elevated only when visual separation from a background is required. [S2]
- **Use** toggle buttons for binary actions such as Save or Favorite; use an outlined icon unselected and a filled icon selected, and keep label length similar between states. [S2]
- **Avoid** overusing buttons on one screen; consider placing low-priority actions in overflow menus, navigation rail, chips, text links, or as icon buttons. [S2]
- **Avoid** wrapping or truncating labels; keep labels to 1–3 words in sentence case. [S2]

## Variants
- **Variant:** default and toggle (toggle available in M3 Expressive; baseline has no toggle per Specs table). [S2]
- **Color styles:** elevated, filled (default), tonal, outlined, text. [S2]
- **Sizes:** extra small, small (default), medium, large, extra large. [S2]
- **Shape:** round (default) and square; shape morphs when pressed and, for toggle, when selected. [S2]
- **Small padding:** 16dp (M3 Expressive recommended) vs 24dp (no longer recommended). [S2]
- **Icons:** optional leading icon; Compose default icon size 20dp for XS/S and 24/32/40 for M/L/XL (see size table). [S64]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Height — XS / S (default) / M / L / XL | 32 / 40 / 56 / 96 / 136 | dp | S64 (Compose default; S2/ S57 confirm 40dp small default) |
| Compose default button min height | 40 (ButtonSmallTokens.ContainerHeight); ButtonDefaults.MinHeight | dp | S64 (Compose default) |
| Compose default button min width | 58 (ButtonDefaults.MinWidth) | dp | S64 (Compose default) |
| Horizontal padding (leading = trailing per size) — XS / S / M / L / XL | 12 / 16 / 24 / 48 / 64 (Space150 / Space200 / Space300 / Space600 / Space800) | dp | S64 (Compose default) |
| Icon size — XS / S / M / L / XL | 20 / 20 / 24 / 32 / 40 | dp | S64 (Compose default) |
| Icon-label gap — XS / S / M / L / XL | 4 / 8 / 8 / 12 / 16 (Space50/100/100/150/200) | dp | S64 (Compose default) |
| Outlined border width — XS / S / M / L / XL | 1 / 1 / 1 / 2 / 3 | dp | S64 (Compose default) |
| Round shape corner | full | — | S2, S64 (CornerFull) |
| Square shape corner radius — XS / S / M / L / XL | 12 / 12 / 16 / 28 / 28 | dp | S2 |
| Pressed shape corner radius — XS / S / M / L / XL | 8 / 8 / 12 / 16 / 16 | dp | S2 |
| Small button padding (Expressive) | 16 (recommended); 24 no longer recommended | dp | S2 |
| Label text style — XS / S / M / L / XL | Label large / Label large / Title medium / Headline small / Headline large | — | S64 (Compose default) |
| Container width | wraps label text dynamically; may stretch responsively | — | S2 |
| Elevated button elevation | level 1 enabled; level 0 disabled (token 1dp / 0dp) | dp | S2, S64 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- States listed for button styles: enabled, disabled, hovered, focused, pressed; toggle adds unselected/selected. [S2]
- Elevated button elevation is 1 enabled and 0 disabled. [S2]
- Outlined and text buttons have invisible containers at rest; their opacity and state layers behave like other styles for disabled/hover/focus/press. There is no toggle text button. [S2]
- Default color mapping per style (M3 text): elevated container surfaceContainerLow with content primary (selected: primary/onPrimary); filled primary/onPrimary; tonal secondaryContainer/onSecondaryContainer; outlined outline variant border with onSurfaceVariant content; text primary. [S2]

## Behavior
- A button initiates an action on tap; toggle buttons maintain a selected state and, by default, change from round to square when selected. [S2]
- Buttons change shape when pressed (round may morph to a more-square radius; both round and square use the same pressed radius). [S2]
- Width adjusts to label; do not fix a width narrower than the label. [S2]
- Icons sit leading before the label in LTR (trailing in RTL); only one icon per button. [S2]

## Platform notes
- **Android/Compose:** default `Button` uses filled style and small (40dp) sizing; expressive overloads take required shapes and use the larger size tokens. [S57] [S64]
- **Labels (all platforms, M3):** button label text uses sentence case. [S2]
- M3 baseline vs Expressive differences: Expressive adds sizes XS/M/L/XL, square shapes, toggle variant, shape morph, and changes small padding recommendation to 16dp. [S2]

## Sources
- [S2] Buttons — https://m3.material.io/components/buttons/overview (checked 2026-12-22; page updated 2026-12-08)
- [S57] Jetpack Compose Buttons guide — https://developer.android.com/develop/ui/compose/components/button (checked 2026-12-22)
- [S64] Compose Material3 Button.kt & Button*Tokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
