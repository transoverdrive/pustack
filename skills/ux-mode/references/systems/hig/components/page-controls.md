# Page controls

Displays a row of indicator images, each representing a page in a flat, ordered list; supports navigating pages. [S71]

## Use / avoid
- **Use.** Use page controls for ordered, sequential pages, not hierarchical or non-sequential relationships; for more complex navigation, consider using a sidebar or split view instead. [S71]
- **Use.** Center the page control horizontally near the bottom of the view. [S71]
- **Use.** Keep page count reasonable: more than about 10 dots are hard to count at a glance; for more than 10 pages, consider another arrangement such as a grid. [S71]
- **Use.** Custom indicator images should be simple and clear, without negative space, text, or inner lines; consider using simple SF Symbols as indicators or design your own icons. [S71]
- **Use.** Use at most two different indicator images; customize the default only when it enhances meaning. [S71]
- **Use.** Let the system color indicators automatically. [S71]
- **Avoid.** Don't use page controls for hierarchical or non-sequential navigation. [S71]
- **Avoid.** Avoid too many dots or more than two indicator images. [S71]
- **Avoid.** Avoid coloring indicator images. [S71]
- **Avoid (iOS/iPadOS).** Don't use the scrubber interaction with the minimal background style (no visual feedback). [S71]
- **Avoid.** Don't animate page transitions while scrubbing. [S71]

## Variants
- Default dots; custom default indicator image; unique image for a special page (e.g., `location.fill`). [S71]
- iOS/iPadOS background styles: Automatic (background only on interaction), Prominent (always shown; use only when primary navigation), Minimal (never shown). [S71]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Page control dimensions | use system component (HIG publishes no fixed dimensions) | — | S71 |
| Dot count guidance | more than about 10 dots are hard to count at a glance | dots | S71 |
| Indicator image types | no more than two different indicator images | types | S71 |

## States
- Solid dot = current page; other dots = available pages. [S71]
- Overflow state: indicators shrink at both sides when more items don't fit. [S71]
- Background state: Automatic shows background only while interacting; Prominent always (use only when the control is the primary navigational control in the screen); Minimal never. [S71]

## Behavior
- Tap leading/trailing side of current-page indicator to reveal previous/next page; iPadOS pointer can target a specific indicator. [S71]
- **iOS/iPadOS.** Scrubbing: touch and drag left/right; opens pages in sequence; dragging past the edge jumps to first/last. [S71]
- Use animated scrolling only for tapping, not scrubbing. [S71]

## Platform notes
- **iOS, iPadOS.** Tapping/scrubbing behavior, iPadOS pointer targeting, Automatic/Prominent/Minimal backgrounds, and no scrubbing animation. [S71]
- Available on iOS, iPadOS, tvOS, visionOS, and watchOS. [S71]

## Sources
- [S71] Page controls — https://developer.apple.com/design/human-interface-guidelines/page-controls (checked 2026-12-22; latest change-log entry: June 21, 2023 | Updated to include guidance for visionOS.; page notice: 2023-06-21 Updated to include guidance for visionOS.)
