# Sidebars

Appears on the leading side of a view and lets people navigate between areas of an app or top-level collections of content. [S66]

## Use / avoid
- **Use.** Use a sidebar when you have enough horizontal and vertical space; in limited space a tab bar may work better; a sidebar-adaptable tab bar provides both. [S66]
- **Use.** Extend visually rich content beneath the sidebar in the Liquid Glass layer (scrolling content or background extension effect). [S66]
- **Use.** When possible, let people customize sidebar contents; consider letting people hide the sidebar, and when possible let them hide/show it using the platform-specific interactions they already know (iPadOS edge swipe; macOS can include a show/hide button or View menu commands). [S66]
- **Use.** Use disclosure controls to group hierarchy and keep vertical space manageable. [S66]
- **Use.** Consider using familiar symbols to represent items in the sidebar; if you need a custom icon, consider creating a custom symbol rather than using a bitmap image. [S66]
- **Use.** In general, show no more than two levels of hierarchy in a sidebar; when a data hierarchy is deeper than two levels, consider using a split view interface that includes a content list between the sidebar items and detail view. [S66]
- **Use.** Use succinct, descriptive labels for the two levels; omit unnecessary words. [S66]
- **Use.** Make sidebar icon colors purposeful; icons default to the app accent color. [S66]
- **Avoid.** Don't hide the sidebar by default; keep it discoverable. [S66]
- **Avoid.** In general, show no more than two levels of hierarchy in a sidebar. [S66]
- **Avoid.** Make sure any sidebar icon colors you choose serve a clear purpose; if you use fixed colors sparingly, they can help clarify the meaning of an icon or draw attention to it. [S66]

## Variants
- **iOS/iPadOS.** Sidebar-adaptable tab view style: choose sidebar or tab bar when app opens, with a button to switch; adapts to rotation and resizing. [S66]
- Sidebar-only via `NavigationSplitView` or `UISplitViewController`. [S66]
- Floating Liquid Glass sidebar over content; background extension effect. [S66]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Sidebar dimensions | use system component (HIG publishes no fixed iOS/iPadOS dimensions) | — | S66 |
| Hierarchy levels | in general, no more than two levels | levels | S66 |

## States
- Visible/hidden via platform interactions; sidebar-adaptable style chooses sidebar or tab bar at open, with a button to switch and adaptation to rotation/resizing. [S66]
- Selected item highlight persists in split-view navigation (see Split views). [S50]

## Behavior
- On iPadOS, people expect the built-in edge swipe gesture to hide/show the sidebar. [S66]
- **iOS/iPadOS.** Sidebar-adaptable style responds automatically to rotation and window resizing, providing an appropriate control for the width. [S66]
- Hiding/showing can use platform-specific interactions; background extension effect extends adjacent content beneath the sidebar. [S66]

## Platform notes
- **iOS, iPadOS.** Use sidebarAdaptable tab view style to choose sidebar or tab bar at open; both include a switch button and adapt to size. [S66]
- **iOS, iPadOS.** Consider using a tab bar first; if more areas are needed, the convertible sidebar style exposes less frequently used content. [S66]
- **iOS, iPadOS.** For sidebar-only layouts use NavigationSplitView or UISplitViewController. [S66]
- **Platform-specific hiding:** on macOS, you can include a show/hide button or add Show Sidebar and Hide Sidebar commands to the View menu; in visionOS a window typically expands to accommodate a sidebar, so people rarely need to hide it. [S66]

## Sources
- [S66] Sidebars — https://developer.apple.com/design/human-interface-guidelines/sidebars (checked 2026-12-22; latest change-log entry: June 8, 2026 | Updated guidance for sidebar icon colors, and clarified guidance for the adaptable sidebar style.; page notice: 2026-06-08 Updated guidance for sidebar icon colors, and clarified guidance for the adaptable sidebar style.)
- [S50] Split views — https://developer.apple.com/design/human-interface-guidelines/split-views (checked 2026-12-22; latest change-log entry: June 9, 2025 | Added iOS and iPadOS platform considerations.; page notice: 2025-06-09 Added iOS and iPadOS platform considerations.)
