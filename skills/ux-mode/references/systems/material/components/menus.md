# Menus

Menus display a temporary set of choices/actions on a surface; they can open from icon buttons, split buttons, text fields, and other elements. M3 Expressive adds vertical menus (recommended) alongside baseline menus. [S17]

## Use / avoid
- **Use** menus for a temporary set of actions; use a toolbar when actions should stay on screen. [S17]
- **Use** vertical menus for new designs (rounded corners, standard/vibrant colors, selection states, submenu motion, optional gaps/dividers). [S17]
- **Use** vibrant color sparingly for higher emphasis; standard is surface-based lower emphasis. [S17]
- **Use** a gap (Android) or divider (web) to group similar actions; keep the same gap size and item padding. [S17]
- **Avoid** adding buttons, switches, or multiple direct actions inside one menu item; one action per nested element. [S17]
- **Avoid** gaps in scrollable menus (unsupported). [S17]
- **Avoid** removing items that are only usable under specific conditions; show them disabled instead. [S17]

## Variants
- **Vertical menus** (M3 Expressive; recommended): standard or vibrant color; standard or grouped layout. [S17]
- **Baseline menu** (M3; still available): 4dp corner radius, standard surface container. [S17]
- **Selection:** single-select or multi-select menus; selected items change shape/color. [S17]
- **Anatomy:** item container, leading/trailing icons, label text, optional badge/text, supporting text, leading/trailing icon, gap/divider. [S17]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Baseline menu container width | 112 min, 280 max | dp | S17 |
| Baseline menu corner radius | 4 (CornerExtraSmall) | dp | S17, S64 |
| Menu container color / elevation | surface container / level 2 (3dp) | — | S64 (Compose default) |
| Baseline list item height | 48 | dp | S17, S64 |
| Baseline left/right padding (with or without icon) | 12 | dp | S17, S64 |
| Padding between elements within a list item | 12 | dp | S17 |
| Leading/trailing icon size | 24 | dp | S17 |
| Baseline divider height | 1 | dp | S17 |
| Divider top/bottom padding | 8 | dp | S17 |
| Compose menu vertical margin | 48 | dp | S64 (Compose default) |
| Compose menu horizontal margin | 8 | dp | S64 (Compose default) |
| Compose dropdown item min/max width | 112 / 280 | dp | S64 (Compose default) |
| Compose dropdown item horizontal padding | 12 | dp | S64 (Compose default) |
| Compose menu vertical padding (top/bottom container) | 8 | dp | S64 (Compose default) |
| Compose group vertical padding | 2 | dp | S64 (Compose default) |
| Compose icon-text spacing | 8 (12 with precision pointer) | dp | S64 (Compose default) |
| Vertical menu measurements | [unverified] shown only as measurement image on page; use component tokens in platform if exact values needed | — | S17 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Menu item states: enabled, disabled, hovered, focused, pressed. [S17]
- Vertical menus add active state (main menu reveals submenu); shape morph highlights active/focused submenu. [S17]
- Selected items: change shape and color when selected; default contrast 3:1 between selected and unselected items; add another visual cue such as a checkmark. [S17]

## Behavior
- **Open:** menu expands from its trigger; trigger shows pressed state; motion is enter/exit transition; on desktop can open instantly. [S17]
- **Focus:** initial focus on first menu item. [S17]
- **Keyboard:** Tab selects a menu item; Space or Enter opens/selects; select an option, press Escape or tap outside, or use system back to exit. [S17]
- **Selection:** single-select replaces previous selection; multi-select stays open until dismissed. [S17]
- **Submenus:** open next to parent item without overlapping; focus follows hovered/focused submenu. [S17]
- **Scrolling:** menu scrolls with persistent scrollbar when items don't fit. [S17]
- **Submenu placement:** submenus should open next to the parent menu item without overlapping it. [S17]

## Platform notes
- **Android/Compose:** `Menu.kt` / `MenuDefaults.kt` / `ExposedDropdownMenu.kt`; vertical/vibrant menu token sets include `StandardMenuTokens` and `VibrantMenuTokens`. [S64]
- **Web:** use a divider instead of a gap to separate menu items; density levels control spacing between elements. [S17]
- **M3 Expressive:** baseline menu still available but vertical menu recommended; adds vibrant, gaps, selection states, refined submenu motion. [S17]

## Sources
- [S17] Menus — https://m3.material.io/components/menus/overview (checked 2026-12-22; page updated 2026-11-23)
- [S64] Compose Menu.kt / MenuDefaults.kt / MenuTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
