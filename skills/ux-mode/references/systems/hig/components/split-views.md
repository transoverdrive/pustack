# Split views

Manages presentation of multiple adjacent panes of content (tables, collections, images, custom views), often for navigating hierarchy. [S50]

## Use / avoid
- **Use.** Typically, use a split view to show multiple levels of hierarchy at once; selecting in primary pane displays content in secondary pane (optional tertiary). [S50]
- **Use.** Persistently highlight the current selection in each pane that leads to the detail view. [S50]
- **Use.** Consider letting people drag and drop content between panes. [S50]
- **Use.** On iOS, prefer using a split view in a regular (not compact) environment. [S50]
- **Use.** On iPadOS, support two vertical panes (e.g., Mail) or three vertical panes (e.g., Keynote) and account for narrow, compact, and intermediate window widths. [S50]
- **Avoid.** Prefer using a split view in a regular — not compact — environment; in a compact environment multiple panes are difficult to display without wrapping or truncating content, making it less legible and harder to use. [S50]
- **Avoid.** Avoid losing the selection highlight; it clarifies pane relationships. [S50]

## Variants
- Two-pane or three-pane layouts (sidebar + secondary + tertiary). [S50]
- NavigationSplitView / UISplitViewController on iPadOS; split views also on macOS/tvOS/visionOS/watchOS. [S50]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Split view dimensions/pane widths | use system component (HIG publishes no fixed dimensions); on iPadOS support narrow, compact, and intermediate widths | — | S50 |
| iPadOS panes | two or three vertical panes | panes | S50 |

## States
- Persistent selection highlight in each pane that leads to the detail view. [S50]

## Behavior
- Selecting an item in a primary pane displays its contents in the secondary pane; tertiary pane shows additional content. [S50]
- Drag and drop between panes moves content across hierarchy levels. [S50]

## Platform notes
- **iOS, iPadOS.** Prefer a split view in a regular environment; in compact environments (e.g., iPhone portrait) multiple panes wrap/truncate and become hard to use. [S50]
- iPadOS supports two or three vertical panes and fluid window resizing; macOS/tvOS/visionOS/watchOS also support split views. [S50]

## Sources
- [S50] Split views — https://developer.apple.com/design/human-interface-guidelines/split-views (checked 2026-12-22; latest change-log entry: June 9, 2025 | Added iOS and iPadOS platform considerations.; page notice: 2025-06-09 Added iOS and iPadOS platform considerations.)
- [S66] Sidebars — https://developer.apple.com/design/human-interface-guidelines/sidebars (checked 2026-12-22; latest change-log entry: June 8, 2026 | Updated guidance for sidebar icon colors, and clarified guidance for the adaptable sidebar style.; page notice: 2026-06-08 Updated guidance for sidebar icon colors, and clarified guidance for the adaptable sidebar style.)
