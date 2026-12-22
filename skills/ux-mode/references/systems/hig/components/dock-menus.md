# Dock menus

On a Mac, a Dock menu opens on secondary click of an app's Dock icon and presents system-provided and custom items. [S55]

## Use / avoid
- **Use.** Label and organize Dock menu items succinctly and logically, like all menus. [S55]
- **Use.** Make custom Dock menu items available elsewhere too (menu bar or in-app interface). [S55]
- **Use.** Prefer high-value custom items (open/recent windows, common actions when not frontmost). [S55]
- **Avoid.** Not supported on iOS/iPadOS, tvOS, visionOS, or watchOS; iPhone/iPad Home Screen quick actions are the similar concept. [S55]

## Variants
- System-provided items vary by whether app is open, plus custom items. [S55]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Dock menu dimensions | use system component (HIG publishes no fixed sizes) | — | S55 |

## States
- System-provided items change with app open/closed; custom items app-defined. [S55]

## Behavior
- Revealed by secondary click on Dock icon; selecting an item performs its command. [S55]

## Platform notes
- **iOS, iPadOS.** Not available on iOS/iPadOS; for similar Home Screen actions use Home Screen quick actions. [S55]
- macOS only. [S55]

## Sources
- [S55] Dock menus — https://developer.apple.com/design/human-interface-guidelines/dock-menus (checked 2026-12-22; no dated change-log entry on page)
