# FAB (Floating action button)

FABs help people take a primary action on a screen; they persist while content scrolls and appear in front of other content. M3 Expressive has three recommended sizes (FAB/medium/large) and container color styles. [S4]

## Use / avoid
- **Use** a FAB for the most important or common action on a screen; one FAB per screen. [S4]
- **Use** a medium FAB in most situations (compact/medium windows); large FAB for prominent actions on expanded/larger breakpoints; the regular FAB (56dp, not the baseline small FAB) in compact windows with other actions. [S4]
- **Use** clear, understandable icons (filled icon preferred). [S4]
- **Avoid** FABs for minor, overflow, unclear, or destructive actions (archive/trash, alerts/errors). [S4]
- **Avoid** multiple FABs on a screen or a FAB inside a card; don't cover the FAB container with badges or other elements. [S4]
- **Avoid** surface color styles (no longer recommended). [S4]

## Variants
- **Size variants:** FAB, medium FAB, large FAB (small FAB is baseline and no longer recommended). [S4]
- **Color styles:** primary container (default), secondary container, tertiary container, primary, secondary, tertiary; surface not recommended. [S4]
- **Elevation/states:** enabled, hovered (8% state layer, elevation 4), focused (10%), pressed (10%). [S4]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Container size — FAB / medium / large | 56 / 80 / 96 | dp | S64 (Compose default) |
| Small FAB baseline size (not recommended) | 40 | dp | S64 (Compose default) |
| Icon size — FAB / medium / large | 24 / 28 / 36 | dp | S64 (Compose default) |
| Corner shape — FAB / medium / large | 16 / 20 / 28 (CornerLarge / CornerLargeIncreased / CornerExtraLarge) | dp | S64 (Compose default) |
| Small FAB corner radius (baseline) | 12 (CornerMedium) | dp | S64 (Compose default) |
| Resting elevation | 3 (6dp) | level | S4, S64 |
| Hovered elevation | 4 (8dp) | level | S4, S64 |
| Margin from screen edges (FAB) | 16; 24 in large and extra-large windows | dp | S6 |
| Color roles (default) | primary container / on primary container | — | S4 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Enabled, hovered (8% state layer, elevation 4), focused (10% state layer), pressed (10% state layer). [S4]
- When using a non-default color mapping, the state layer color matches the icon color. [S4]

## Behavior
- When a FAB animates on screen, it expands outward from a central point. [S4]
- FABs persist while content scrolls and move separately from other UI. [S4]
- Can transform into an extended FAB on larger screens or transition into a FAB menu when selected; FAB blinks away and reappears with new screen content (don’t keep it on screen when switching pages). [S4]
- Placement: in compact and medium breakpoints, the best place for the FAB is typically the lower right corner (easy to reach); in expanded breakpoints, consider placing the FAB in the upper left corner, like in the navigation rail. [S4]
- Hovering FAB raises elevation from level 3 to 4. [S47]

## Platform notes
- **Android/Compose:** `FloatingActionButton.kt` defaults to 56dp FAB (FabBaselineTokens); medium/large tokens and expressive APIs available. [S64]
- **Web:** FABs show a tooltip with label text on hover. [S4]
- **M3 Expressive:** adds medium FAB and primary/secondary/tertiary tone colors; small FAB no longer recommended; surface FABs no longer recommended. [S4]

## Sources
- [S4] FABs — https://m3.material.io/components/floating-action-button/overview (checked 2026-12-22; page updated 2026-12-02)
- [S6] FAB menu — https://m3.material.io/components/fab-menu/overview (margin)
- [S47] Elevation — https://m3.material.io/styles/elevation/overview
- [S64] Compose FloatingActionButton.kt / Fab*Tokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
