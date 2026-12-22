# Pull-down buttons

Displays a menu of items or actions that directly relate to the button's purpose; after choosing an item the menu closes and the app performs the action. [S61]

## Use / avoid
- **Use.** Use a pull-down button for commands or items directly related to the button's action (for example Add item, Sort attribute, Back to revisit location). [S61]
- **Use.** Balance menu length: listing a minimum of three items helps the interaction feel worthwhile; if only one or two items, consider separate buttons/toggles/switches. [S61]
- **Use.** Display a succinct menu title only if it adds meaning. [S61]
- **Use.** Let people know when an item is destructive; destructive items show red and the system asks for confirmation in an action sheet (iOS) or popover (iPadOS). [S61]
- **Use.** Include an interface icon with a menu item when it adds value; SF Symbols align with text at every scale. [S61]
- **Use.** On iOS/iPadOS, consider a More pull-down button for items that don't need prominent positions, weighing convenience against discoverability. [S61]
- **Avoid.** Don't put every action of a view in one pull-down button; primary actions must stay discoverable. [S61]
- **Avoid.** Avoid too many items; long menus slow people down. [S61]
- **Avoid.** Don't use a pull-down button for mutually exclusive choices that aren't commands; use a pop-up button. [S61]

## Variants
- Menu items may be commands, items, or a More menu; destructive items are styled red and trigger confirmation. [S61]
- On iOS/iPadOS, a touch-and-hold gesture on a button can reveal a pull-down menu (e.g., Safari touch and hold on Tabs). [S61]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Pull-down button dimensions | use system component (HIG publishes no fixed dimensions) | — | S61 |
| Recommended minimum menu items | minimum of three items (HIG guidance) | items | S61 |

## States
- States: `[unverified]` — HIG page does not publish an explicit closed/open state list; destructive items use red text and confirmation sheet/popover. [S61]

## Behavior
- Choosing an item closes the menu and performs the action. [S61]
- Destructive action displays a confirmation action sheet on iOS or popover on iPadOS. [S61]
- Menu can be revealed by tapping or, on iOS/iPadOS, by a specific gesture such as touch and hold. [S61]

## Platform notes
- **iOS, iPadOS.** Touch-and-hold on a button can reveal a pull-down menu; More pull-down buttons trade discoverability for convenience in constrained spaces. [S61]
- Available on iOS, iPadOS, macOS, and visionOS. [S61]

## Sources
- [S61] Pull-down buttons — https://developer.apple.com/design/human-interface-guidelines/pull-down-buttons (checked 2026-12-22; latest change-log entry: September 14, 2022 | Refined guidance on designing a useful menu length.)
