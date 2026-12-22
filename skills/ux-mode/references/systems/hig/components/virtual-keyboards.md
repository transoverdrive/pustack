# Virtual keyboards

On devices without physical keyboards, the system offers virtual keyboards for data entry; apps can specify keyboard types or replace with custom input views/keyboards. [S87]

## Use / avoid
- **Use.** Choose a keyboard that matches the content type (e.g., numbers and punctuation for numeric data) and specify semantic meaning (text content type) so the system can provide an appropriate keyboard. [S87]
- **Use.** If creating a custom input view, make its benefit clear; it replaces the system keyboard while in the app. [S87]
- **Use.** Play the standard keyboard sound while people type in a custom input view. [S87]
- **Use.** Custom keyboard extensions are for systemwide input; provide an obvious way to switch keyboards and consider an in-app tutorial. [S87]
- **Use.** On iOS/iPadOS use the keyboard layout guide and place custom controls above the keyboard only when relevant; if using a standard toolbar it adopts Liquid Glass automatically. [S87]
- **Avoid.** Avoid duplicating system keyboard features (Emoji/Globe key, Dictation key). [S87]
- **Avoid.** Don't display help content inside the keyboard itself. [S87]
- **Avoid (iOS/iPadOS).** Avoid irrelevant custom controls above the keyboard; use the layout guide and standard padding. [S87]

## Variants
- System virtual keyboard types (numbers, URLs, email, etc.). [S87]
- Custom input view replacing the system keyboard inside the app. [S87]
- Custom keyboard app extension for systemwide use on iOS/iPadOS/tvOS (unavailable in secure text fields and phone number fields). [S87]
- Input accessory view with custom controls above the keyboard on iOS/iPadOS. [S87]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Virtual keyboard dimensions | use system keyboard (HIG publishes no fixed sizes); use the keyboard layout guide | — | S87 |
| Custom keyboard availability | unavailable when editing secure text fields and phone number fields | — | S87 |

## States
- While the virtual keyboard is onscreen, custom controls above it should stay relevant; custom keyboard extensions may show Globe/Emoji/Dictation keys automatically. [S87]

## Behavior
- Keyboard type/semantic content type adjusts keys and corrections; Globe key switches custom keyboards; custom input view replaces system keyboard in app; keyboard sound provides feedback. [S87]
- On iOS/iPadOS the keyboard layout guide keeps important interface visible while the keyboard is onscreen; custom controls above keyboard via input accessory view or toolbar. [S87]

## Platform notes
- **iOS, iPadOS.** Use the keyboard layout guide; place custom controls above keyboard thoughtfully (relevant to task, Liquid Glass or standard toolbar with automatic Liquid Glass). [S87]
- Also available on tvOS, visionOS, and watchOS; custom keyboards appear on iOS/iPadOS/tvOS. [S87]

## Sources
- [S87] Virtual keyboards — https://developer.apple.com/design/human-interface-guidelines/virtual-keyboards (checked 2026-12-22; latest change-log entry: June 9, 2025 | Added guidance for displaying custom controls above the keyboard, and updated to reflect virtual keyboard availability in watchOS.; page notice: 2025-06-09 Added guidance for displaying custom controls above the keyboard, and updated to reflect virtual keyboard availability in watchOS.)
