# App Shortcuts

Gives people access to an app's key functions or content throughout the system (Siri, Spotlight, Shortcuts app, Action button, Apple Pencil squeeze). [S92]

## Use / avoid
- **Use.** Offer App Shortcuts for the app's most common and important tasks; simple tasks that stay in context work best. [S92]
- **Use.** Each app can include up to 10 App Shortcuts; begin with the most generally useful ones first. [S92]
- **Use.** Allow a single optional parameter when useful, with predictable familiar values; ask for clarification when optional information is missing. [S92]
- **Use.** Keep voice interactions simple; if a phrase is hard to say aloud, simplify it or ask for details in a follow-up. [S92]
- **Use.** Consider showing occasional tips in your app when people perform common actions to let them know an App Shortcut exists. [S92]
- **Use.** Use brief, memorable activation phrases that include the app name; use title case for App Shortcuts/Shortcuts (plural) and lowercase for individual shortcuts. [S92]
- **Use.** On iOS/iPadOS, order shortcuts by importance; the system later prioritizes frequently used shortcuts in Spotlight and the Shortcuts app. [S92]
- **Avoid.** Avoid complex voice phrases or multiple required parameters; ask for missing information in a follow-up step. [S92]
- **Avoid.** Don't exceed 10 App Shortcuts per app. [S92]
- **Avoid.** Don't use wrong casing for Shortcuts/App Shortcuts. [S92]

## Variants
- App Shortcut with one or more actions; optional single parameter; app schemas as an alternative for common domains. [S92]
- Surfaces: Siri, Spotlight, Shortcuts app, Action button, Apple Pencil squeeze; icon symbol or preview image. [S92]
- Custom shortcuts people build in Shortcuts app from app intents. [S92]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| App Shortcut dimensions | use system component (HIG publishes no fixed sizes) | — | S92 |
| App Shortcuts per app | up to 10 | shortcuts | S92 |
| Optional parameters | a single optional value/parameter | parameters | S92 |

## States
- Available immediately after installation; system reorders by usage once people start using them. [S92]
- Spotlight presentation: Top Hit area or Shortcuts area with symbol/preview image. [S92]

## Behavior
- Invoked via Siri phrase, Spotlight, Shortcuts app, Action button, or Apple Pencil squeeze; missing optional info may trigger clarification. [S92]
- System updates priority based on usage. [S92]

## Platform notes
- **iOS, iPadOS.** Appear in Spotlight Top Hit or Shortcuts area with an SF Symbol or preview image; order initially by importance then usage. [S92]
- Also available on visionOS and watchOS; Action button on iPhone/Apple Watch and Pencil squeeze mentioned. [S92]

## Sources
- [S92] App Shortcuts — https://developer.apple.com/design/human-interface-guidelines/app-shortcuts (checked 2026-12-22; latest change-log entry: June 8, 2026 | Added guidance for adopting app schemas.; page notice: 2026-06-08 Added guidance for adopting app schemas.)
