# Text views

Displays multiline, styled text content, optionally editable; scrolls when content exceeds the view. [S40]

## Use / avoid
- **Use.** Use a text view for long, editable, or specially formatted text; use a label or text field for small amounts of text. [S40]
- **Use.** Keep text legible; adopt Dynamic Type and test with accessibility options such as Bold Text. [S40]
- **Use.** If a text view contains useful information such as an error message, a serial number, or an IP address, consider letting people select and copy it for pasting elsewhere. [S40]
- **Use.** Show the appropriate keyboard type for editable text on iOS/iPadOS. [S40]
- **Avoid.** Avoid using a text view for a small amount of non-editable text; use a simpler label. [S40]
- **Avoid.** Avoid font/color combinations that hurt readability; adopt Dynamic Type and test content with accessibility options such as Bold Text. [S40]

## Variants
- Display-only or editable text view; multiline styled text; scrollable. [S40]
- Default alignment leading edge with system label color. [S40]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Text view dimensions | use system component (any height; scrolls when content exceeds view) | — | S40 |
| Text selection/editing | editable text view raises keyboard on iOS/iPadOS/visionOS when selected | — | S40 |

## States
- In iOS, iPadOS, and visionOS, if a text view is editable, a keyboard appears when people select the view; by default content aligns to the leading edge and uses the system label color. [S40]
- No disabled/error states enumerated on HIG page (`[unverified]` for explicit state list); default alignment leading edge and system label color. [S40]

## Behavior
- Scrolls when content exceeds bounds; text selection/copy for useful text; on iOS, iPadOS, and visionOS an editable view raises the keyboard when selected. [S40]

## Platform notes
- **iOS, iPadOS, visionOS.** If a text view is editable, a keyboard appears when people select it; choose keyboard type appropriate to content. [S40]
- watchOS guidance updated for watchOS 10; text views available on macOS/tvOS/visionOS/watchOS. [S40]

## Sources
- [S40] Text views — https://developer.apple.com/design/human-interface-guidelines/text-views (checked 2026-12-22; latest change-log entry: June 5, 2023 | Updated guidance to reflect changes in watchOS 10.; page notice: 2023-06-05 Updated guidance to reflect changes in watchOS 10.)
