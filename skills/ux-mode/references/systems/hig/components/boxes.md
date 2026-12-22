# Boxes

Creates a visually distinct group of logically related information and components; by default uses a visible border or background color and can include a title. [S42]

## Use / avoid
- **Use.** Prefer keeping a box relatively small compared with its containing view. [S42]
- **Use.** Consider using padding and alignment to communicate additional grouping within a box rather than nesting boxes. [S42]
- **Use.** If you need a title, write a brief phrase that describes the contents; use sentence-style capitalization. Avoid ending punctuation unless you use a box in a settings pane, where you append a colon. [S42]
- **Use.** On iOS/iPadOS, boxes use the secondary and tertiary background colors by default. [S42]
- **Avoid.** Prefer keeping a box relatively small in comparison with its containing view; as a box’s size gets close to the size of the containing window or screen, it becomes less effective at communicating separation and can crowd other content. [S42]
- **Avoid.** Avoid nested boxes; adding them can make the interface feel busy and constrained. [S42]
- **Avoid.** Avoid ending punctuation in a box title unless it's a settings pane (colon). [S42]

## Variants
- Box with border/background; optional title. [S42]
- iOS/iPadOS default appearance uses secondary and tertiary background colors. [S42]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Box dimensions | use system component (HIG publishes no fixed dimensions); keep smaller than container | — | S42 |

## States
- No interactive states; boxes are static grouping containers. [S42]

## Behavior
- Groups content visually; title can help VoiceOver users predict content inside. [S42]

## Platform notes
- **iOS, iPadOS.** Uses secondary and tertiary background colors by default. [S42]
- Available on iOS, iPadOS, macOS, and visionOS. [S42]

## Sources
- [S42] Boxes — https://developer.apple.com/design/human-interface-guidelines/boxes (checked 2026-12-22; no dated change-log entry on page)
