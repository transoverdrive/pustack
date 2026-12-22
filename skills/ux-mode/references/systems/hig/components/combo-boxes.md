# Combo boxes

Combines a text field with a pull-down button in a single control (macOS); people can enter a custom value or choose a predefined one. [S78]

## Use / avoid
- **Use.** Populate the field with a meaningful default value from the list. [S78]
- **Use.** Generally, use an introductory label with title-style capitalization that ends with a colon. [S78]
- **Use.** Provide relevant choices while allowing custom values. [S78]
- **Use.** Ensure list items aren't wider than the text field to avoid truncation. [S78]
- **Avoid.** Not supported on iOS/iPadOS (macOS only). [S78]

## Variants
- Editable combo box with dropdown list; custom typed value is not added to the list. [S78]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Combo box dimensions | use system component (HIG publishes no fixed sizes) | — | S78 |

## States
- Closed shows default/typed value; open shows predefined list; custom value not added to list. [S78]

## Behavior
- Type a custom value or click the button to choose from list; selected item fills field. [S78]

## Platform notes
- **iOS, iPadOS.** Not available on iOS/iPadOS (macOS only). [S78]
- macOS only. [S78]

## Sources
- [S78] Combo boxes — https://developer.apple.com/design/human-interface-guidelines/combo-boxes (checked 2026-12-22; no dated change-log entry on page)
