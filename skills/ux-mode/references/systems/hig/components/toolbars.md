# Toolbars

Provides convenient access to frequently used commands, controls, navigation, and search, arranged horizontally along the top or bottom edge of a view. [S63]

## Use / avoid
- **Use.** Choose items deliberately to avoid overcrowding; define which items move to the overflow menu as width narrows. [S63]
- **Use.** Don't add a manual overflow menu on macOS/iPadOS; the system adds it when items no longer fit. [S63]
- **Use.** Add a More menu only when needed and prioritize less important actions for it. [S63]
- **Use.** Provide a useful title for each window/view; don't use the app name; keep titles concise and under 15 characters. [S63]
- **Use.** Prefer the standard symbols for the standard Back and Close buttons, and don't use a text label that says Back or Close. [S63]
- **Use.** Prioritize actions that support main tasks; prefer simple recognizable symbols over text, except for actions like edit not well represented by symbols. [S63]
- **Use.** Prefer system-provided symbols without borders; they receive appropriate coloring, vibrancy, and interaction states. [S63]
- **Use.** Use `.prominent` style for key actions such as Done or Submit; specify only one primary action and place it on the trailing side. [S63]
- **Use.** Place items in the leading edge, center, or trailing edge according to the item groups: navigation/title leading, common controls center, important items/search/More/primary action trailing. [S63]
- **Use.** Minimize the number of groups; in general, aim for a maximum of three. [S63]
- **Use.** Keep text-labeled actions separate from symbol actions; insert fixed space between text buttons. [S63]
- **Avoid.** Avoid putting too many items in the toolbar or manually adding an overflow menu (macOS/iPadOS). [S63]
- **Avoid.** Avoid titling windows with the app name. [S63]
- **Avoid.** Avoid text labels saying Back or Close. [S63]
- **Avoid.** Avoid overcrowding the toolbar with too many groups; HIG says aim for a maximum of three. [S63]
- **Avoid.** Avoid placing a text-labeled action next to a symbol action without separation. [S63]

## Variants
- Toolbar content types: view title, navigation controls (back/forward/search), and actions (bar items/buttons/menus). [S63]
- iOS: navigation-specific toolbar is sometimes called a navigation bar; large title transitions to standard on scroll. [S63]
- Groupings: leading edge (navigation/title, not customizable), center (common controls, customizable on macOS/iPadOS, auto-collapse to overflow), trailing edge (important items, search, More, primary action, always visible). [S63]
- iPadOS: consider combining a toolbar with a tab bar; a toolbar and a tab bar can coexist in the same horizontal space at the top. [S63]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Toolbar / navigation bar dimensions | [unverified] HIG publishes no fixed height; use system component | — | S63 |
| Title length | keep under 15 characters | characters | S63 |
| Toolbar groups | in general, aim for a maximum of three groups | groups | S63 |
| Primary actions | only one prominent primary action, on the trailing side | — | S63 |

## States
- Prominent style for a single key action; system provides hover/selection states automatically. [S63]
- On macOS and iPadOS, center-area toolbar items automatically collapse into the system-managed overflow menu when the window becomes sufficiently narrow. [S63]
- iOS large title scroll state: large title transitions to standard as content scrolls and back when scrolling to top. [S63]

## Behavior
- Standard Back retraces hierarchy steps; standard Close closes a modal view. [S63]
- Overflow menu is system-managed on macOS/iPadOS when items don't fit; trailing-edge items remain visible at all window sizes. [S63]
- On iOS a large title transitions as people scroll; on iPadOS center items can be added/removed/rearranged if customization is enabled. [S63]

## Platform notes
- **iOS.** Prioritize only the most important items in the limited main toolbar; include others in a More menu. [S63]
- **iOS.** Use a large title to orient people; it transitions to standard on scroll and back at the top. [S63]
- macOS and iPadOS auto-add an overflow menu when items no longer fit; center area supports customization. [S63]
- watchOS and visionOS support toolbars with platform-specific styling (Liquid Glass on toolbar buttons). [S63]

## Sources
- [S63] Toolbars — https://developer.apple.com/design/human-interface-guidelines/toolbars (checked 2026-12-22; latest change-log entry: December 16, 2025 | Updated guidance for Liquid Glass.; page notice: 2025-12-16 Updated guidance for Liquid Glass.)
