# FAB menu

FAB menu opens from a FAB to show 2–6 related actions floating on screen, using one menu size for all FAB sizes and three color sets. [S6]

## Use / avoid
- **Use** for 2–6 closely related actions under a single concept (for example Share). [S6]
- **Use** the color set matching the FAB color style (primary set with primary/primary container FAB, etc.). [S6]
- **Avoid** one-item FAB menus and unrelated actions. [S6]
- **Avoid** opening from an extended FAB or any other component; FAB menu always opens from a FAB. [S6]
- **Avoid** pairing with a floating toolbar or navigation rail. [S6]
- **Avoid** removing item icons or labels; keep label text and icons. [S6]

## Variants
- **Variant:** one FAB menu variant (M3 Expressive only). [S6]
- **Color sets:** primary, secondary, tertiary (each with close button and menu item colors). [S6]
- **Anatomy:** close button (former FAB) + list items (icon + label). [S6]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Close button size (width × height) | 56 × 56 | dp | S6, S64 |
| Close button icon size | 20 | dp | S64 (Compose default) |
| Close button elevation | 3 (6dp) | level | S64 (Compose default) |
| Menu item height | 56 | dp | S64 (Compose default) |
| Menu item leading/trailing padding | 24 / 24 (Space300) | dp | S64 (Compose default) |
| Menu item icon size | 24 | dp | S64 (Compose default) |
| Icon-label space | 8 (Space100) | dp | S64 (Compose default) |
| Space between menu items | 4 (Space50) | dp | S64 (Compose default) |
| Gap between FAB and menu (recommended) | 4 | dp | S6 |
| FAB/ menu margin from screen edges | 16; 24 in large and extra-large windows | dp | S6 |
| Item label text | Title medium | — | S64 (Compose default) |
| Menu item elevation | 0 (Level0) | level | S64 (Compose default) |
| Menu item measurements | share medium button specs (height 56dp) | dp | S6 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Close button states: enabled, hovered, focused, pressed. [S6]
- Menu item states: enabled, hovered, focused, pressed. [S6]

## Behavior
- Opens from the FAB; FAB transforms into the close button; items appear with enter/exit transition. [S6]
- Menu animates from the top trailing edge of the FAB and shares the FAB's top trailing corner as anchor. [S6]
- Stays anchored to the same corner/edge across window sizes; aligned to trailing edge of window (left in RTL with mirrored element order). [S6]
- On web, opens from FAB and inherits states/specs from baseline menu. [S6]

## Platform notes
- **Android/Compose:** `FloatingActionButtonMenu.kt` (fab-menu) with `FabMenu*Tokens.kt`. [S64]
- **M3 Expressive:** new component; replaces speed dial and stacked small FABs. [S6]

## Sources
- [S6] FAB menu — https://m3.material.io/components/fab-menu/overview (checked 2026-12-22; page updated 2026-07-17)
- [S64] Compose FloatingActionButtonMenu.kt / FabMenu*Tokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
