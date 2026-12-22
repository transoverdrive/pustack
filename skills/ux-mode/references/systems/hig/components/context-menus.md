# Context menus

Provides access to functionality directly related to an item without cluttering the interface; hidden by default. [S54]

## Use / avoid
- **Use.** Prioritize relevancy: include the commands people are most likely to need in the current context, not advanced or rarely used items. [S54]
- **Use.** Keep the number of items small; support context menus consistently throughout the app. [S54]
- **Use.** Always make context menu items available in the main interface too. [S54]
- **Use.** Hide unavailable items in a context menu instead of dimming them (in macOS, the exceptions are Cut, Copy, and Paste, which may appear unavailable if they don’t apply to the current context). [S54]
- **Use.** Aim to place the most frequently used items where people encounter them first; menu position above or below content may require reversing item order. [S54]
- **Use.** Use separators to group items; don't exceed about three groups. [S54]
- **Use.** List potentially destructive items at the end and mark them destructive (red on iOS/iPadOS/visionOS). [S54]
- **Use.** On iOS/iPadOS, prefer a graphical preview that clarifies the target; make the preview animate cleanly from the content. [S54]
- **Use.** On iPadOS, consider a context menu to let people create a new object (long press or secondary click). [S54]
- **Avoid.** Don't include advanced or rarely used items. [S54]
- **Avoid.** Don't show keyboard shortcuts in context menus; show them in main menus. [S54]
- **Avoid.** More than one level of submenu complicates the experience and can be difficult for people to navigate; keep submenus to one level. [S54]
- **Avoid.** Avoid including a title unless it clarifies the effect (e.g., number of selected messages). [S54]
- **Avoid.** On iOS/iPadOS, don't provide both a context menu and an edit menu for the same item. [S54]

## Variants
- Context menu with optional preview on iOS/iPadOS; destructive items at end; optional single-level submenu. [S54]
- Reveal methods: touch or pinch and hold (visionOS, iOS, iPadOS), Control-click, or secondary click on iPadOS/macOS. [S54]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Context menu dimensions | use system component (HIG publishes no fixed dimensions) | — | S54 |
| Group count | in general, no more than about three groups (separators) | groups | S54 |
| Submenu depth | one level | levels | S54 |

## States
- Unavailable items are hidden, not dimmed (except Cut/Copy/Paste in macOS). [S54]
- Destructive items use red text on iOS/iPadOS/visionOS. [S54]
- **iOS/iPadOS.** Preview state dims the screen behind the preview and menu during reveal. [S54]

## Behavior
- Revealed by touch and hold or pinch and hold on iOS/iPadOS/visionOS, Control-click on macOS/iPadOS, or secondary click on trackpad. [S54]
- Depending on the menu's position, you might need to reverse item order so frequently used items are encountered first. [S54]
- **iOS/iPadOS.** Preview can be tapped to open or dragged to another area in some cases. [S54]
- **iOS/iPadOS/visionOS.** Warn people about context menu items that can destroy data; the system can display destructive items in red. [S54]

## Platform notes
- **iOS, iPadOS.** Provide either a context menu or an edit menu for an item, not both. [S54]
- **iOS, iPadOS.** Show a graphical preview of the content; adjust its clipping path to match the preview shape during animation. [S54]
- **iOS, iPadOS.** iPadOS supports long-press and secondary click; context menus can create new objects. [S54]
- macOS exceptions: Cut, Copy, Paste may appear unavailable; menu bar lists all commands including context menu items. [S54]

## Sources
- [S54] Context menus — https://developer.apple.com/design/human-interface-guidelines/context-menus (checked 2026-12-22; latest change-log entry: December 5, 2023 | Added guidance on hiding unavailable menu items.; page notice: 2023-12-05 Added guidance on hiding unavailable menu items.)
