# Snippets

Compact views that appear when someone performs a task with Siri or an App Shortcut; shows a result or asks for confirmation. [S97]

## Use / avoid
- **Use.** Use snippets with an app intent to show a result; keep content short and legible with sufficient contrast in light and dark and consistent margins. [S97]
- **Use.** Keep custom views no taller than the 400-point maximum height; deep-link for more detail instead of expanding. [S97]
- **Use.** Use a descriptive primary button label for confirmation snippets (e.g., Order rather than OK/Proceed); default label is Continue. [S97]
- **Use.** Communicate purpose visually in the custom view; the system shows dialogue text by default, but prefer to omit it visually and put its information in the view. [S97]
- **Avoid.** Avoid content taller than the 400-point maximum height. [S97]
- **Avoid.** Avoid relying on dialogue text for visual purpose. [S97]
- **Avoid.** Avoid generic primary labels like OK or Proceed when a specific verb works. [S97]
- **Avoid.** Don't cram long detail into the snippet; deep-link to the app. [S97]

## Variants
- Confirmation snippet: dialogue, custom view, secondary Cancel and primary customizable button (default Continue). [S97]
- Result snippet: dialogue, custom view, single Done button; no further action required. [S97]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Custom view height | no taller than the maximum 400-point height | pt | S97 |
| Snippet width/dimensions | `[unverified]` HIG publishes no fixed width; use system component | — | S97 |

## States
- Confirmation state (may include options affecting result) and result state. [S97]

## Behavior
- Appears in response to a Siri/Spotlight/Shortcuts action; dialogue spoken by Siri sits above custom view; buttons appear below. [S97]
- Confirmation buttons confirm or cancel; result Done dismisses; system provides buttons under custom view. [S97]

## Platform notes
- **iOS, iPadOS.** Snippets are available on iOS/iPadOS/macOS; HIG lists no additional platform considerations. [S97]
- Also available on macOS. [S97]

## Sources
- [S97] Snippets — https://developer.apple.com/design/human-interface-guidelines/snippets (checked 2026-12-22; latest change-log entry: June 8, 2026 | New page.; page notice: 2026-06-08 New page.)
