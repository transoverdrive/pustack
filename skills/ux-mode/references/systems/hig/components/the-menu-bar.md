# The menu bar

On a Mac or iPad, the menu bar at the top of the screen displays the top-level menus in an app (app name, File, Edit, Format, View, app-specific, Window, Help). [S62]

## Use / avoid
- **Use.** Support the default system-defined menus and their order: YourAppName, File, Edit, Format, View, app-specific menus, Window, Help. [S62]
- **Use.** Always show the same set of menu items; disable unavailable actions instead of hiding them. [S62]
- **Use.** Represent menu actions with familiar icons and support standard keyboard shortcuts; define custom shortcuts only when necessary. [S62]
- **Use.** Prefer short, one-word menu titles; use title-style capitalization for multiword titles. [S62]
- **Use (macOS only).** App menu: About first (prefer a short app name of 16 characters or fewer; no version number), separator after About, then Settings… (app-level settings), then custom app items. [S62]
- **Use (iPadOS).** The app menu doesn't include About, Services, or app-visibility items; reserve YourAppName > Settings for opening the app's page in iPadOS Settings, then add custom app items in the same group. [S62]
- **Use.** Edit menu: put Undo/Redo first with target-specific labels (e.g., Undo Typing); then Cut, Copy, Paste, Paste and Match Style, Delete, Select All, Find, etc. [S62]
- **Use.** View menu: always include it if it supports any standard view functions; reverse show/hide labels to match current state. [S62]
- **Use.** On iPadOS, make the same commands available elsewhere too because the menu bar is often hidden in full screen; don't use it as a catch-all. [S62]
- **Avoid.** Avoid hiding unavailable menu items; disable them instead. [S62]
- **Avoid.** Avoid unnecessary custom keyboard shortcuts. [S62]
- **Avoid.** Avoid multiword menu titles when a one-word title works. [S62]
- **Avoid.** Don't rely on iPadOS menu bar alone; it is hidden until revealed and dynamic items require a hardware keyboard. [S62]

## Variants
- Standard menus: App, File, Edit, Format, View, app-specific, Window, Help. [S62]
- iPadOS menu bar: hidden until revealed (pointer to top edge or swipe down), centered, same vertical space as status bar, no Apple menu/bar extras, About/Services/visibility items unavailable. [S62]
- macOS menu bar: visible by default, leading-aligned, has Apple menu and menu bar extras. [S62]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Menu bar dimensions | [unverified] HIG publishes no fixed height; on iPadOS it occupies the same vertical space as the status bar | — | S62 |
| About menu app name (macOS only) | prefer a short name of 16 characters or fewer, no version number | characters | S62 |
| App menu (iPadOS) | About, Services, and app-visibility items not available; Settings opens the app's page in iPadOS Settings | — | S62 |
| Menu titles | prefer one-word titles | — | S62 |

## States
- Unavailable menu items are disabled, not hidden. [S62]
- View menu items reflect current state (Show Toolbar/Hide Toolbar). [S62]
- iPadOS menu bar hidden until revealed; macOS visible by default. [S62]

## Behavior
- iPadOS: reveal by moving pointer to top edge or swiping down from it; menu bar appears in the same space as the status bar. [S62]
- Selecting a menu item performs its command or opens submenu; standard keyboard shortcuts work. [S62]
- Undo/Redo labels identify the affected action. [S62]

## Platform notes
- **iPadOS.** iPadOS menu bar is hidden until revealed, centered, has no Apple menu/bar extras; About/Services/visibility items unavailable; Settings opens app's page in iPadOS Settings. [S62]
- **iPadOS.** Because the menu bar is often hidden in full screen, ensure every function is reachable in the app UI; Settings item opens app's iPadOS Settings page. [S62]
- macOS includes the Apple menu on the leading side and menu bar extras on the trailing side; File/Edit/Format/View/Window/Help menus follow the standard order. [S62]

## Sources
- [S62] The menu bar — https://developer.apple.com/design/human-interface-guidelines/the-menu-bar (checked 2026-12-22; latest change-log entry: June 9, 2025 | Added guidance for the menu bar in iPadOS.; page notice: 2025-06-09 Added guidance for the menu bar in iPadOS.)
