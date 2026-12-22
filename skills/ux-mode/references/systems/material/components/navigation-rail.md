# Navigation rail

Navigation rails let people switch between UI views on mid-sized devices; use in medium, expanded, large, or extra-large windows, with 3–7 destinations plus an optional FAB. M3 Expressive has collapsed (replaces baseline rail) and expanded (replaces navigation drawer) variants. [S20]

## Use / avoid
- **Use** in medium/expanded/large/extra-large window sizes; keep the rail in the same place across screens. [S20]
- **Use** 3–7 destinations plus optional FAB/menu; collapsed rail replaces baseline nav rail and expanded rail replaces navigation drawer. [S20]
- **Use** expanded rail with standard (non-modal) or modal layout; expanded can transition to collapsed or hide when collapsed. [S20]
- **Avoid** using the baseline navigation rail in new designs: it is no longer recommended; use the collapsed navigation rail. [S20]
- **Avoid** showing the indicator for more than one item at a time. [S20]

## Variants
- **Collapsed navigation rail**, **expanded navigation rail** (standard non-modal, or modal; hide when collapsed option). [S20]
- **Baseline navigation rail** (not recommended). [S20]
- **Items:** vertical (icon above label) or horizontal in expanded rail; active indicator pill; optional badges; optional FAB/extended FAB/menu. [S20]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Collapsed rail width | 96 (narrow minimum 80) | dp | S64 (Compose default) |
| Expanded rail width | min 220; max 360 | dp | S64 (Compose default) |
| Expanded modal rail corner radius | 16 (CornerLarge) | dp | S64 (Compose default) |
| Expanded modal elevation | level 2 (3dp); standard rail level 0 | level | S64 (Compose default) |
| Rail top space | 44 | dp | S64 (Compose default) |
| Item vertical space | 4 (Space50) | dp | S64 (Compose default) |
| Vertical item active indicator | 56 × 32 | dp | S64 (Compose default) |
| Vertical item label style | Label medium | — | S64 (Compose default) |
| Vertical item leading/trailing space | 16 / 16 (Space200) | dp | S64 (Compose default) |
| Horizontal item active indicator height | 56 | dp | S64 (Compose default) |
| Horizontal item label style | Label large | — | S64 (Compose default) |
| Horizontal icon-label space | 8 (Space100) | dp | S64 (Compose default) |
| Baseline item height | 64 (short 56) | dp | S64 (Compose default) |
| Baseline icon size | 24 | dp | S64 (Compose default) |
| Baseline item vertical space | 6 (Space75) | dp | S64 (Compose default) |
| Color roles | surface container, secondary container, secondary, on-surface variant, error/on-error for badges | — | S20 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Enabled, hovered, focused, pressed. [S20]
- Selected destination: active indicator behind icon, filled icon, stronger color. [S20]

## Behavior
- Tapping a destination opens its screen with top-level transition; indicator expands from icon center. [S20]
- Target area of navigation item spans full rail width even if the item container hugs content. [S20]
- Collapsed/expanded can transition on any device. [S20] Expanded modal uses a scrim and blocks content `[unverified]`; expanded non-modal can push/reflow content `[unverified]`.
- Badges: compact rail places badge upper-right of icon; expanded rail places badge next to label. [S20]
- Predictive back supported (Android). [S20]

## Platform notes
- **Android/Compose:** `NavigationRail.kt`, `WideNavigationRail.kt`, `NavigationRail*Tokens.kt`; `WideNavigationRailState` supports expanded/collapsed states. [S64]
- **M3 Expressive:** collapsed/expanded rails replace baseline rail; expanded rail replaces navigation drawer. [S20]

## Sources
- [S20] Navigation rail — https://m3.material.io/components/navigation-rail/overview (checked 2026-12-22; page updated 2026-07-24)
- [S64] Compose NavigationRail.kt / WideNavigationRail.kt / NavigationRail*Tokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
