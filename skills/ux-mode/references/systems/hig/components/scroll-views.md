# Scroll views

Lets people view content larger than the view's boundaries by moving content vertically or horizontally; can show translucent scroll indicators and scroll edge effects. [S74]

## Use / avoid
- **Use.** Support default scrolling gestures and keyboard shortcuts; custom scrolling should keep expected elastic behavior. [S74]
- **Use.** Make it apparent when content is scrollable (e.g., partial content at an edge). [S74]
- **Use.** Nest scroll views only in different orientations (a horizontal scroll view inside a vertical one is fine). [S74]
- **Use.** Consider page-by-page scrolling with an overlap unit for context. [S74]
- **Use.** Auto-scroll only as much as needed to bring a selection, insertion point, or pointer-edge target into view. [S74]
- **Use.** If supporting zoom, set sensible minimum and maximum scale values. [S74]
- **Use.** Prefer the automatic scroll edge effect style. Where possible, use the default automatic style of the scroll edge effect; use one per view and keep heights consistent across split-view panes. [S74]
- **Avoid.** Avoid putting a scroll view inside another scroll view with the same orientation. [S74]
- **Avoid.** Avoid decorative scroll edge effects; use them only when a scroll view is behind floating controls. [S74]
- **Avoid.** If you use the soft scroll edge effect style, thoroughly test your interface to ensure your controls maintain legibility in a variety of contexts. [S74]
- **Avoid (iOS/iPadOS).** Don't show a scrolling indicator on the same axis as a page control in page-by-page mode. [S74]

## Variants
- Vertical or horizontal scrolling; page-by-page mode with optional overlap. [S74]
- Scroll indicator (translucent, appears after scrolling begins); scroll edge effect styles: automatic (preferred), hard, soft. [S74]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Scroll view dimensions | use system component (HIG publishes no fixed dimensions) | — | S74 |
| Scroll edge effect count | one per view; each split-view pane may have its own, consistent height | — | S74 |
| Zoom scale | set appropriate maximum and minimum scale values if zoom is supported | — | S74 |

## States
- Scroll indicator visibility: typically appears after people begin scrolling; position near beginning/middle/end shown on iOS/iPadOS/macOS/visionOS/watchOS. [S74]
- Scroll edge effect automatic/hard/soft styles. [S74]

## Behavior
- Scrolling moves content; elastic behavior expected at edges. [S74]
- Automatic scrolling conditions include: an app operation selects hidden content or places the insertion point in a hidden area; people start entering information in a location not currently visible; the pointer moves past the view edge while making a selection (follow the pointer by scrolling in its direction); people select something and scroll to a new location before acting on the selection (scroll until the selection is in view before performing the operation). [S74]
- Page-by-page scrolling defines a page size (typically current height/width) and can subtract an overlap unit. [S74]

## Platform notes
- **iOS, iPadOS.** Consider showing a page control in page-by-page mode, but not a scroll indicator on the same axis. [S74]
- Scroll edge effects apply in iOS, iPadOS, and macOS; scroll views also exist on tvOS, visionOS, and watchOS. [S74]

## Sources
- [S74] Scroll views — https://developer.apple.com/design/human-interface-guidelines/scroll-views (checked 2026-12-22; latest change-log entry: June 8, 2026 | Updated guidance for scroll edge effects.; page notice: 2026-06-08 Updated guidance for scroll edge effects.)
