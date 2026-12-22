# Navigation drawer

Navigation drawers let people switch between UI views on larger devices; M3 has standard and modal variants. **M3 Expressive note: navigation drawer is no longer recommended — use the expanded navigation rail instead.** [S19]

## Use / avoid
- **Use** standard drawers in expanded/large/extra-large breakpoints; modal drawers in compact/medium breakpoints. [S19]
- **Use** for apps with 5 or more top-level destinations or 2 or more levels of navigation hierarchy. [S19]
- **Use** one navigation component per screen; do not combine with navigation bar. [S19]
- **Avoid** in new Expressive designs — use expanded navigation rail. [S19]
- **Avoid** wrapping label text; truncate if needed; do not shrink text size to fit. [S19]
- **Avoid** applying icons to only some destinations; use icons for all or none. [S19]

## Variants
- **Standard drawer** (can be permanently visible or opened and closed by a menu icon) and **modal drawer** (dismissed by selecting a drawer item, tapping the scrim, or swiping toward the anchoring edge). [S19]
- **Anatomy:** container (side sheet), optional headline/section labels, active indicator, icon, label, badge, dividers, scrim (modal). [S19]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Container width | 360 | dp | S19, S64 |
| Standard container shape | 0, 16, 16, 0 corner radii | dp | S19 |
| Container height | 100 | % | S19 |
| Icon size | 24 | dp | S19, S64 |
| Active indicator height | 56 | dp | S19, S64 |
| Active indicator shape | 28 | dp | S19 |
| Active indicator width | 336 | dp | S19, S64 |
| Horizontal label alignment | start-aligned | — | S19 |
| Left / right padding | 28 / 28 | dp | S19 |
| Active indicator padding | 12 | dp | S19 |
| Padding between elements | 0 | dp | S19 |
| Standard / modal elevation | level 0 / level 1 (1dp) | level | S47, S64 |
| Container color | surface container low | — | S19, S64 |
| Compose maximum drawer width | 360 (NavigationDrawerTokens.ContainerWidth) | dp | S64 (Compose default) |
| Compose item horizontal padding | 12 | dp | S64 (Compose default) |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Enabled, hovered, focused, pressed. [S19]
- Active destination indicated by active indicator background shape + color. [S19]

## Behavior
- One destination is always active; item selection switches destination. [S19]
- **Modal drawer** can be dismissed by selecting a drawer item, tapping the scrim, or swiping toward the drawer's anchoring edge (e.g., right-to-left for a left drawer). [S19]
- Drawers open from the start edge (left in LTR, right in RTL). [S19]
- **Predictive back** (Android) supported by Compose `ModalDrawerSheet` (Kotlin doc note for Android 14+); standard drawer can be permanently visible or opened/closed by a menu icon. [S19] [S64]

## Platform notes
- **Android/Compose:** `NavigationDrawer.kt` with `ModalNavigationDrawer` / `PermanentNavigationDrawer` and drawer sheet tokens. [S64]
- **M3 Expressive:** navigation drawer no longer recommended; expanded navigation rail has mostly the same functionality and adapts better across breakpoints. [S19]

## Sources
- [S19] Navigation drawer — https://m3.material.io/components/navigation-drawer/overview (checked 2026-12-22; page updated 2026-07-30)
- [S47] Elevation — https://m3.material.io/styles/elevation/overview
- [S64] Compose NavigationDrawer.kt / NavigationDrawerTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
