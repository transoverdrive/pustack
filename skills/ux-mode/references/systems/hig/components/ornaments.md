# Ornaments

In visionOS, presents controls and information related to a window without crowding or obscuring its contents; floats parallel to the window. [S59]

## Use / avoid
- **Use.** Consider an ornament for frequently needed controls/information in a consistent location close to the window. [S59]
- **Use.** In general keep ornaments visible; hiding makes sense when diving into content (e.g., video/photo). [S59]
- **Use.** With multiple ornaments, prioritize overall visual balance. [S59]
- **Avoid.** Not supported on iOS/iPadOS (visionOS only). [S59]

## Variants
- Ornaments can appear on any window edge and contain buttons, segmented controls, and other views; system uses ornaments for toolbars/tab bars/playback controls. [S59]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Ornament dimensions | use system component (HIG publishes no fixed sizes) | — | S59 |

## States
- Visible or hidden; moves with the window maintaining relative position. [S59]

## Behavior
- Floats parallel to the window slightly in front along z; stays fixed relative to window when content scrolls. [S59]

## Platform notes
- **iOS, iPadOS.** Not available on iOS/iPadOS (visionOS only). [S59]
- visionOS only. [S59]

## Sources
- [S59] Ornaments — https://developer.apple.com/design/human-interface-guidelines/ornaments (checked 2026-12-22; latest change-log entry: February 2, 2024 | Added guidance on using multiple ornaments.; page notice: 2024-02-02 Added guidance on using multiple ornaments.)
