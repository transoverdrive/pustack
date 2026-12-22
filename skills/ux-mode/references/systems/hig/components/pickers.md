# Pickers

Displays one or more scrollable lists of distinct values that people choose from, including date and time pickers. [S81]

## Use / avoid
- **Use.** Use a picker for medium-to-long lists; if you need to display a fairly short list of choices, consider using a pull-down button instead of a picker; use a list or table for very large item sets. [S81]
- **Use.** Use predictable, logically ordered values so people can anticipate hidden values (for example, an alphabetized country list). [S81]
- **Use.** Show pickers in context, below or near the field being edited; a picker typically appears at the bottom of a window or in a popover. [S81]
- **Use.** For date pickers, consider coarser minute intervals that divide evenly into 60 (for example quarter-hour). [S81]
- **Use.** On iOS/iPadOS, choose a date picker style (compact, inline, wheels, automatic) and mode (date, time, date and time, countdown timer). [S81]
- **Avoid.** Avoid switching to another view just to show a picker. [S81]
- **Avoid.** Countdown timer mode is not available in the inline or compact date picker styles. [S81]

## Variants
- System picker styles with different appearances and value types; exact values/order depend on device language. [S81]
- iOS/iPadOS date picker styles: Compact (editable date/time content in a modal view), Inline (wheels for time; calendar for dates/times), Wheels (scrolling wheels, keyboard entry supported), Automatic (system-determined). [S81]
- iOS/iPadOS date picker modes: Date, Time, Date and time, Countdown timer. [S81]
- iOS/iPadOS date/time values and order depend on device location/language. [S81]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Picker dimensions | use system component (HIG publishes no fixed dimensions) | — | S81 |
| Date picker minute interval | default 60 values (0 to 59); optional interval must divide evenly into 60 (e.g., quarter-hour: 0, 15, 30, 45) | values | S81 |
| Countdown timer range | up to 23 hours and 59 minutes; not available in inline or compact styles | — | S81 |

## States
- Picker shows a current selection; no selection triggers, invalid selection, or open state are not enumerated by HIG beyond the style notes. [S81]
- **iOS/iPadOS.** Wheels support data entry through built-in or external keyboards. [S81]

## Behavior
- A picker typically appears at the bottom of a window or in a popover, below or near the field being edited. [S81]
- **iOS/iPadOS.** Date picker compact style opens editable content in a modal view; inline shows wheels or a calendar view. [S81]
- Values scroll in a list; order is locale-dependent. [S81]

## Platform notes
- **iOS, iPadOS.** Date picker styles and modes as listed above; exact values and order depend on device location. [S81]
- Pickers also exist on macOS, tvOS, visionOS, and watchOS with platform-specific styles. [S81]

## Sources
- [S81] Pickers — https://developer.apple.com/design/human-interface-guidelines/pickers (checked 2026-12-22; latest change-log entry: June 5, 2023 | Updated guidance for using pickers in watchOS.; page notice: 2023-06-05 Updated guidance for using pickers in watchOS.)
