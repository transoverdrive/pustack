# Segmented controls

A linear set of two or more segments, each functioning as a button; people choose a related option or trigger a related action. [S82]

## Use / avoid
- **Use.** Use a segmented control for closely related choices that affect an object, state, or view, when grouping or showing selection state matters. [S82]
- **Use.** Keep control types consistent within one control: don't mix action segments with selection-state segments. [S82]
- **Use.** Limit segments: aim for no more than about five to seven segments in a wide interface and no more than about five on iPhone. [S82]
- **Use.** In general, keep segment size consistent; when all segments have equal width, a segmented control feels balanced, and it's best to keep icon and title widths consistent too. [S82]
- **Use.** Prefer either text or images in a single control, not a mix. [S82]
- **Use.** Use nouns or noun phrases with title-style capitalization for segment labels; a control with text labels needs no introductory text. [S82]
- **Use.** On iOS/iPadOS, consider a segmented control to switch between closely related subviews (e.g., New Event: event vs reminder). [S82]
- **Avoid.** Avoid mixing selection state and actions in one control. [S82]
- **Avoid.** Prefer either text or images in a single control, not a mix; limit the number of segments; to the extent possible, keep icon and title widths consistent. [S82]
- **Avoid (iOS/iPadOS).** Don't use a segmented control for completely separate sections; use a tab bar. [S82]

## Variants
- Single-choice selection (all platforms); multiple-choice on macOS; momentary action segments show no selection state. [S82]
- Segments can contain text or images; optional text labels beneath them or the control. [S82]
- iOS/iPadOS commonly used to switch related subviews; macOS can select multiple segments; momentary segments perform actions without showing a selection state. [S82]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Segmented control dimensions | use system component (HIG publishes no fixed dimensions) | — | S82 |
| Segments (wide interface) | no more than about five to seven segments | segments | S82 |
| Segments (iPhone) | no more than about five segments | segments | S82 |
| Segment widths | in general, usually equal; to the extent possible keep icon and title widths consistent | — | S82 |

## States
- Selected segment (single choice) or multiple selected segments (macOS); momentary action state without selection. [S82]
- No disabled/focus states enumerated on this page; use system component. [S82]

## Behavior
- Each segment functions as a button; tapping selects the related option, state, or subview. [S82]
- Segmented controls preserve grouping regardless of view size or placement. [S82]
- Momentary variants perform actions without showing selection state. [S82]

## Platform notes
- **iOS, iPadOS.** Use to switch between closely related subviews; for separate app sections use a tab bar. [S82]
- macOS supports single or multiple selection; momentary (action) segmented controls perform actions without showing a selection state. [S82]

## Sources
- [S82] Segmented controls — https://developer.apple.com/design/human-interface-guidelines/segmented-controls (checked 2026-12-22; latest change-log entry: June 21, 2023 | Updated to include guidance for visionOS.; page notice: 2023-06-21 Updated to include guidance for visionOS.)
