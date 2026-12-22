# Labels

Static piece of text people can read (and often copy) but not edit. [S46]

## Use / avoid
- **Use.** Use a label for a small amount of uneditable text; use a text field for editable text and a text view for large or rich text. [S46]
- **Use.** Prefer system fonts; labels support Dynamic Type by default. [S46]
- **Use.** Use system label colors by importance: Label (primary), Secondary label (subheading/supplemental), Tertiary label (unavailable item/behavior), Quaternary label (watermark text). [S46]
- **Use.** Let people select useful label text such as error messages, locations, or IP addresses. [S46]
- **Avoid.** Don't use labels for editable text or large blocks; switch to a text field or text view. [S46]
- **Avoid.** Avoid style/font adjustments that reduce legibility; if you adjust the style of a label or use custom fonts, make sure the text remains legible. [S46]

## Variants
- SwiftUI defines two components for uneditable text: `Label` and `Text`. [S46]
- Four system label color levels: label, secondaryLabel, tertiaryLabel, quaternaryLabel. [S46]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Label dimensions | use system component (text wraps per system label behavior) | — | S46 |
| Type size | use built-in text styles / Dynamic Type (see foundations.md) | pt | S46 |
| Label colors | four semantic levels (Label, Secondary, Tertiary, Quaternary) | levels | S46 |

## States
- No component-specific states enumerated on the HIG Labels page (`[unverified]` for explicit state list); hierarchy is expressed through the four label colors and text styles. [S46]

## Behavior
- Labels are static and not editable; useful text can be selectable for copying. [S46]
- Labels do not respond to taps as controls; component-specific guidance (buttons, menus, lists) adds text recommendations. [S46]

## Platform notes
- **iOS, iPadOS.** No iOS/iPadOS-specific platform section beyond the shared label color table (label colors apply to iOS, iPadOS, tvOS, visionOS). [S46]
- Labels also exist on macOS, tvOS, visionOS, and watchOS; label color API names differ on macOS (`labelColor` etc.). [S46]

## Sources
- [S46] Labels — https://developer.apple.com/design/human-interface-guidelines/labels (checked 2026-12-22; latest change-log entry: June 5, 2023 | Updated guidance to reflect changes in watchOS 10.; page notice: 2023-06-05 Updated guidance to reflect changes in watchOS 10.)
