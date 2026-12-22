# Token fields

A text field that converts text into tokens people can select and manipulate (macOS); e.g., Mail recipient tokens. [S68]

## Use / avoid
- **Use.** Add value with a context menu on tokens (information/editing options). [S68]
- **Use.** Consider providing additional ways to convert text into tokens besides the comma default (e.g., Return). [S68]
- **Use.** Consider customizing the delay before suggested tokens appear (suggestions appear immediately by default). [S68]
- **Avoid.** Not supported on iOS/iPadOS (macOS only); tokens can represent search terms in some situations (see Search fields). [S68]

## Variants
- Tokens can be selected, reordered by drag, moved between fields, and have contextual menus. [S68]
- Optional suggestion list as people type; selecting a suggestion inserts it as a token. [S68]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Token field dimensions | use system component (HIG publishes no fixed sizes) | — | S68 |

## States
- Typed text converts to token on comma by default; tokens selected/manipulated as single items. [S68]

## Behavior
- Text converts to token on comma (or additional shortcuts like Return); suggestions inserted as tokens; tokens draggable and context-menu enabled. [S68]

## Platform notes
- **iOS, iPadOS.** Not available on iOS/iPadOS (macOS only); tokens can represent search terms in some situations (see Search fields). [S68]
- macOS only; tokens can also represent search terms in some situations (see Search fields). [S68]

## Sources
- [S68] Token fields — https://developer.apple.com/design/human-interface-guidelines/token-fields (checked 2026-12-22; no dated change-log entry on page)
