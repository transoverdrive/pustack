# Digit entry views

Fills the entire screen and prompts people to enter a series of digits (e.g., PIN) using a digit-specific keyboard; tvOS only. [S79]

## Use / avoid
- **Use.** Use secure digit fields when asking for sensitive data. [S79]
- **Use.** Clearly state the purpose with a title and prompt that explain why digits are needed. [S79]
- **Avoid.** Not supported on iOS/iPadOS (tvOS only). [S79]

## Variants
- Digit entry view with optional title/prompt; secure or visible digit fields. [S79]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Digit entry view dimensions | use system component (fills entire screen; HIG publishes no fixed sizes) | — | S79 |

## States
- Secure state shows asterisks instead of entered digits. [S79]

## Behavior
- People enter digits using a digit-specific keyboard; optional title/prompt above digits. [S79]

## Platform notes
- **iOS, iPadOS.** Not available on iOS/iPadOS (tvOS only). [S79]
- tvOS only. [S79]

## Sources
- [S79] Digit entry views — https://developer.apple.com/design/human-interface-guidelines/digit-entry-views (checked 2026-12-22; no dated change-log entry on page)
