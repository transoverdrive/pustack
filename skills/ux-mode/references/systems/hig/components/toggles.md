# Toggles

Lets people choose between a pair of opposing states (such as on and off) using a different appearance for each state. [S86]

## Use / avoid
- **Use.** Use a toggle for two opposing values that affect the state of content or a view; use another component for lists of items. [S86]
- **Use.** Clearly identify the setting, view, or content the toggle affects. [S86]
- **Use.** Make the visual difference between states obvious (color fill, background shape, checkmark or dot), not color alone. [S86]
- **Use.** On iOS/iPadOS, use the switch toggle style only in a list row; the row content provides the context, so no label is needed. [S86]
- **Use.** Change the switch's default green only if necessary (for example to the app accent color) and keep enough contrast against the off appearance. [S86]
- **Use.** Outside a list on iOS/iPadOS, use a button that behaves like a toggle (e.g., a filter button with a highlight when active). [S86]
- **Avoid.** Don't use a toggle for choosing from a list of items; use a pop-up button or picker. [S86]
- **Avoid.** Avoid relying solely on colors to communicate on/off state. [S86]
- **Avoid.** Don't use a switch outside a list row on iOS/iPadOS. [S86]
- **Avoid (iOS/iPadOS).** Avoid supplying a label that explains a toggle-button's purpose; the icon and state appearance should communicate it. [S86]

## Variants
- Switch style (on/off) available on iOS/iPadOS and other platforms. [S86]
- macOS adds checkbox (on/off/mixed) and radio buttons (selected/deselected/mixed; groups of two to five; if you need more than about five options, consider using a component like a pop-up button instead). [S86]
- If you use a button that behaves like a toggle, you generally use an interface icon that communicates its purpose, and you update its appearance—typically by changing the background—based on the current state. [S86]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Toggle dimensions | use system component (HIG publishes no fixed dimensions) | — | S86 |
| iOS/iPadOS switch placement | in a list row only | — | S86 |
| Radio button group (macOS) | typically two to five; more than about five → consider pop-up button | buttons | S86 |

## States
- On/off states with different appearance; avoid color-only differences. [S86]
- macOS checkbox: on, off, mixed; radio button: selected (filled circle), deselected (empty circle), rarely mixed. [S86]
- Toggle-button state: updated appearance/background (e.g., blue highlight when active). [S86]

## Behavior
- A toggle manages the state of a setting, view, or content; for other actions such as choosing from a list, use a different component (for example a pop-up button). [S86]
- iOS/iPadOS switch sits in a list row; outside lists, a button-style toggle changes its background to show state. [S86]
- macOS checkboxes align and indent to show dependent settings; radio buttons present mutually exclusive options. [S86]

## Platform notes
- **iOS, iPadOS.** Switch style only in a list row, with no separate label; default green unless an accent color is needed with sufficient contrast. [S86]
- **iOS, iPadOS.** Outside a list use a button that behaves like a toggle, not a switch; avoid a purpose-explaining label. [S86]
- macOS supports switches, checkboxes (on/off/mixed), and radio buttons; in general, don't replace a checkbox with a switch if already using checkboxes. [S86]
- tvOS, visionOS, watchOS also support toggles (switch style); see page for platform specifics. [S86]

## Sources
- [S86] Toggles — https://developer.apple.com/design/human-interface-guidelines/toggles (checked 2026-12-22; latest change-log entry: March 29, 2024 | Enhanced guidance for using switches in macOS apps, clarified when a checkbox has a title, and added artwork for radio buttons.; page notice: 2024-03-29 Enhanced guidance for using switches in macOS apps, clarified when a checkbox has a title, and added artwork for radio buttons.)
