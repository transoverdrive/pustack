# Activity views

An activity view (share sheet) presents tasks people can perform in the current context, such as sharing, copying, and printing. [S52]

## Use / avoid
- **Use.** Avoid creating duplicate versions of common actions already in the activity view; give app-specific variants a distinct title. [S52]
- **Use.** Consider using a symbol for custom activities; if you need a custom interface icon, center it in an area measuring about 70x70 pixels. [S52]
- **Use.** Write a succinct, descriptive title for each custom action; prefer a single verb or brief verb phrase; omit company/product names in action titles. [S52]
- **Use.** Exclude activities that are not appropriate for the current context. [S52]
- **Use.** Use the Share button (Action button) to display an activity view. [S52]
- **Use.** Streamline share/action extensions so tasks take just a few steps. [S52]
- **Use.** Use the main app to show progress for lengthy extension operations. [S52]
- **Avoid.** Avoid duplicate Print or similar actions. [S52]
- **Avoid.** Avoid placing a modal view above a share/action extension; an alert is an exception. [S52]
- **Avoid.** Don't notify people just because a background task completes; use a notification only for a problem. [S52]
- **Avoid.** Avoid including company/product name in an action title (share activity titles are typically a company name shown below icons). [S52]

## Variants
- Appears as a sheet or popover depending on device and orientation. [S52]
- App-specific activities appear before system-wide actions by default. [S52]
- Share extensions and action extensions appear in the share sheet on iOS/iPadOS. [S52]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Activity view dimensions | use system component (HIG publishes no fixed dimensions) | — | S52 |
| Custom activity interface icon | center in an area measuring about 70x70 pixels | px | S52 |

## States
- Activities can be excluded per context; people can edit the list of actions. [S52]
- Activity view dismisses immediately after the task completes in an extension. [S52]

## Behavior
- People typically reveal a share sheet by choosing an Action/Share button while viewing a page or after selecting an item. [S52]
- Appears as sheet or popover depending on device/orientation. [S52]
- Share/action extension stays modal by default; alert may appear above. [S52]

## Platform notes
- **iOS, iPadOS.** Share and action extensions are displayed in the share sheet when people choose an Action button. [S52]
- visionOS supported; macOS doesn't provide an activity view, though share/action app extensions can be used on Mac. [S52]

## Sources
- [S52] Activity views — https://developer.apple.com/design/human-interface-guidelines/activity-views (checked 2026-12-22; no dated change-log entry on page)
