# Icon buttons

Icon buttons help people take actions with a single tap; they can be default or toggle, in four color styles, five sizes, three widths, and round/square shapes. [S7]

## Use / avoid
- **Use.** Use default icon buttons for common actions such as opening a menu or search; toggle icon buttons can represent binary actions that can be toggled on and off, such as favorite or bookmark. [S7]
- **Use** filled for the highest emphasis/key actions, tonal for secondary emphasis, outlined for medium emphasis, and standard for low-emphasis actions or on colorful surfaces. [S7]
- **Use** a clear system icon; on web show a tooltip describing the action on hover. [S7]
- **Use** the outlined icon unselected and filled icon selected for toggle buttons. [S7]
- **Avoid** overusing filled icon buttons; reserve them for key actions. [S7]

## Variants
- **Variant:** default and toggle (selection). [S7]
- **Color styles:** filled (default), tonal, outlined, standard. [S7]
- **Sizes:** extra small, small (default), medium, large, extra large. [S7]
- **Shapes:** round (default) and square; shape morphs when pressed and when selected (toggle). [S7]
- **Widths:** narrow, default, wide. [S7]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Container size / height — XS / S (default) / M / L / XL | 32 / 40 / 56 / 96 / 136 | dp | S7, S64 |
| Icon size — XS / S / M / L / XL | 20 / 24 / 24 / 32 / 40 | dp | S64 (Compose default) |
| Default width padding (leading = trailing per size) — XS / S / M / L / XL | 6 / 8 / 16 / 32 / 48 (Space75/100/200/400/600) | dp | S64 (Compose default) |
| Narrow width padding — XS / S / M / L / XL | 4 / 4 / 12 / 16 / 32 (Space50/50/150/200/400) | dp | S64 (Compose default) |
| Wide width padding — XS / S / M / L / XL | 10 / 14 / 24 / 48 / 72 (Space125/175/300/600/900) | dp | S64 (Compose default) |
| Square corner radius — XS / S / M / L / XL | 12 / 12 / 16 / 28 / 28 | dp | S7 |
| Pressed corner radius — XS / S / M / L / XL | 8 / 8 / 12 / 16 / 16 | dp | S7 |
| Round shape | full | — | S7, S64 |
| Outlined border width — XS / S / M / L / XL | 1 / 1 / 1 / 2 / 3 | dp | S64 (Compose default) |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- States: enabled, disabled, hovered (8% state layer), focused (10%), pressed (10%); disabled state layer 10%. [S7]
- Standard icon button has an invisible container at rest; its container becomes visible when the state layer applies. [S7]
- Toggle buttons: unselected/selected states; resting shape changes round ↔ square on selection. [S7]

## Behavior
- Tap triggers the action; toggle buttons flip selected state. [S7]
- Shape morphs when pressed and selected; round and square buttons share the same pressed radius. [S7]
- Multiple icon buttons can be placed in a standard button group to add interaction and motion; adjacent icon buttons respond to one another when pressed (shape changes when selected). [S7]
- On web, show a tooltip on hover for icon-only actions. [S7]

## Platform notes
- **Android/Compose:** token sets include size, width, shape, and color tokens (`IconButton*Tokens.kt`); baseline filled/tonal/outlined icon button token sets are deprecated in favor of the new sets. [S64]
- Icon buttons can be used inside button groups, app bars, cards, and toolbars. [S7]

## Sources
- [S7] Icon buttons — https://m3.material.io/components/icon-buttons/overview (checked 2026-12-22; page updated 2026-07-17)
- [S64] Compose IconButton.kt / IconButton*Tokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
