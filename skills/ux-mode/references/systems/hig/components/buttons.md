# Buttons

Initiates an instantaneous action; combines style, content (symbol, text, or both), and role. [S53]

## Use / avoid
- **Use.** In general, use a button that has a prominent visual style for the most likely action in a view; keep prominent buttons to one or two per view. [S53]
- **Use.** Use style, not size, to distinguish the preferred choice; same-size buttons signal a coherent set. [S53]
- **Use.** Assign the primary role to the button people are most likely to choose, but never to a destructive button, even if it is the most likely choice. [S53]
- **Use.** Give custom buttons a press state. [S53]
- **Use.** Give a button enough space around it to be visually distinct and easy to select; hit-region minimums are in a11y.md (not duplicated here). (see a11y.md)
- **Use.** Try to associate familiar actions with familiar SF Symbols (for example `square.and.arrow.up` for share). [S53]
- **Use.** Consider using text when a short label communicates more clearly than an icon; write a few words that succinctly describe what the button does, and consider starting with a verb (title-style capitalization). [S53]
- **Use.** On iOS/iPadOS, configure a button to show an activity indicator for work that does not finish immediately, optionally with an alternate label (for example Checkout → Checking out…). [S53]
- **Avoid.** Avoid applying a similar color to button labels and a colorful content-layer background; prefer monochrome labels over rich content. [S53]
- **Avoid.** Avoid showing two options with different button sizes when they form a set of choices. [S53]

## Variants
- Content: symbol, text label, or both. [S53]
- Roles: Normal (no specific meaning), Primary (default/most likely), Cancel (cancels current action), Destructive (can destroy data). [S53]
- Style: system button styles provide built-in interaction states, accessibility support, and appearance adaptation; styles are platform-defined and communicate the action hierarchy. [S53]
- iOS/iPadOS in-progress variant: activity indicator beside the original or alternate label, replacing the button image. [S53]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Button dimensions | use system component (HIG publishes no fixed iOS/iPadOS dimensions) | — | S53 |
| Prominent buttons | one or two per view (HIG guidance) | per view | S53 |
| Hit region / spacing | see a11y.md (touch targets; not duplicated here) | — | see a11y.md |
| Label style | title-style capitalization; consider starting with a verb | — | S53 |
| Fixed button height/width | [unverified] not published; use system component | — | S53 |

## States
- Press state: required for custom buttons; without it a button feels unresponsive. [S53]
- In-progress state on iOS/iPadOS: system activity indicator with the original or alternate label. [S53]
- Standard system buttons provide built-in interaction states, accessibility support, and appearance adaptation. [S53]

## Behavior
- A button initiates an instantaneous action. [S53]
- A primary button responds to the Return key; in a temporary view (sheet, editable view, alert) the primary role lets the view close automatically when Return is pressed. [S53]
- Role affects appearance: primary uses the app accent color; destructive uses system red. [S53]

## Platform notes
- **iOS, iPadOS.** Use the system activity-indicator behavior for delayed actions; the indicator appears next to the original or alternate label and hides the button image. [S53]
- macOS adds push buttons, square buttons, help buttons, and image buttons (image buttons use about 10 pixels of padding between image and button edges; one help button per window). [S53]
- visionOS defines circle, rounded-rectangle, and capsule button shapes, with Mini/Small/Regular/Large/Extra large sizes (28–64 pt); aim to place buttons so their centers are at least 60 pts apart. [S53]
- watchOS displays inline buttons as capsules; primary actions prefer full-width buttons. [S53]

## Sources
- [S53] Buttons — https://developer.apple.com/design/human-interface-guidelines/buttons (checked 2026-12-22; latest change-log entry: December 16, 2025 | Updated guidance for Liquid Glass.; page notice: 2025-12-16 Updated guidance for Liquid Glass.)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
