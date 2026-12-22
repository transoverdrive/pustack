# Image wells

An editable version of an image view (macOS); people can copy/paste/delete its image or drag in a new one. [S80]

## Use / avoid
- **Use.** Display a default image again if people clear required content. [S80]
- **Use.** If supporting copy/paste, make standard copy/paste menu items available. [S80]
- **Avoid.** Not supported on iOS/iPadOS (macOS only). [S80]

## Variants
- Editable image well supporting copy, paste, drag-in, and Delete; default image optional. [S80]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Image well dimensions | use system component (HIG publishes no fixed sizes) | — | S80 |

## States
- Empty/cleared state can revert to default image; selection enables copy/paste/delete. [S80]

## Behavior
- Selecting allows copy/paste/delete; dragging a new image in works without selecting first. [S80]

## Platform notes
- **iOS, iPadOS.** Not available on iOS/iPadOS (macOS only). [S80]
- macOS only. [S80]

## Sources
- [S80] Image wells — https://developer.apple.com/design/human-interface-guidelines/image-wells (checked 2026-12-22; no dated change-log entry on page)
