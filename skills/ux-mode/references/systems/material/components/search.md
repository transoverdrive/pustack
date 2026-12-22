# Search

Search lets people enter a keyword or phrase to get relevant information; M3 combines search bar and search view under "Search", with contained (recommended) or divided (baseline) styles and docked or full-screen result layouts. [S25]

## Use / avoid
- **Use** for navigating a product with queries; a search bar can include a leading search icon, hinted search text, and optional trailing icons. [S25]
- **Use** a search app bar for a global, emphasized entry point; a search icon button when search is secondary or not the main focus. [S25] [S31]
- **Use** contained style and suggestions/results in a list below the search bar; use list gaps to group results. [S25]
- **Use** the docked or full-screen layout. [S25]
- **Avoid** the divided (baseline) style in new Expressive designs (not recommended; use contained). [S25]
- **Avoid** changing the contained bar container shape between unfocused/focused states. [S25]

## Variants
- **Styles:** contained (Expressive; recommended), divided (baseline; not recommended). [S25]
- **Variants:** search bar (unfocused) and search view (focused interactions); layouts docked/full-screen. [S25]
- **Trailing elements:** icon buttons, avatar, or both. [S25]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Search bar height | 56 | dp | S25, S64 |
| Search bar container width | min 360; max 720 | dp | S25, S64 |
| Unfocused leading / trailing padding | 24 / 24 | dp | S25 |
| Focused search view leading / trailing padding (Compose margin) | 12 / 12 | dp | S25, S64 (Compose default) |
| Focused contained search bar leading / trailing padding | 16 / 16 | dp | S25 |
| Leading icon–label padding (from tap target) | 4 | dp | S25 |
| Label–trailing icon padding | 4 | dp | S25 |
| Avatar size | 30 | dp | S25, S64 |
| Docked container (focused) width | min 360; max 720 | dp | S25, S64 |
| Docked container (focused) height | min 240; max 2/3 of screen height | dp | S25, S64 |
| Full-screen container width/height | full width / full height | — | S25 |
| Focused docked search bar height | 56 | dp | S25 |
| Focused full-screen header container height (Compose token) | 72 | dp | S64 (Compose default) |
| Docked header container height (Compose token) | 56 | dp | S64 (Compose default) |
| Compose leading/trailing margin (search bar) | 24 / 24 (Space300) | dp | S64 (Compose default) |
| Compose leading/trailing margin (search view) | 12 / 12 (Space150) | dp | S64 (Compose default) |
| Compose docked results gap | 2 (Space25) | dp | S64 (Compose default) |
| Icon size | 24 | dp | S64 (Compose default) |
| Colors | full-screen: surface container low; docked: surface container high | — | S25 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Search bar: enabled, hovered, focused, pressed (ripple). [S25]
- Search suggestions/results: enabled, hovered, focused, pressed (ripple). [S25]
- In focused search, individual elements maintain their own interaction states. [S25]

## Behavior
- **Focus:** selecting the search bar opens focused search; the bar expands (margins change from 24dp to 12dp); suggestions/results appear in a list below. [S25]
- **Layouts:** docked opens a list below with scrim over main content; full-screen expands to fill the screen. [S25]
- **Suggestions:** can appear before text; results appear while typing or after submission; use list component by default, with grouping gaps. [S25]
- **Search app bar:** selecting it opens the search view component. [S31]
- **Trailing elements:** search bar can include optional trailing icons; avatar size is 30 dp. [S25]
- On focus, bar container shape stays the same in contained style. [S25]

## Platform notes
- **Android/Compose:** `SearchBar.kt` / `SearchBarTokens.kt` / `SearchViewTokens.kt`; `SearchBarDefaults.InputFieldHeight = 56.dp`; min/max width 360/720; `DockedExpandedTableMinHeight = 240.dp`; max height ratio 2/3 screen. [S64]
- **M3 Expressive:** new visual style, motion, trailing icon flexibility; contained style recommended; search bar grows wider when focused. [S25]

## Sources
- [S25] Search — https://m3.material.io/components/search/overview (checked 2026-12-22; page updated 2026-12-14)
- [S31] App bars — https://m3.material.io/components/app-bars/overview
- [S64] Compose SearchBar.kt / SearchBarTokens.kt / SearchViewTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
