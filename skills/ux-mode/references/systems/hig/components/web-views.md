# Web views

Loads and displays rich web content such as embedded HTML and websites directly within an app. [S41]

## Use / avoid
- **Use.** Support forward and back navigation when appropriate, with corresponding controls; this behavior isn't available by default. [S41]
- **Use.** Use a web view to let people briefly access a website without leaving the app context. [S41]
- **Avoid.** Don't use a web view to build a web browser; Safari is the primary way people browse the web. [S41]
- **Avoid.** Don't rely on default forward/back behavior without adding controls. [S41]

## Variants
- Displays embedded HTML or websites; e.g., Mail uses a web view for HTML message content. [S41]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Web view dimensions | use system component / layout (HIG publishes no fixed sizes) | — | S41 |

## States
- No HIG-enumerated states; back/forward availability handled by app-provided controls. [S41]

## Behavior
- If people are likely to visit multiple pages, enable forward/back navigation and provide controls. [S41]

## Platform notes
- **iOS, iPadOS.** No additional considerations for iOS/iPadOS beyond shared guidance. [S41]
- Available on iOS, iPadOS, macOS, and visionOS; not supported on tvOS or watchOS. [S41]

## Sources
- [S41] Web views — https://developer.apple.com/design/human-interface-guidelines/web-views (checked 2026-12-22; no dated change-log entry on page)
