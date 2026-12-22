# Column views

Lets people view and navigate a data hierarchy using a series of vertical columns (macOS browser view). [S44]

## Use / avoid
- **Use.** Consider using a column view when you have a deep data hierarchy in which people tend to navigate back and forth frequently between levels, and you don't need the sorting capabilities that a list or table provides. [S44]
- **Use.** Show the root level in the first column; consider showing information about the selected item when there are no nested items to display; let people resize columns. [S44]
- **Avoid.** Not supported on iOS/iPadOS; for hierarchical content on iPadOS or visionOS, consider a split view. [S44]

## Variants
- Series of vertical columns; parent items marked with a disclosure triangle; next column shows children. [S44]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Column view dimensions | use system component (HIG publishes no fixed sizes) | — | S44 |

## States
- Selected item determines next column; no other states enumerated. [S44]

## Behavior
- Selecting a parent displays children in next column; navigate back up to explore other branches; columns resizable. [S44]

## Platform notes
- **iOS, iPadOS.** Not available on iOS/iPadOS. For hierarchical content on iPadOS/visionOS, consider using a split view instead. [S44]
- macOS only. [S44]

## Sources
- [S44] Column views — https://developer.apple.com/design/human-interface-guidelines/column-views (checked 2026-12-22; no dated change-log entry on page)
