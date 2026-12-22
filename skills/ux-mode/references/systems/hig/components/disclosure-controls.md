# Disclosure controls

Reveal and hide information and functionality related to specific controls or views; includes disclosure triangles and disclosure buttons. [S45]

## Use / avoid
- **Use.** Use a disclosure control to hide details until relevant; keep the most-used controls at the top of the hierarchy. [S45]
- **Use.** Use a disclosure triangle to show/hide information associated with a view or list of items. [S45]
- **Use.** Use a disclosure button to show/hide functionality associated with a specific control; it points down when hidden and up when visible. [S45]
- **Use.** On iOS/iPadOS/visionOS use SwiftUI `DisclosureGroup`. [S45]
- **Avoid.** Avoid hiding the most essential controls; keep them always visible at the top. [S45]

## Variants
- Disclosure triangle (view/list disclosure). [S45]
- Disclosure button (control disclosure, e.g., expanding Save dialog). [S45]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Disclosure control dimensions | use system component (HIG publishes no fixed dimensions) | — | S45 |

## States
- Collapsed: down-pointing disclosure button; Expanded: up-pointing disclosure button. [S45]

## Behavior
- Clicking or tapping a disclosure button toggles the content; the view expands or collapses accordingly. [S45]

## Platform notes
- **iOS, iPadOS.** Available via SwiftUI `DisclosureGroup` on iOS/iPadOS/visionOS. [S45]
- macOS examples include Keynote export options and Finder folder outlines; visionOS also uses `DisclosureGroup`. [S45]

## Sources
- [S45] Disclosure controls — https://developer.apple.com/design/human-interface-guidelines/disclosure-controls (checked 2026-12-22; no dated change-log entry on page)
