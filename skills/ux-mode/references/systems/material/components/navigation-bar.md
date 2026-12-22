# Navigation bar

Navigation bars let people switch between UI views on smaller devices; use them in compact or medium breakpoints with 3–5 destinations of equal importance. M3 Expressive introduces the flexible navigation bar (shorter, supports horizontal items in medium windows); baseline navigation bar is no longer recommended. [S18]

## Use / avoid
- **Use** in compact or medium breakpoints with 3–5 destinations of equal importance; destinations stay consistent across screens. [S18]
- **Use** vertical navigation items in compact windows and horizontal items in medium windows. [S18]
- **Use** the flexible navigation bar in new Expressive designs; baseline nav bar is no longer recommended. [S18]
- **Avoid** more than one active destination/indicator at a time. [S18]
- **Avoid** using a navigation bar together with a toolbar (M3 toolbars: toolbars and navigation bars should not be shown at the same time). [S10] [S18]

## Variants
- **M3 Expressive:** flexible navigation bar; vertical items (default) or horizontal items. [S18]
- **M3 baseline:** navigation bar (not recommended); vertical items. [S18]
- **Anatomy:** container, icon, label text, active indicator, optional small/large badge, large badge label. [S18]
- **Colors:** container surface container; active indicator secondary container; active icon on-secondary container; active label secondary; inactive icon/label on-surface variant. [S18]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Flexible nav bar height (Compose `ShortNavigationBar` default min height) | 64 (NavigationBarTokens.ContainerHeight) | dp | S64 (Compose default) |
| Baseline nav bar height (Compose `NavigationBar` height) | 80 (NavigationBarTokens.TallContainerHeight) | dp | S64 (Compose default) |
| Vertical item active indicator | 56 × 32 | dp | S64 (Compose default) |
| Horizontal item active indicator height | 40 | dp | S64 (Compose default) |
| Horizontal item leading/trailing space | 16 / 16 (Space200) | dp | S64 (Compose default) |
| Icon size | 24 | dp | S64 (Compose default) |
| Indicator-to-label space | 4 | dp | S64 (Compose default) |
| Item label style | Label medium | — | S64 (Compose default) |
| Container width | full window width (100%) | — | S18 |
| Container elevation | level 2 (3dp) | level | S64 (Compose default) |
| Vertical item width | dynamic, equal division of container | — | S18 |
| Horizontal item width | fixed; extra space added to ends | — | S18 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Enabled, hovered (8% state layer), focused (10%), pressed (10%). [S18]
- Active destination: filled icon + active indicator pill; inactive: outlined icon/label on-surface variant. [S18]

## Behavior
- Tapping a destination switches to its top-level screen with a top-level transition; icon fills and active indicator expands from the icon center. [S18]
- Active destination indicator appears only for the current destination. [S18]
- On XR, navigation bar orbiters follow specific padding/overlap rules. [S18]

## Platform notes
- **Android/Compose:** `NavigationBar.kt` (baseline, 80dp default) and `ShortNavigationBar.kt` (flexible/expressive, 64dp min height); `NavigationBarTokens.kt` includes vertical/horizontal item tokens. [S64]
- **Expressive changes:** shorter height, horizontal items for medium windows, active label changed from on-surface-variant to secondary. [S18]

## Sources
- [S18] Navigation bar — https://m3.material.io/components/navigation-bar/overview (checked 2026-12-22; page updated 2026-08-18)
- [S10] Toolbars — https://m3.material.io/components/toolbars/overview
- [S64] Compose NavigationBar.kt / ShortNavigationBar.kt / NavigationBar*Tokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
