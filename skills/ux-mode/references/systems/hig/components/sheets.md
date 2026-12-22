# Sheets

Helps people perform a scoped task closely related to their current context; can be modal or, on iOS/iPadOS, nonmodal. [S75]

## Use / avoid
- **Use.** Use a sheet to request specific information or present a simple task people can complete before returning to the parent view. [S75]
- **Use (iOS/iPadOS).** For complex or prolonged flows, consider a full-screen modal style instead (e.g., `UIModalPresentationStyle.fullScreen`); macOS may use a new window or full-screen mode and visionOS a Full Space. [S75]
- **Use.** Display only one sheet at a time from the main interface; if another sheet must appear, close the first before showing the new one. [S75]
- **Use.** Provide an alternative to Done: pair Done with Cancel, or use Back for previous steps. [S75]
- **Use.** On iOS/iPadOS single-view sheets: Cancel belongs on the leading edge of the top toolbar; Done belongs on the trailing edge. [S75]
- **Use.** Use a nonmodal view for supplementary items that affect the main task in the parent view; to keep interacting with the main window, consider a split view in visionOS or a panel in macOS; in iOS and iPadOS, you can use a nonmodal sheet for this workflow. [S75]
- **Avoid.** Avoid showing all three buttons — Cancel, Done, and Back — together. [S75]
- **Avoid.** Avoid relying solely on Done to exit; it implies completing the task is the only way out. [S75]
- **Avoid.** For complex or prolonged flows, consider alternatives to sheets: on iOS/iPadOS a full-screen style of modal view can work well for media, photos, camera views, or multistep tasks; on macOS consider a new window or full-screen mode; in visionOS you can offer a transition to a Full Space. [S75]

## Variants
- Modal sheet (always modal on macOS, tvOS, visionOS, watchOS; may be modal or nonmodal on iOS/iPadOS). [S75]
- Common buttons: Cancel/Close (dismiss without saving), Done (complete/save), Back (previous step). [S75]
- Nonmodal sheet (iOS/iPadOS), e.g., formatting controls affecting a note. [S75]
- Multi-step sheet flows: button placement can vary across steps. [S75]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Sheet dimensions | use system component (HIG publishes no fixed dimensions) | — | S75 |
| Sheets shown | one at a time from the main interface | sheets | S75 |
| Button placement (iOS/iPadOS single view) | Cancel leading top toolbar; Done trailing | — | S75 |
| Buttons shown together | don't show Cancel, Done, and Back together | — | S75 |

## States
- Modal state: parent view is blocked until dismissal. [S75]
- Nonmodal state (iOS/iPadOS): people use the sheet to affect the parent view without dismissing the sheet. [S75]

## Behavior
- Cancel/Close dismisses without saving; Done completes or saves; Back navigates to a previous step and isn't intended to dismiss the sheet. [S75]
- If an action inside a sheet opens another sheet, close the first sheet before displaying the new one. [S75]
- On iOS/iPadOS single-view sheets, the Cancel button sits on the leading edge of the top toolbar. [S75]

## Platform notes
- **iOS, iPadOS.** Sheets can be modal or nonmodal. [S75]
- **iOS, iPadOS.** Single-view sheet: Cancel leading top toolbar, Done trailing; multi-step placement can vary. [S75]
- **iOS, iPadOS.** For complex or prolonged flows, consider alternatives to sheets; a full-screen modal style can work well on iOS and iPadOS (e.g., full-screen modal for video, photo, camera, multi-step editing). [S75]
- macOS/tvOS/visionOS/watchOS sheets are always modal; macOS may prefer a new window or full-screen mode; visionOS can transition to a Full Space. [S75]

## Sources
- [S75] Sheets — https://developer.apple.com/design/human-interface-guidelines/sheets (checked 2026-12-22; latest change-log entry: March 24, 2026 | Updated guidance for button placement.; page notice: 2026-03-24 Updated guidance for button placement.)
