# App bars

App bars are placed at the top of the screen to help people navigate and describe the current page; they display labels and page-navigation controls and carry 1–2 essential actions. M3 Expressive variants: search app bar, small, medium flexible, large flexible. [S31]

## Use / avoid
- **Use** to describe the current page and provide 1–2 essential page actions; use a toolbar for page actions/controls. [S31]
- **Use** medium flexible and large flexible app bars in place of baseline medium/large (no longer recommended). [S31]
- **Use** center-aligned or leading-aligned text configuration; optional subtitle and imagery/filled buttons are supported. [S31]
- **Use** on scroll a fill color to separate the bar from body content. [S31]
- **Avoid** changing heading/subtitle size or adding too many actions. [S31]
- **Avoid** baseline medium/large app bars in new Expressive designs. [S31]

## Variants
- **M3 Expressive variants:** search app bar, small, medium flexible, large flexible. [S31]
- **Baseline variants:** small (still available), center-aligned merged into small, medium (not recommended), large (not recommended). [S31]
- **Configurations:** leading-aligned (default) or centered text. [S31]
- **Search app bar:** opens the search view component when the search bar is selected. [S31]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Small app bar height | 64 | dp | S64 (Compose default) |
| Search container height (inside app bar) | 56 | dp | S64 (Compose default) |
| Medium flexible height — without / with subtitle | 112 / 136 | dp | S64 (Compose default) |
| Large flexible height — without / with subtitle | 120 / 152 | dp | S64 (Compose default) |
| Baseline medium / large app bar height (not recommended) | 112 / 152 | dp | S64 (Compose default) |
| Leading / trailing padding | 4 / 4 (Space50) | dp | S64 (Compose default) |
| Search leading / trailing padding | 8 / 8 (Space100) | dp | S64 (Compose default) |
| Icon size | 24 | dp | S64 (Compose default) |
| Avatar size | 32 | dp | S64 (Compose default) |
| Title style — small / medium flexible / large flexible | Title large / Headline medium / Display small | — | S64 (Compose default) |
| Subtitle style — small / medium flexible / large flexible | Label medium / Label large / Title medium | — | S64 (Compose default) |
| Search label style | Body large | — | S64 (Compose default) |
| Container color / on-scroll container color | surface / surface container | — | S64 (Compose default) |
| Resting / on-scroll elevation | 0 / 2 (0dp / 3dp) | level | S64 (Compose default) |
| Baseline medium / large title style | Headline small / Headline medium | — | S64 (Compose default) |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Resting and scrolled: on scroll apply a fill color (surface container) and elevation level 2 to separate from content; no drop shadow. [S31] [S64]
- Actions/icon buttons inside keep their own states. [S31]

## Behavior
- Scroll: bar changes color/elevation (or scrolls off-screen); can animate on and off screen with another bar of controls (for example chips). [S31]
- Can have leading navigation button, trailing actions/elements, headline, subtitle, image/logo, filled icon button. [S31]
- Search app bar: trailing actions can sit inside and outside the search bar; selecting it opens search view. [S31]
- Text can be leading-aligned or centered. [S31]

## Platform notes
- **Android/Compose:** `AppBar.kt` provides small/medium/large top app bars, medium/large flexible variants, and search app bar support via search bar tokens. [S64]
- **M3 Expressive:** renamed top app bar → app bar; added search app bar; medium/large baseline no longer recommended; small gains subtitle, center alignment, flexible elements. [S31]

## Sources
- [S31] App bars — https://m3.material.io/components/app-bars/overview (checked 2026-12-22; page updated 2026-07-24)
- [S64] Compose AppBar.kt / AppBar*Tokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
