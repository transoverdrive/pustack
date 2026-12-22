# Image views

Displays a single image (or animated sequence) on a transparent or opaque background; typically not interactive. [S39]

## Use / avoid
- **Use.** Use an image view when the primary purpose of the view is to display an image. [S39]
- **Use.** For an icon, consider SF Symbols or interface icons instead of an image view. [S39]
- **Use.** Take care when overlaying text on images: ensure contrast and consider a text shadow or background layer. [S39]
- **Use.** Aim to use a consistent size for all images in an animated sequence; prescale images to fit. [S39]
- **Avoid.** In the rare cases where an image should be interactive, configure a system-provided button to display the image instead of adding button behaviors to an image view. [S39]
- **Avoid.** Avoid low-contrast text over images. [S39]

## Variants
- Single image or animated image sequence; transparent or opaque background; stretch, scale, size-to-fit, or pin content. [S39]
- Image data formats include PNG, JPEG, and PDF. [S39]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Image view dimensions | use system component / layout (HIG publishes no fixed sizes) | — | S39 |
| Animated sequence images | aim to use a consistent size for all images; prescale to fit | — | S39 |

## States
- No interactive states; image views are typically not interactive. [S39]

## Behavior
- Content can scale, stretch, size to fit, or pin to a location; static display only. [S39]

## Platform notes
- **iOS, iPadOS.** No additional considerations for iOS or iPadOS. [S39]
- macOS editable image views are image wells; use an image button for clickable images. [S39]
- tvOS layered images create depth; visionOS supports 2D, stereoscopic, and spatial images. [S39]

## Sources
- [S39] Image views — https://developer.apple.com/design/human-interface-guidelines/image-views (checked 2026-12-22; latest change-log entry: June 21, 2023 | Updated to include guidance for visionOS.; page notice: 2023-06-21 Updated to include guidance for visionOS.)
