# Collections

Manages an ordered set of content in a customizable, highly visual layout; ideal for image-based content. [S43]

## Use / avoid
- **Use.** Use the standard row or grid layout whenever possible. [S43]
- **Use.** Make items easy to choose with adequate padding around images so focus/hover effects are visible and content doesn't overlap. [S43]
- **Use.** Add custom interactions only when needed; defaults are tap to select, touch and hold to edit, swipe to scroll. [S43]
- **Use.** Consider using animations to provide feedback when people insert, delete, or reorder items (standard or custom). [S43]
- **Use.** On iOS/iPadOS, be cautious with dynamic layout changes; if possible, try to avoid changing the layout while people are viewing and interacting with it, unless it’s in response to an explicit action. [S43]
- **Avoid.** Avoid creating a custom layout that might confuse people or draw undue attention to itself. [S43]
- **Avoid.** Consider using a table or list instead of a collection for text-heavy content. [S43]
- **Avoid (iOS/iPadOS).** If possible, try to avoid changing the layout while people are viewing and interacting with it, unless it’s in response to an explicit action. [S43]

## Variants
- Default horizontal row or grid layouts. [S43]
- Custom layouts and custom gestures when required. [S43]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Collection dimensions/item sizes | use system component (HIG publishes no fixed dimensions) | — | S43 |
| Item padding | adequate padding around images for focus/hover and no overlap | — | S43 |

## States
- Selection (tap), editing (touch and hold), scrolling (swipe); platform handles focus/hover. [S43]
- Insert/delete/reorder animations can provide state feedback (consider using animations for this). [S43]

## Behavior
- Tap selects, touch and hold edits, swipe scrolls by default. [S43]
- **iOS/iPadOS.** Layout can change dynamically, but changes should be easy to track; if possible, try to avoid changing the layout while people are viewing and interacting with it, unless it’s in response to an explicit action. [S43]

## Platform notes
- **iOS, iPadOS.** Same default gestures and dynamic-layout caution apply on iOS/iPadOS. [S43]
- Available on iOS, iPadOS, macOS, tvOS, and visionOS; not listed for watchOS. [S43]

## Sources
- [S43] Collections — https://developer.apple.com/design/human-interface-guidelines/collections (checked 2026-12-22; no dated change-log entry on page)
