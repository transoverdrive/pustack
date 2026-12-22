# Menus

Reveals options when people interact with it, presenting commands, options, or states in a space-efficient way. [S58]

## Use / avoid
- **Use.** Label each item clearly and succinctly; for actions use a verb or verb phrase, use title-style capitalization, and remove articles. [S58]
- **Use.** Append an ellipsis when the action needs more information before completing. [S58]
- **Use.** Show unavailable items dimmed; if all items are unavailable, keep the menu available so people can open it. [S58]
- **Use.** Use menu item icons sparingly and only when an icon clearly represents the item; apply uniform icon treatment within a group. [S58]
- **Use.** Prefer listing important or frequently used menu items first and group logically related items with separators; keep related commands in the same group. [S58]
- **Use.** Use submenus sparingly; it’s generally best to restrict them to a single level; if a submenu contains more than about five items, consider creating a new menu; use a chevron to indicate a submenu. [S58]
- **Use.** For toggled items, consider using a changeable label that describes the item’s current state; consider a checkmark to show that an attribute is currently in effect. [S58]
- **Use.** On iOS/iPadOS choose a layout: Large (default, all items as a list), Medium (row of three icon+label items plus list), or Small (row of four icon-only items). [S58]
- **Avoid.** Be mindful of menu length; if a menu is too long, consider dividing it into separate menus or using a submenu to shorten the list. The exception is when a menu contains user-defined or dynamically generated content (such as History or Bookmarks): people expect it to accommodate all items, so a long menu is fine and scrolling is acceptable. [S58]
- **Avoid.** Limit submenu depth and length; it is generally best to restrict submenus to a single level. [S58]
- **Avoid.** Prefer using a submenu to indenting items to show relationships. [S58]
- **Avoid.** Avoid icons when none clearly represents the item. [S58]
- **Use.** Use the small layout only for closely related actions that typically appear as a group. [S58]

## Variants
- Menu types sharing this guidance: pop-up buttons, pull-down buttons, context menus, and menu bar menus (macOS/iPadOS). [S58]
- iOS/iPadOS layouts: Small (row of four items, symbol only), Medium (row of three items, symbol above short label), Large default (list). [S58]
- Toggled items: changeable label, verb-added label, paired items, checkmarks. [S58]
- In-game menus use the platform's default interaction method. [S58]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Small layout | top row of four items, symbol/icon only, plus remaining list | items | S58 |
| Medium layout | top row of three items, symbol above short label, plus remaining list | items | S58 |
| Large layout (default) | all items in a list | — | S58 |
| Submenu depth | one level recommended | levels | S58 |
| Submenu length | more than about five items → consider a new menu | items | S58 |

## States
- Unavailable item: an unavailable menu item often appears dimmed and doesn’t respond to interactions; if all items are unavailable, the menu remains available so people can open it. [S58]
- Toggled item: consider a changeable label describing current state, or a checkmark for active attributes. [S58]
- Submenu indicator: chevron after the label. [S58]

## Behavior
- Opening a menu reveals one or more items; an item with an ellipsis needs more input before completing. [S58]
- Keyboard command associated with an item can be shown where applicable: in an app, a menu item can display the associated keyboard command, if there is one; in a game, a menu item rarely displays a keyboard command because a game typically needs to handle input from a wider range of devices and may offer game-specific key mappings. [S58]
- Submenus reveal a subordinate list; repeated terms in labels predict submenu contents. [S58]

## Platform notes
- **iOS, iPadOS.** Choose Small, Medium, or Large layout; consider using the medium layout if your app has three important actions that people often want to perform, and use the small layout only for closely related action groups. [S58]
- **iOS, iPadOS.** iOS/iPadOS/visionOS apps can display a few unlabeled icon-only menu items depending on layout. [S58]
- macOS and iPadOS menu bar menus contain all app commands; visionOS supports icon-only items. [S58]
- In games, tailor menu item sizes and tap targets when scaling content across screens. [S58]

## Sources
- [S58] Menus — https://developer.apple.com/design/human-interface-guidelines/menus (checked 2026-12-22; latest change-log entry: June 8, 2026 | Updated guidance for menu item icons.; page notice: 2026-06-08 Updated guidance for menu item icons.)
