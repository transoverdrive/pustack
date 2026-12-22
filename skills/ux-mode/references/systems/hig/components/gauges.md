# Gauges

Displays a specific numerical value within a range of values using a circular or linear path, optionally showing the range context. [S89]

## Use / avoid
- **Use.** Write succinct labels for the current value and both range endpoints, since VoiceOver reads visible labels. [S89]
- **Use.** Consider a gradient fill to communicate the gauge's purpose (e.g., red-to-blue temperature range). [S89]
- **Avoid.** Avoid omitting labels that describe the value and endpoints; not every style displays all labels, but VoiceOver relies on visible labels. [S89]

## Variants
- Circular or linear path; standard indicator or capacity-style fill. [S89]
- Accessory variant (resembling watchOS complications) for iOS Lock Screen widgets. [S89]
- macOS also has level indicators (capacity, rating, relevance). [S89]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Gauge dimensions | use system component (HIG publishes no fixed sizes) | — | S89 |

## States
- Standard style: indicator shows current value position; capacity style: fill stops at current value. [S89]

## Behavior
- Maps current value onto circular/linear path; labels describe value and endpoints; VoiceOver reads visible labels. [S89]

## Platform notes
- **iOS, iPadOS.** Accessory variant works well in iOS Lock Screen widgets and places echoing complications. [S89]
- No additional considerations for iOS, iPadOS, visionOS, or watchOS; macOS adds level indicators; not supported on tvOS. [S89]

## Sources
- [S89] Gauges — https://developer.apple.com/design/human-interface-guidelines/gauges (checked 2026-12-22; latest change-log entry: September 23, 2022 | New page.)
