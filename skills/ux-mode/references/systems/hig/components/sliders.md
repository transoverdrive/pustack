# Sliders

A horizontal track with a thumb that people adjust between a minimum and maximum value; the track fills from minimum to the thumb. [S83]

## Use / avoid
- **Use.** Customize appearance if it adds value: track color, thumb image and tint, and left/right icons that illustrate the minimum and maximum values. [S83]
- **Use.** Use familiar directions: horizontal minimum leading / maximum trailing; vertical minimum bottom / maximum top. [S83]
- **Use.** Consider supplementing a slider with a corresponding text field and stepper; especially when a slider represents a wide range of values, people may appreciate seeing the exact value and having a text field to enter a specific value. [S83]
- **Avoid.** Don't use a slider to adjust audio volume on iOS/iPadOS; use a volume view instead. [S83]
- **Avoid.** Avoid reversing expected minimum/maximum directions. [S83]
- **Avoid.** Especially when a slider represents a wide range of values, people may appreciate a text field for entering a specific exact value rather than relying on the slider alone. [S83]

## Variants
- Horizontal or vertical sliders; optional left/right icons illustrating min/max meaning. [S83]
- Customizable track color, thumb image and tint color. [S83]
- Optional tick marks (macOS sliders can include tick marks; linear sliders may be shown with or without them, and circular slider tick marks appear as evenly spaced dots around the circumference). [S83]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Slider dimensions | use system component (HIG publishes no fixed dimensions) | — | S83 |

## States
- Value state: track fills between minimum and the thumb position. [S83]
- No disabled/focus states enumerated on this page; use system component. [S83]

## Behavior
- Thumb moves between min and max; filled track shows current value. [S83]
- Direction convention: min leading / max trailing horizontally; min bottom / max top vertically. [S83]
- Consider pairing a slider with a text field/stepper so people can enter exact values or increment in whole values. [S83]

## Platform notes
- **iOS, iPadOS.** Don't use a slider for audio volume; use the system volume view (includes volume-level slider and output device control). [S83]
- Available on iOS, iPadOS, macOS, visionOS, and watchOS. [S83]

## Sources
- [S83] Sliders — https://developer.apple.com/design/human-interface-guidelines/sliders (checked 2026-12-22; latest change-log entry: June 21, 2023 | Updated to include guidance for visionOS.; page notice: 2023-06-21 Updated to include guidance for visionOS.)
