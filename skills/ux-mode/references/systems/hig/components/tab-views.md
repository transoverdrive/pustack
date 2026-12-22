# Tab views

Presents multiple mutually exclusive panes of content in the same area, switched via a tabbed control; macOS and watchOS only. [S51]

## Use / avoid
- **Use.** Use a tab view for closely related areas of content; keep controls within a pane affecting only that pane. [S51]
- **Use.** Provide a label for each tab (in general a noun/noun phrase; a verb phrase may fit some contexts), title-style capitalization. [S51]
- **Avoid.** Avoid using a pop-up button to switch tabs, though it can be a reasonable alternative when there are too many panes to show as tabs. [S51]
- **Avoid.** Avoid more than six tabs in a tab view; consider another structure for six or more. [S51]
- **Avoid.** Not supported on iOS/iPadOS. [S51]

## Variants
- Mutually exclusive panes; tabbed control; watchOS guidance included; macOS pane grouping: `[unverified]` — not stated in the checked HIG text. [S51]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Tab view dimensions | use system component (HIG publishes no fixed sizes) | — | S51 |
| Tab count guidance | avoid providing more than six tabs (HIG best practice, not a stated hard limit) | tabs | S51 |

## States
- Selected tab shows its pane; panes are mutually exclusive and self-contained. [S51]

## Behavior
- Click/tap a tab switches the visible pane; each pane's controls affect only its content. [S51]

## Platform notes
- **iOS, iPadOS.** Not available on iOS/iPadOS. [Project-side note, not stated on this HIG page: tab bars cover top-level navigation on iOS/iPadOS.] [S51]
- macOS and watchOS only; watchOS guidance added 2023. [S51]

## Sources
- [S51] Tab views — https://developer.apple.com/design/human-interface-guidelines/tab-views (checked 2026-12-22; latest change-log entry: June 5, 2023 | Added guidance for using tab views in watchOS.; page notice: 2023-06-05 Added guidance for using tab views in watchOS.)
