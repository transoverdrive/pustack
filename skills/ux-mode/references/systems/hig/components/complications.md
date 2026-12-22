# Complications

Displays timely, relevant information on the watch face, where people can view it each time they raise their wrist; watchOS only. [S93]

## Use / avoid
- **Use.** Identify essential, dynamic content people want at a glance; a static complication is less useful. [S93]
- **Use.** Prefer WidgetKit for watchOS 9 and later; use recommended layouts per family. [S93]
- **Avoid.** Not supported on iOS/iPadOS (watchOS only). [S93]

## Variants
- Families such as circular and inline; legacy templates for earlier watchOS. [S93]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Complication dimensions | watch-face-slot family sizes (see HIG complication specifications; not iOS/iPadOS) | — | S93 |

## States
- Timely/dynamic content; in tinted mode the system applies a solid color to text, gauges, and images, and desaturates full-color images unless you provide tinted versions of them. Avoid using color as the only way to communicate important information; people should get the same information in tinted mode. [S93]

## Behavior
- Shown on the watch face; tapping can launch app; updating data is more valuable than launch behavior. [S93]

## Platform notes
- **iOS, iPadOS.** Not available on iOS/iPadOS (watchOS only). [S93]
- watchOS only; prefer WidgetKit for watchOS 9 and later. [S93]

## Sources
- [S93] Complications — https://developer.apple.com/design/human-interface-guidelines/complications (checked 2026-12-22; latest change-log entry: October 24, 2023 | Replaced links to deprecated ClockKit documentation with links to WidgetKit documentation.; page notice: 2023-10-24 Replaced links to deprecated ClockKit documentation with links to WidgetKit documentation.)
