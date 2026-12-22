# Charts

Organizes data in a chart to communicate information with clarity and visual appeal. [S38]

## Use / avoid
- **Use.** Choose the mark type by the information to convey: bar for comparing categories or parts of a whole, line for change over time/trends, point for individual values, outliers, and clusters. [S38]
- **Use.** Consider combining mark types when it adds clarity (e.g., points on a line). [S38]
- **Use.** Consider a fixed axis range when specific min/max values are meaningful for all possible data values; consider a dynamic range when values can vary widely and you want the marks to fill the plot area. [S38]
- **Use.** Prefer familiar sequences of values in the tick and grid-line labels for an axis, and tailor grid-line density and label weight to the chart's use. [S38]
- **Use.** Write descriptive titles, subtitles, and summaries that explain the chart's purpose and main message before people inspect details. [S38]
- **Use.** Keep a consistent visual hierarchy: typically, the data itself should be most prominent, while axes and descriptions provide context without competing. [S38]
- **Use.** In compact environments, maximize plot width; keep vertical axis labels short; consider putting units in the title and longer labels inside the plot area if nothing important is obscured. [S38]
- **Use.** Make charts accessible: labels per mark/group as appropriate, Audio Graphs, large hit targets (if marks are too small, consider making the whole plot area the target), keyboard/Switch Control navigation, and alternative cues for changes. [S38]
- **Use.** Don't rely on color alone; combine with shapes/patterns and add separators between contiguous areas of color. [S38]
- **Use.** Align the chart's leading edge with surrounding interface elements where it improves alignment. [S38]
- **Avoid.** Avoid requiring interaction to reveal critical information. [S38]
- **Avoid.** Too many grid lines can be visually overwhelming, distracting people from the data; too few can make it difficult to estimate a mark's value. [S38]
- **Avoid.** Avoid subjective terms and ambiguous abbreviations in accessibility labels; describe what data represents, not its color. [S38]
- **Avoid.** Don't animate changes without non-motion cues for VoiceOver and Reduce Motion users. [S38]

## Variants
- Mark types: bar, line, point, and others supported by Swift Charts. [S38]
- Axis ranges: fixed or dynamic. [S38]
- Interactive charts: scrub indicator/selection to reveal values; Audio Graphs for VoiceOver; chart summaries. [S38]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Chart dimensions | use system component / layout constraints (HIG publishes no fixed sizes) | — | S38 |
| Grid line density | tailor to chart context; HIG gives no number | — | S38 |
| Hit target | if marks are too small, consider expanding hit target to entire plot area for scrubbing | — | S38 |

## States
- Interactive state: if marks are too small to target, consider expanding the hit target to the entire plot area, letting people scrub across the area to reveal values. [S38]
- Change state: animate mark/axis changes and highlight them in accessibility. [S38]

## Behavior
- Interactive charts let people inspect data by scrubbing/selecting; keyboard and Switch Control navigation can follow a logical path or subsets. [S38]
- Animating mark or axis changes can help people notice them, but also highlight changes in other ways for VoiceOver users and people who turn off animations. [S38]
- VoiceOver/Audio Graphs read chart context, summary, and mark accessibility labels; axis/tick labels are hidden from assistive technologies. [S38]

## Platform notes
- **iOS, iPadOS.** No iOS/iPadOS-specific platform guidance beyond shared guidance (HIG: no additional considerations for iOS, iPadOS, macOS, tvOS, visionOS). [S38]
- watchOS: in general, avoid requiring complex chart interactions; prefer at-a-glance information. [S38]

## Sources
- [S38] Charts — https://developer.apple.com/design/human-interface-guidelines/charts (checked 2026-12-22; latest change-log entry: September 23, 2022 | New page.)
