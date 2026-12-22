# Panels

In a macOS app, typically floats above open windows providing supplementary controls, options, or information related to the active window or selection. [S72]

## Use / avoid
- **Use.** Use a panel for quick access to important controls or information related to current content. [S72]
- **Use.** Prefer simple adjustment controls like sliders and steppers in a panel rather than typing/selection. [S72]
- **Use.** Consider a panel (or a split view pane) as an inspector for the current selection; use a regular window for an Info window with fixed content. [S72]
- **Avoid.** Not supported on iOS/iPadOS (macOS only); on other platforms consider a modal view for supplementary content. [S72]

## Variants
- Standard panel (in general, less prominent than main window) or dark translucent HUD-style panel. [S72]
- Inspector panel updates with selected item. [S72]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Panel dimensions | use system component (HIG publishes no fixed sizes) | — | S72 |

## States
- Inspector state updates when selection changes; HUD style optional. [S72]

## Behavior
- Floats above other windows; may temporarily take key focus; inspector updates with selection. [S72]

## Platform notes
- **iOS, iPadOS.** Not available on iOS/iPadOS (macOS only); when your app runs on other platforms, consider using a modal view to present supplementary content relevant to the current task or selection. [S72]
- macOS only. [S72]

## Sources
- [S72] Panels — https://developer.apple.com/design/human-interface-guidelines/panels (checked 2026-12-22; no dated change-log entry on page)
