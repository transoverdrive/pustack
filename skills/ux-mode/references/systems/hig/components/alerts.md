# Alerts

Gives people critical information they need right away; appears modally and can require action. [S70]

## Use / avoid
- **Use.** Use alerts sparingly for essential information and useful actions; don't use them merely to inform. [S70]
- **Use.** Include a title, optional informative text, and up to three buttons; keep the title complete and specific but not verbose. [S70]
- **Use.** Use one- or two-word button titles that describe the result; prefer specific verbs (Erase, Clear, Delete); only in informational alerts, you can use OK for acceptance (avoid Yes/No). [S70]
- **Use.** Always use Cancel for a cancel button; in general, place the button people are most likely to choose (the default button) on the trailing side of a row or top of a stack; Cancel buttons are typically on the leading side of a row or at the bottom of a stack. [S70]
- **Use.** Use destructive style for unintended destructive actions and include a Cancel button; don't make Cancel the default. [S70]
- **Use.** Include a text field only if needed to resolve the situation (e.g., password), supported on iOS/iPadOS/macOS/visionOS. [S70]
- **Use.** Provide alternative cancel paths when sensible (Exit to Home on iOS/iPadOS; Esc or Command-Period on iOS/iPadOS/macOS/visionOS). [S70]
- **Avoid.** Avoid an alert just to provide information; prefer communicating it within the relevant context. [S70]
- **Avoid.** Avoid alerts for common, undoable actions (even destructive ones like deleting an email). [S70]
- **Avoid.** Avoid showing an alert at app startup. [S70]
- **Avoid.** Avoid OK as the default button title unless the alert is purely informational. [S70]
- **Avoid.** Avoid titles that wrap to more than two lines and avoid alerts that scroll on iOS/iPadOS. [S70]
- **Avoid.** On iOS/iPadOS, don't use an alert for action-related choices; use an action sheet. [S70]

## Variants
- Title + optional message + up to three buttons; optional text field on iOS/iPadOS/macOS/visionOS. [S70]
- macOS/visionOS can add an icon and accessory view; macOS can add a suppression checkbox and Help button. [S70]
- Buttons: default (trailing/top), Cancel (leading/bottom), destructive style. [S70]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Alert dimensions | use system component (HIG publishes no fixed dimensions) | — | S70 |
| Buttons | up to three | buttons | S70 |
| Title length | avoid titles that wrap to more than two lines | lines | S70 |
| Button titles | aim for one or two words | words | S70 |
| Text field | optional, to resolve the situation; supported on iOS/iPadOS/macOS/visionOS | — | S70 |

## States
- Default button: trailing side of a row or top of a stack; Cancel: leading side or bottom. [S70]
- Destructive style identifies actions people didn't deliberately choose. [S70]
- Single-button alert: use Done, not Cancel, if it is both the only and default button. [S70]

## Behavior
- Modal interruption; alerts with destructive actions include Cancel; Cancel is never the default. [S70]
- Keyboard cancellation: Esc or Command-Period on attached keyboard (iOS/iPadOS/macOS/visionOS); Exit to Home on iOS/iPadOS; Menu on tvOS remote. [S70]
- On iOS/iPadOS, when possible, avoid displaying an alert that scrolls; although an alert might scroll if the text size is large enough, minimize the potential by keeping alert titles short and including a brief message only when necessary. [S70]

## Platform notes
- **iOS, iPadOS.** Can include a text field; use an action sheet for choices related to an intentional action; avoid scrolling. [S70]
- **iOS, iPadOS.** Cancel alternatives: Exit to Home, Esc, Command-Period on a hardware keyboard. [S70]
- visionOS accessory view: maximum height 154 pt and 16-pt corner radius. [S70]
- macOS/visionOS can include an icon/accessory; macOS adds suppression checkbox and Help button; tvOS cancels with Menu on the remote. [S70]

## Sources
- [S70] Alerts — https://developer.apple.com/design/human-interface-guidelines/alerts (checked 2026-12-22; latest change-log entry: February 2, 2024 | Enhanced guidance for using default and Cancel buttons.; page notice: 2024-02-02 Enhanced guidance for using default and Cancel buttons.)
