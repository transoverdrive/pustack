# Carousel

Carousels show a collection of items that can be scrolled on and off the screen; items emphasize visuals with optional brief text, resize dynamically, and use parallax/snap motion. [S13]

## Use / avoid
- **Use** carousels to browse many visual items; choose layout by content: multi-browse (many items, photos), uncontained (text-heavy/custom), hero/center-aligned hero (spotlight large visuals), full-screen (immersive vertical feeds). [S13]
- **Use** snap-scrolling for multi-browse, hero, and full-screen; default scrolling is recommended for uncontained. [S13]
- **Use** an accessible way to view all items without horizontal scrolling on vertically-scrolling pages (Show all button or header arrow button); not required for full-screen. [S13]
- **Avoid** text/imagery too small to recognize; at compact breakpoints show up to three items if they have text. [S13]
- **Avoid** full-screen layout in landscape or outside portrait compact/medium. [S13]
- **Avoid** adding buttons inside or beside the carousel; place them above/below. [S13]

## Variants
- **Layouts:** multi-browse, uncontained, uncontained multi-aspect ratio, hero, center-aligned hero, full-screen. [S13]
- **Alignment:** start-aligned or center-aligned. [S13]
- **Scrolling:** default, snap-scrolling. [S13]
- **Anatomy:** container; large/medium/small carousel items. [S13]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Item corner radius (multi-browse, uncontained, multi-aspect, hero, center hero) | 28 | dp | S13 |
| Multi-browse leading/trailing padding | 16 | dp | S13 |
| Multi-browse top/bottom padding | 8 | dp | S13 |
| Multi-browse padding between elements | 8 | dp | S13 |
| Small item width (dynamic) | 40–56 | dp | S13 |
| Uncontained leading padding | 16 | dp | S13 |
| Uncontained top/bottom padding | 8 | dp | S13 |
| Uncontained padding between elements | 8 | dp | S13 |
| Uncontained multi-aspect leading padding | 16 | dp | S13 |
| Uncontained multi-aspect top/bottom / between padding | 8 / 8 | dp | S13 |
| Uncontained multi-aspect item width range | 9:16 to 16:9 | aspect ratio | S13 |
| Hero / center-aligned hero leading-trailing padding | 16 | dp | S13 |
| Hero / center-aligned hero top/bottom / between padding | 8 / 8 | dp | S13 |
| Full-screen leading/trailing and top/bottom padding | 0 / 0 | dp | S13 |
| Full-screen padding between elements | 16 | dp | S13 |
| Full-screen alignment | centered | — | S13 |
| Show all button padding | 4 | dp | S13 |
| Header arrow icon size | 48 | dp | S13 |
| Compact breakpoint with text | up to 3 items | items | S13 |
| Carousel container role | container (accessible label) | — | S13 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Carousel item states: enabled, hovered, focused, pressed, disabled. [S13]
- Items change size/shape as they move through the carousel (dynamic widths, parallax, snap). [S13]

## Behavior
- **Scroll:** horizontal swipe/scroll (full-screen scrolls vertically); default or snap-scrolling; items snap into place after scroll to maintain layout; hero scrolls one item at a time; multi-browse scrolls many items. [S13]
- **Parallax:** item visuals move at a different speed than content while scrolling. [S13]
- **Keyboard/focus:** initial focus on first carousel item; arrows navigate items; avoid focusing container; each item's label gives the current item and the total number of items. [S13]
- **Vertical pages:** provide Show all button below carousel or header arrow icon to open a vertical list; button padding 4dp. [S13]
- **Full-screen:** only portrait compact/medium; vertically scrollable; snap-scrolling only. [S13]

## Platform notes
- **Android/Compose:** `carousel/` package (`Carousel.kt`, `CarouselState.kt`, `Keylines.kt`, `CarouselParallaxScrollEffect.kt` etc.). [S64]
- **M3 updates:** November 2025 added uncontained multi-aspect ratio layout; earlier added uncontained/full-screen/centered/hero/multi-browse. [S13]

## Sources
- [S13] Carousel — https://m3.material.io/components/carousel/overview (checked 2026-12-22; page updated 2026-11-23)
- [S64] Compose carousel package — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/carousel (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
