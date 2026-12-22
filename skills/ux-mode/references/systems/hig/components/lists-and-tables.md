# Lists and tables

Presents data in one or more columns of rows; lists express hierarchies and support selecting, adding, deleting, and reordering. [S47]

## Use / avoid
- **Use.** Prefer displaying text in a list or table. If items vary widely in size — or you need to display many images — consider using a collection instead. [S47]
- **Use.** Let people edit a table when it makes sense; in iOS and iPadOS people enter an edit mode before selecting table items. [S47]
- **Use.** Give appropriate selection feedback: persistently highlight the selected row for hierarchical navigation, or briefly highlight and show a checkmark for options. [S47]
- **Use.** Keep item text succinct; if each item consists of a large amount of text, consider alternatives to over-large rows, such as showing item titles and revealing details in a detail view. [S47]
- **Use.** Use descriptive column headings (nouns/noun phrases, title-style capitalization, no ending punctuation) in multicolumn tables. [S47]
- **Use.** Choose a list/table style that coordinates with the data: iOS/iPadOS grouped style uses headers, footers, and extra space to separate groups. [S47]
- **Use.** On iOS/iPadOS/visionOS use an info button only for more information about a row; use a disclosure indicator to drill into subviews. [S47]
- **Avoid (iOS/iPadOS/visionOS).** Avoid adding an index to a table whose trailing row ends already contain controls such as disclosure indicators. [S47]
- **Avoid.** Avoid over-large rows full of long text; move detail to another view. [S47]

## Variants
- Grouped style on iOS/iPadOS adds headers, footers, and space; platform-specific styles include watchOS elliptical and macOS bordered. [S47]
- Row content arrangements can use built-in row styles such as `UIListContentConfiguration` on iOS/iPadOS/tvOS. [S47]
- **iOS/iPadOS/visionOS.** Accessory controls: info button (detail disclosure button) for information; disclosure indicator for hierarchy navigation. [S47]
- **iOS/iPadOS/visionOS.** Trailing index of section letters for jumping to sections. [S47]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Row height | use system component (row styles and Dynamic Type determine height) | — | S47 |
| Table/list dimensions | use system component (HIG publishes no fixed iOS/iPadOS dimensions) | — | S47 |
| Separator style | system separator / opaque separator colors (see foundations.md) | — | S47 |

## States
- Selection: persistent highlight for navigation hierarchies; brief highlight plus checkmark for option lists. [S47]
- Edit mode on iOS/iPadOS: people must enter edit mode before selecting table items. [S47]
- Selection/editing states (add, delete, reorder) are provided by the system table/list component. [S47]

## Behavior
- Selecting a row either reveals a new view or toggles the item's state; feedback differs accordingly. [S47]
- Info button reveals more information only; disclosure indicator navigates to subviews. [S47]
- **iOS/iPadOS/visionOS.** Index letters let people jump to a section; don't combine an index with trailing controls like disclosure indicators. [S47]

## Platform notes
- **iOS, iPadOS.** Grouped style uses headers, footers, and additional space to separate groups; `UIListContentConfiguration` lays out row content, headers, and footers. [S47]
- **iOS, iPadOS.** Use edit mode for selecting table items; avoid combining a trailing index with trailing accessory controls. [S47]
- macOS defines a bordered style with alternating row backgrounds; watchOS has an elliptical style. [S47]
- visionOS shares the iOS/iPadOS info-button and index guidance. [S47]

## Sources
- [S47] Lists and tables — https://developer.apple.com/design/human-interface-guidelines/lists-and-tables (checked 2026-12-22; latest change-log entry: June 21, 2023 | Updated to include guidance for visionOS.; page notice: 2023-06-21 Updated to include guidance for visionOS.)
