# Text fields

A rectangular area in which people enter or edit small, specific pieces of text. [S85]

## Use / avoid
- **Use.** Use a text field for a small amount of information (name, email); use a text view for larger text. [S85]
- **Use.** Show a hint (placeholder) such as Email or Password; because placeholder text disappears when typing starts, it can also be useful to include a separate label describing the field. [S85]
- **Use.** Use secure text fields for sensitive data such as passwords. [S85]
- **Use.** To the extent possible, match the field size to the amount of anticipated text and evenly space multiple fields; stack multiple text fields vertically when possible, and use consistent widths. [S85]
- **Use.** Ensure tabbing between fields moves focus in a logical sequence. [S85]
- **Use.** Validate when it makes sense: email when people leave the field, username/password before they leave the field. [S85]
- **Use.** Use a number formatter for numeric data; it configures numeric input and formatting, which varies by locale. [S85]
- **Use.** Show the keyboard type appropriate for the content on iOS/iPadOS/tvOS/visionOS. [S85]
- **Use.** On iOS/iPadOS, show a Clear button at the trailing end to erase input; in general, use the leading end to indicate purpose and the trailing end to offer additional features. [S85]
- **Avoid.** Avoid relying on placeholder text alone; it disappears on input. [S85]

## Variants
- Secure text field for private data. [S85]
- Line-break behaviors: clip by default, or wrap at character/word level, or truncate at beginning/middle/end with an ellipsis. [S85]
- iOS/iPadOS trailing Clear button; custom leading images and trailing system buttons such as Bookmarks. [S85]
- Keyboard types matched to content (numbers, URLs, email, etc.). [S85]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Text field dimensions | use system component (HIG publishes no fixed dimensions) | — | S85 |
| Default line behavior | clip text beyond bounds; wrap or truncate with ellipsis optionally | — | S85 |
| Field spacing | evenly spaced; stack vertically when possible with consistent widths | — | S85 |

## States
- Empty state shows placeholder text; placeholder disappears when typing. [S85]
- Validation state: show errors right next to the field and tell people how to enter the data correctly. [S17]

## Behavior
- Tabbing between multiple fields moves focus in a logical sequence; the system attempts this automatically. [S85]
- Clear button clears the field in one tap on iOS/iPadOS. [S85]
- Consider using an expansion tooltip to show the full version of clipped or truncated text; it appears when someone places the pointer over the field. [S85]

## Platform notes
- **iOS, iPadOS.** Show a Clear button at the trailing end when helpful. [S85]
- **Use.** In general, use leading images to indicate the field's purpose and trailing buttons for additional features. [S85]
- **iOS, iPadOS.** Show the keyboard type that matches the content. [S85]
- tvOS/watchOS: minimize text input and consider gathering information more efficiently, such as with buttons. [S85]

## Sources
- [S85] Text fields — https://developer.apple.com/design/human-interface-guidelines/text-fields (checked 2026-12-22; latest change-log entry: June 5, 2023 | Updated guidance to reflect changes in watchOS 10.; page notice: 2023-06-05 Updated guidance to reflect changes in watchOS 10.)
- [S17] Writing — https://developer.apple.com/design/human-interface-guidelines/writing (checked 2026-12-22; latest change-log entry: December 16, 2025 | Clarified guidance on language patterns, and added guidance for possessive pronouns.; page notice: 2025-12-16 Clarified guidance on language patterns, and added guidance for possessive pronouns.)
