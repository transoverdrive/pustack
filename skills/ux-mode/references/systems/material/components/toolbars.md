# Toolbars

Toolbars display frequently used actions relevant to the current page. M3 Expressive has two variants — docked toolbar and floating toolbar — with standard and vibrant color styles; the baseline bottom app bar is no longer recommended. [S10]

## Use / avoid
- **Use** a docked toolbar for global actions that stay the same across pages; it spans the full window width. [S10]
- **Use** a floating toolbar for contextual actions relevant to body content or a specific page; horizontal or vertical layout, can be paired with a FAB. [S10]
- **Use** standard color for body focus; vibrant color to emphasize controls or indicate a temporary mode such as editing. [S10]
- **Avoid** showing a toolbar and a navigation bar at the same time — not both at once; show the navigation bar on primary pages and toolbars on subsequent pages with actions. [S10]
- **Avoid** the baseline bottom app bar in new designs (use docked toolbar). [S10]

## Variants
- **Variant:** docked toolbar, floating toolbar; baseline bottom app bar (not recommended). [S10]
- **Color:** standard (default), vibrant. [S10]
- **Floating layout:** horizontal (default), vertical; with FAB. [S10]
- **Slots:** can hold icon buttons, buttons, text fields, and other controls. [S10]

## Size and layout

**Quick summary (effective defaults; raw rules below).**

| Item | Effective default | Variants | States | Behavior | Source IDs |
|---|---|---|---|---|---|
| Toolbar | height `64` dp for all toolbars; center-aligned; minimum outside padding `16` dp; docked spans full window width; floating horizontal (default) / vertical | docked / floating; floating horizontal (default) / vertical / with FAB; color standard (default) / vibrant; baseline bottom app bar not recommended | no toolbar-level states listed; placed controls keep their states; standard vs vibrant color mappings | docked for global actions; floating over body content, can hide/show or collapse on scroll, pair with FAB, or act like tabs; actions that do not fit move to a menu; min horizontal margin `16` dp, vertical `24` dp | S10, S64 |

Toolbar between-item spacing context: the M3 pages checked give `8` dp (center-aligned) and `32` dp ("just the default") as between-item defaults, but do not state which variant/context each applies to — context for each is `[unverified]`.

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Toolbar height (default, all toolbars) | 64 | dp | S10, S64 |
| Minimum outside padding | 16 | dp | S10 |
| Docked inner leading/trailing padding | 16 / 16 (Space200) | dp | S64 (Compose default) |
| Docked padding between items | 8 (center-aligned) and 32 both given as defaults; context for each `[unverified]` | dp | S10 |
| Docked inner spacing min / max (token) | 4 / 32 | dp | S64 (Compose default) |
| Floating horizontal height | 64 | dp | S64 (Compose default) |
| Floating vertical width | 64 | dp | S64 (Compose default) |
| Floating internal padding leading/trailing | 8 / 8 (Space100) | dp | S64 (Compose default) |
| Floating between-item space | 4 (Space50) | dp | S64 (Compose default) |
| Floating horizontal external margin | 16 (Space200) | dp | S64 (Compose default) |
| Floating vertical external margin | 24 (Space300) | dp | S64 (Compose default) |
| Floating toolbar elevation / shape | level 3 (6dp) / full | — | S64 (Compose default) |
| Baseline bottom app bar height / elevation | 80dp / level 2 (3dp) | dp | S64 (Compose default) |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Contains placed components with their own states (buttons, icon buttons, text fields). [S10]
- Standard vs vibrant color schemes change container/control color mappings (standard surface container; vibrant primary container). [S10]

## Behavior
- Actions that do not fit in a toolbar move into a menu. [S10]
- Docked spans full width; floating floats over content and can reposition; horizontal floating toolbar min 16dp from window edge; vertical toolbar min 24dp margin. [S10]
- Can hide/show on scroll; can be paired with a FAB; floating toolbar can act like tabs between related pages. [S10]
- XR: toolbar orbiter aligns with floating toolbar, horizontal or vertical. [S10]

## Platform notes
- **Android/Compose:** floating toolbar is a separate component from docked toolbar and bottom app bar (`FloatingToolbar.kt`, `AppBar.kt` bottom app bar). [S10] [S64]
- On Compose, floating toolbar with FAB is fully supported; on other platforms each component is added separately. [S10]
- Baseline bottom app bar is still supported but not recommended. [S10]

## Sources
- [S10] Toolbars — https://m3.material.io/components/toolbars/overview (checked 2026-12-22; page updated 2026-07-28)
- [S64] Compose FloatingToolbar.kt / DockedToolbarTokens.kt / FloatingToolbarTokens.kt / BottomAppBarTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
