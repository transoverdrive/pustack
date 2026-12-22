# Widgets

Provides quick access to essential information and focused interactions from an app in additional contexts (Home Screen, Lock Screen, Today View, desktop, Smart Stack, etc.). [S101]

## Use / avoid
- **Use.** Choose simple ideas that relate to the app's main purpose and include timely content and relevant functionality. [S101]
- **Use.** Offer widgets in multiple sizes when doing so adds value; avoid expanding a smaller widget’s content to simply fill a larger area. [S101]
- **Use.** Balance information density; create a layout that provides essential information at a glance and allows people to view additional details by taking a longer look; if a layout is too dense, consider improving clarity by using a larger widget size or replacing text with graphics. [S101]
- **Use.** Use brand elements thoughtfully; a small logo in the top-right corner is sufficient when needed. [S101]
- **Use.** Choose between automatic content and user customization; let people know when authentication adds value. [S101]
- **Use.** Design realistic previews for the widget gallery and placeholders using static components with semi-opaque shapes; write succinct descriptions starting with an action verb and group sizes with one description. [S101]
- **Use.** In general, use standard margins to ensure legibility (16 points for most widgets; if tighter margins are needed, 11 points can work well for content groupings; widgets use smaller margins on the Mac desktop and on the Lock Screen, including StandBy) and in general display text at 11 points or larger. [S101]
- **Use.** On iOS/iPadOS, Lock Screen widgets follow complication principles and come in inline text above clock, circular, and rectangular shapes; support Always-On with enough contrast. [S101]
- **Use (iOS/iPadOS).** Offer Live Activities for real-time updates; widgets don't show real-time information. [S101]
- **Avoid.** Avoid replicating an app icon or mirroring the widget's appearance in the app. [S101]
- **Avoid.** Avoid dense layouts or expanding a smaller widget's content to fill a larger one. [S101]
- **Avoid.** Avoid very small font sizes below 11 points. [S101]
- **Avoid (iOS/iPadOS).** Don't use widgets for real-time updates (use Live Activities). [S101]
- **Avoid.** Avoid giving each size a separate description if grouped together. [S101]

## Variants
- System families: Small, Medium, Large, plus Extra large on iPad/Mac/Vision Pro; accessory widgets on iPhone/iPad/Watch. [S101]
- iOS/iPadOS Lock Screen widgets: inline text above clock; circular and rectangular below clock. [S101]
- Rendering modes/color treatments vary by size and context; StandBy/CarPlay use small widgets with background removed and scaled up. [S101]
- Configurable widgets vs automatic content. [S101]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Standard margin | 16 points for most widgets; smaller on the Mac desktop and Lock Screen (incl. StandBy) | pt | S101 |
| Minimum text size | in general, 11 points or larger | pt | S101 |
| iOS 430x932 | Small 170x170; Medium 364x170; Large 364x382; Circular 76x76; Rectangular 172x76; Inline 257x26 | pt | S101 |
| iOS 393x852 | Small 158x158; Medium 338x158; Large 338x354; Circular 72x72; Rectangular 160x72; Inline 234x26 | pt | S101 |
| iPadOS 1024x1366 (Canvas) | Small 170x170; Medium 378.5x170; Large 378.5x378.5; Extra large 795x378.5 | pt | S101 |
| iPadOS 1024x1366 (Device) | Small 160x160; Medium 356x160; Large 356x356; Extra large 748x356 | pt | S101 |

## States
- Placeholder state while data loads (static components + semi-opaque shapes). [S101]
- **iPhone Always-On Lock Screen.** Renders widgets with reduced luminance. [S101]
- **iPhone StandBy/CarPlay.** Uses small widget with background removed and scaled up. [S101]

## Behavior
- Widgets show timely content, not minute-to-minute/real-time updates; support deep links/taps into key app areas. [S101]
- Home Screen, Lock Screen, StandBy, and CarPlay placements; on iPhone in StandBy two small widgets appear side-by-side scaled up. [S101]
- Interactive/widget actions and configuration; consider coloring the Add button in the gallery. [S101]

## Platform notes
- **iOS, iPadOS.** Lock Screen widgets follow complication principles; styles: inline text above clock, circular and rectangular below clock; Always-On reduces luminance and requires gray contrast check. [S101]
- **iOS, iPadOS.** StandBy/CarPlay: small widget background removed and scaled; limit use of rich images or color to convey meaning in StandBy; mark the widget background as removable so it can appear in StandBy; large text and glanceability matter. [S101]
- Also available on macOS, watchOS, and visionOS; iPad includes Extra large size. [S101]

## Sources
- [S101] Widgets — https://developer.apple.com/design/human-interface-guidelines/widgets (checked 2026-12-22; latest change-log entry: October 13, 2026 | Added guidance for Apple HomeView, and updated watchOS specifications.; page notice: 2026-10-13 Added guidance for Apple HomeView, and updated watchOS specifications.)
