# Tab bars

Lets people navigate between top-level sections of an app, preserving navigation state within each section. [S67]

## Use / avoid
- **Use.** Use a tab bar for navigation, not actions; use a toolbar for controls that act on the current view. [S67]
- **Use.** Keep the tab bar visible when people navigate between sections; the exception is when a modal view covers it, because a modal is temporary and self-contained. [S67]
- **Use.** Use the appropriate number of tabs; fewer tabs are generally easier to navigate; consider a sidebar or a tab bar that adapts to a sidebar for complex hierarchies. [S67]
- **Use.** Avoid overflow tabs; when space is limited the trailing tab becomes a More tab on iOS/iPadOS. [S67]
- **Use.** Don't disable or hide tab bar buttons; if a section is empty, explain why its content is unavailable. [S67]
- **Use.** Include tab labels, using single words whenever possible. [S67]
- **Use.** Consider using SF Symbols to provide familiar, scalable tab bar icons; prefer filled symbols for consistency with the platform. [S67]
- **Use.** Use a badge (red oval containing white text and a number or exclamation point) only for critical information. [S67]
- **Use.** Avoid applying a similar color to tab labels and content-layer backgrounds; prefer monochrome or a sufficiently distinct accent color. [S67]
- **Avoid.** Don't use a tab bar for actions on current-view elements. [S67]
- **Avoid.** Don't hide the tab bar or disable/hide its buttons. [S67]
- **Avoid.** Avoid overflow tabs; when space is limited the trailing tab becomes a More tab on iOS/iPadOS, so limit scenarios in your app where this can happen. [S67]
- **Avoid.** Don't dilute badges by using them for non-critical information. [S67]

## Variants
- Compact vs regular layouts: icons above labels in compact views; icons and labels side by side in regular views. [S67]
- Sidebar-adaptable style: tab bar can convert to a sidebar; iPadOS supports fixed or convertible style. [S67]
- **iOS.** Optional dedicated search tab at the trailing end (search fields guidance). [S67]
- Minimizable tab bar with an attached accessory on iOS (e.g., MiniPlayer): minimizes on scroll down, exits by tapping a tab or scrolling to top. [S67]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Tab bar dimensions / height | [unverified] HIG publishes no fixed iOS/iPadOS height; use system component (Liquid Glass tab bar) | — | S67 |
| Tab count | no fixed number in HIG; avoid overflow; consider fewer tabs | tabs | S67 |
| Tab labels | single words whenever possible | — | S67 |
| Badge appearance | red oval containing white text and either a number or an exclamation point | — | S67 |

## States
- Selected-tab appearance on iOS/iPadOS: `[unverified]` — the HIG iOS section says items rest on a Liquid Glass background, but it does not state a selected-tab opacity treatment for iOS/iPadOS; the “only the selected tab is opaque” statement appears in the tvOS platform section (along with tvOS-only 68-point height and 46-point top edge). [S67]
- Badge state for critical new/updated information. [S67]
- Minimized state (with attached accessory) on iOS; restores by tapping a tab or scrolling to top. [S67]
- Tab bar buttons are never disabled or hidden. [S67]

## Behavior
- Tapping a tab switches top-level sections and preserves each section's navigation state. [S67]
- **iOS/iPadOS.** Overflow: trailing tab becomes a More tab showing remaining items in a separate list. [S67]
- On iOS the tab bar floats above content at the bottom; on iPadOS it appears near the top and can convert to a sidebar. [S67]
- Search tab: standard style opens a search landing page; button appearance focuses search field and shows keyboard. [S65]

## Platform notes
- **iOS.** Floats above content at the bottom of the screen on Liquid Glass; content peeks through. [S67]
- **iOS.** Can minimize on scroll down when an accessory is attached; dedicated search tab at trailing end. [S67]
- **iPadOS.** Displays the tab bar near the top; can be fixed or convert to a sidebar; in iPadOS consider combining a toolbar with a tab bar—they can coexist in the same horizontal space at the top of the view. [S67] [S63]
- macOS, tvOS, and visionOS also have tab bars (not covered in detail here). [S67]

## Sources
- [S67] Tab bars — https://developer.apple.com/design/human-interface-guidelines/tab-bars (checked 2026-12-22; latest change-log entry: June 8, 2026 | Updated terminology and art.; page notice: 2026-06-08 Updated terminology and art.)
- [S65] Search fields — https://developer.apple.com/design/human-interface-guidelines/search-fields (checked 2026-12-22; latest change-log entry: June 8, 2026 | Updated terminology and refined guidance for search as a tab in iOS.; page notice: 2026-06-08 Updated terminology and refined guidance for search as a tab in iOS.)
- [S63] Toolbars — https://developer.apple.com/design/human-interface-guidelines/toolbars (checked 2026-12-22; latest change-log entry: December 16, 2025 | Updated guidance for Liquid Glass.; page notice: 2025-12-16 Updated guidance for Liquid Glass.)
