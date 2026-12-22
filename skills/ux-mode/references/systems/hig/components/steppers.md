# Steppers

A two-segment control people use to increase or decrease an incremental value; it sits next to a field that displays the value. [S84]

## Use / avoid
- **Use.** Place a stepper next to the field that displays its current value, because the stepper itself displays no value. [S84]
- **Use.** Make the value affected by the stepper obvious. [S84]
- **Use.** Consider pairing a stepper with a text field when large value changes are likely. [S84]
- **Avoid.** For large, widely varying values, people appreciate the option to use a text field to enter specific values. [S84]
- **Avoid.** Don't leave ambiguous which value the stepper changes (it shows no value itself). [S84]

## Variants
- Two-segment increment/decrement control; no value display. [S84]
- Platform-specific appearances on iOS/iPadOS/macOS/visionOS. [S84]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Stepper dimensions | use system component (HIG publishes no fixed dimensions) | — | S84 |

## States
- States: `[unverified]` — HIG page does not list interaction states; stepper increments/decrements an incremental value and relies on the adjacent field that displays it. [S84]

## Behavior
- Tapping the two segments increases or decreases an incremental value; works well for small changes requiring a few taps. [S84]
- Consider pairing a stepper with a text field for large jumps or exact values. [S84]

## Platform notes
- **iOS, iPadOS.** No iOS/iPadOS-specific guidance beyond the shared behavior and layout. [S84]
- Available on iOS, iPadOS, macOS, and visionOS; not supported on tvOS or watchOS. [S84]

## Sources
- [S84] Steppers — https://developer.apple.com/design/human-interface-guidelines/steppers (checked 2026-12-22; no dated change-log entry on page)
