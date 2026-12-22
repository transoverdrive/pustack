# Popovers

A transient view that appears above other content when people click or tap a control or interactive area. [S73]

## Use / avoid
- **Use.** Use a popover for a small amount of information or functionality, limited to a few related tasks. [S73]
- **Use.** Position popovers appropriately: make sure a popover's arrow points as directly as possible to the revealing element; ideally, a popover doesn't cover that element or any essential content people may need to see while using it. [S73]
- **Use.** Use a Close button (including Cancel or Done) for confirmation and guidance only; otherwise, a popover generally closes when people click or tap outside its bounds or select an item in the popover. [S73]
- **Use.** Always save work automatically when a nonmodal popover closes; discard only on explicit Cancel. [S73]
- **Use.** Show one popover at a time; never cascade or nest popovers. [S73]
- **Use.** Size a popover only as big as its content; animate size changes. [S73]
- **Use.** On iOS/iPadOS reserve popovers for wide (regular) views; in compact views use a sheet/full-screen modal. [S73]
- **Avoid.** Avoid showing a warning in a popover; use an alert because people can miss or accidentally close a popover. [S73]
- **Avoid.** Don't show a cascade or hierarchy of popovers. [S73]
- **Avoid.** Don't show another view over a popover; only an alert may appear above it. [S73]
- **Avoid.** Avoid making a popover too big. [S73]
- **Avoid.** Don't use the word popover in help documentation; refer to the task or selection. [S73]

## Variants
- Popover tied to a control/area with an arrow; may include a Close button for confirmation/guidance. [S73]
- Condensed and expanded content sizes with animated transitions. [S73]
- Multi-selection popover: stays open until explicit dismissal or outside tap. [S73]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Popover dimensions | use system component; only as big as its content (HIG publishes no fixed dimensions) | — | S73 |
| Compact-width use | avoid popovers; use sheet/full-screen modal | — | S73 |

## States
- Transient: disappears after people interact with it or tap/click outside. [S73]
- Multi-select mode stays open until explicit dismiss or outside tap. [S73]

## Behavior
- Closes on outside tap/click or after selecting an item; optional Close button clarifies confirmation. [S73]
- One popover at a time; a single tap can close one and open another when possible. [S73]
- Arrow points to source; no other view over it except an alert; save work on automatic close. [S73]

## Platform notes
- **iOS, iPadOS.** Dynamic layout by size class: use popovers for wide (regular) views; in compact views use a full-screen modal style such as a sheet. [S73]
- Available on iOS, iPadOS, macOS, and visionOS. [S73]

## Sources
- [S73] Popovers — https://developer.apple.com/design/human-interface-guidelines/popovers (checked 2026-12-22; no dated change-log entry on page)
