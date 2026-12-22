# Pop-up buttons

Displays a menu of mutually exclusive options; the menu closes and the button can update to show the current selection. [S60]

## Use / avoid
- **Use.** Use a pop-up button for a flat list of mutually exclusive options or states. [S60]
- **Use.** When possible, make the default selection an item that most people are likely to want. [S60]
- **Use.** Give people a way to predict the options without opening the menu, using an introductory label or effect-describing button label. [S60]
- **Use.** Consider using a pop-up button when space is limited and you don’t need to display all options all the time. [S60]
- **Use.** If useful, include a Custom option and explanatory text below the list. [S60]
- **Use.** On iPadOS, inside a popover or modal view consider a pop-up button instead of a disclosure indicator for a small, well-defined set of options. [S60]
- **Avoid.** Use a pull-down button instead if you need to offer a list of actions, let people select multiple items, or include a submenu. [S60]
- **Avoid.** Avoid making people open the menu to discover what it controls; provide an introductory label or effect-describing button label. [S60]

## Variants
- Flat mutually exclusive list; optional Custom item with explanatory text. [S60]
- Button content can update to identify the current selection. [S60]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Pop-up button dimensions | use system component (HIG publishes no fixed dimensions) | — | S60 |
| Default item | specify a useful default item when no selection exists | — | S60 |

## States
- Closed state shows current selection or default item; open state shows the menu of options. [S60]
- No other state values (hover, disabled, etc.) are stated on this page; use system component. [S60]

## Behavior
- Choosing an item closes the menu; the button can update its content to indicate the current selection. [S60]
- After people choose an item, the menu closes and the button can update its content to indicate the current selection. [S60]

## Platform notes
- **iOS, iPadOS.** No iOS-specific text; on iPadOS, pop-up buttons are recommended inside popovers or modal views for small well-defined option sets. [S60]
- Available on iOS, iPadOS, macOS, and visionOS. [S60]

## Sources
- [S60] Pop-up buttons — https://developer.apple.com/design/human-interface-guidelines/pop-up-buttons (checked 2026-12-22; latest change-log entry: October 24, 2023 | Added artwork.; page notice: 2023-10-24 Added artwork.)
