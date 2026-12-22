# Action sheets

A modal view that presents choices related to an action people initiate. [S69]

## Use / avoid
- **Use.** Use an action sheet, not an alert, for choices related to an intentional action. [S69]
- **Use.** Use action sheets sparingly because they interrupt the current task. [S69]
- **Use.** Aim to keep titles short enough to display on a single line; provide a message only if necessary. [S69]
- **Use.** If needed, provide a Cancel button that rejects a potentially destructive action; place it at the bottom (watchOS upper-left). [S69]
- **Use.** Make destructive choices visually prominent: use destructive style and place them at the top of the sheet where they tend to be most noticeable. [S69]
- **Use.** On iOS/iPadOS use an action sheet, not a menu, for choices related to an action. [S69]
- **Avoid (iOS/iPadOS).** Avoid letting an action sheet scroll; scrolling an action sheet can be hard to do without inadvertently tapping a button. [S69]
- **Avoid.** Don't use an alert when people need additional choices related to the action. [S69]
- **Avoid.** Don't use a menu for action-related clarifying choices on iOS/iPadOS. [S69]

## Variants
- Title + optional message + buttons (default, destructive, Cancel). [S69]
- SwiftUI confirmation dialog; UIKit `UIAlertController.Style.actionSheet` on iOS/iPadOS/tvOS. [S69]
- watchOS system style: title, optional message, Cancel, one or more buttons with Default/Destructive/Cancel styles. [S69]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Action sheet dimensions | use system component (HIG publishes no fixed dimensions) | — | S69 |
| watchOS button count | no more than four buttons including Cancel; aim for no more than three additional choices | buttons | S69 |

## States
- Button styles: Default (no special meaning), Destructive (destroys data), Cancel (dismisses without action). [S69]
- Destructive buttons visually prominent; Cancel placed at bottom. [S69]

## Behavior
- Modal view presented when an action may need clarifying choices; choosing an option dismisses it (Cancel rejects). [S69]
- Destructive choices appear at the top, Cancel at the bottom; avoid scrolling on iOS/iPadOS. [S69]

## Platform notes
- **iOS, iPadOS.** Use an action sheet, not a menu, for choices related to an action; avoid scrolling. [S69]
- watchOS: title, optional message, Cancel, additional buttons; no more than four buttons total. [S69]
- Not supported in visionOS; no additional considerations for macOS or tvOS. [S69]

## Sources
- [S69] Action sheets — https://developer.apple.com/design/human-interface-guidelines/action-sheets (checked 2026-12-22; no dated change-log entry on page)
