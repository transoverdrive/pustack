# Status bars

Appears along the upper edge of the screen and displays device state such as time, carrier, and battery level (iOS, iPadOS). [S98]

## Use / avoid
- **Use.** Keep the status bar readable by obscuring content under it; prefer a scroll edge effect to place a blurred view behind the status bar. [S98]
- **Use.** Consider temporarily hiding the status bar when displaying full-screen media. [S98]
- **Use.** Let people redisplay a hidden status bar with a simple, discoverable gesture (e.g., single tap in Photos). [S98]
- **Avoid.** Don't imply content behind the status bar is interactive; people may try to interact with it and fail. [S98]
- **Avoid.** Avoid permanently hiding the status bar. [S98]
- **Avoid.** Avoid letting content behind the transparent status bar become unreadable. [S98]

## Variants
- Default transparent background; temporary hidden state for full-screen media. [S98]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Status bar dimensions | [unverified] HIG publishes no fixed height; system status bar occupies top edge | — | S98 |
| iPadOS menu bar relationship | menu bar occupies the same vertical space as the status bar at the top edge when visible | — | S62 |

## States
- Visible (default transparent background) or temporarily hidden during full-screen media. [S98]

## Behavior
- Hidden status bar returns with a simple gesture such as a single tap in the Photos app. [S98]
- Without a status bar, people must leave the app to check time or Wi-Fi. [S98]

## Platform notes
- **iOS, iPadOS.** iOS/iPadOS only component; prefer a scroll edge effect behind the status bar and avoid permanent hiding. [S98]

## Sources
- [S98] Status bars — https://developer.apple.com/design/human-interface-guidelines/status-bars (checked 2026-12-22; no dated change-log entry on page)
- [S62] The menu bar — https://developer.apple.com/design/human-interface-guidelines/the-menu-bar (checked 2026-12-22; latest change-log entry: June 9, 2025 | Added guidance for the menu bar in iPadOS.; page notice: 2025-06-09 Added guidance for the menu bar in iPadOS.)
