# Home Screen quick actions

Give people a way to perform app-specific actions from the Home Screen by touching and holding an app icon. [S57]

## Use / avoid
- **Use.** Create quick actions for compelling, high-value tasks; people tend to expect at least one useful quick action, and you can provide a total of four. [S57]
- **Use.** Provide a succinct title that instantly communicates the result; add a subtitle only if it adds context. [S57]
- **Use.** Provide a familiar interface icon for each quick action; prefer using SF Symbols to represent actions, and if you design your own interface icon, use the Quick Action Icon Template. [S57]
- **Use.** Keep title and subtitle short, localized, and free of extraneous information; titles/subtitles always left-aligned in LTR languages. [S57]
- **Avoid.** Avoid unpredictable changes to dynamic quick actions; update them in ways people can predict. [S57]
- **Avoid.** Don't use emoji in place of a symbol or interface icon. [S57]
- **Avoid.** Don't include app name or extraneous information or long text that truncates. [S57]

## Variants
- Each quick action includes a title, an interface icon on the left or right depending on app position, and optional subtitle. [S57]
- Dynamic quick actions can update based on location, recent activity, time of day, or settings. [S57]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Quick action dimensions | use system component (HIG publishes no fixed sizes) | — | S57 |
| Total quick actions | up to four | actions | S57 |

## States
- Dynamic state updates when new information is available; changes must stay predictable. [S57]

## Behavior
- Touch and hold app icon (or press with increased pressure on 3D Touch) reveals the quick action menu; selecting performs the action. [S57]
- Menu also lists system items for removing the app and editing the Home Screen. [S57]

## Platform notes
- **iOS, iPadOS.** Available on iOS and iPadOS; touch and hold an app icon on the Home Screen. [S57]

## Sources
- [S57] Home Screen quick actions — https://developer.apple.com/design/human-interface-guidelines/home-screen-quick-actions (checked 2026-12-22; no dated change-log entry on page)
