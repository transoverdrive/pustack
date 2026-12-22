# HIG foundations (iOS, iPadOS)

Reference defaults for designing screens with Apple Human Interface Guidelines (HIG) and system components as the base system, checked 2026-12-22. Source IDs are listed in `README.md`; these are reference values, not audit rules. Units stay native (pt, px); values HIG does not publish are marked `[unverified]`, and for component dimensions the answer is usually "use system component".

## Color

- **Use system semantic colors.** System colors adapt to light/dark appearance, vibrancy, Increase Contrast, and accessibility settings. Documented color values are for design reference only and may change between releases; apply colors through APIs (SwiftUI `Color`, UIKit `UIColor`) rather than hard-coding. [S5]
- **Don't reuse a semantic color for another role.** HIG's examples: don't use `separator` as a text color or `secondaryLabel` as a background color. [S5]
- **iOS/iPadOS background roles (dynamic):** `systemBackground` = overall view (primary); `secondarySystemBackground` = grouping content or elements within the overall view; `tertiarySystemBackground` = grouping within secondary elements. In general, use the grouped background colors (`systemGroupedBackground`, `secondarySystemGroupedBackground`, `tertiarySystemGroupedBackground`) for a grouped table view; otherwise use the system set of background colors (`systemBackground`, `secondarySystemBackground`, `tertiarySystemBackground`) the same way. [S5]
- **Foreground roles (iOS/iPadOS, dynamic):** Label = primary content; Secondary label = secondary content; Tertiary label = tertiary content; Quaternary label = quaternary content; Placeholder text = placeholder text in controls/text views; Separator = separator that lets underlying content show through; Opaque separator = separator that hides underlying content; Link = text that functions as a link. [S5]
- **Accent (tint) color.** The system applies the app accent color to the background of prominent buttons (e.g., Done); destructive buttons use system red. Apply the accent color judiciously — for primary actions or status indicators — rather than across the whole interface. [S53] [S12]
- **Liquid Glass color.** Liquid Glass has no inherent color by default and takes color from the content behind it. Toolbars and tab bars default to a monochromatic treatment; apply color sparingly and prefer coloring the background of a primary action rather than its symbols or text. [S5]
- **Dark Mode.** Respect the system appearance; HIG advises against an app-specific appearance setting. iOS/iPadOS defines base (dimmer) and elevated (brighter) background colors; system background colors switch automatically for foreground interfaces such as popovers and modal sheets. [S10]
- **Contrast.** System colors include variants for Increase Contrast; contrast calculation criteria are in `skills/ux-accessibility/references/a11y.md` and are not repeated here. [S5] [S11]

### System colors — RGB reference values

HIG publishes these swatch values for reference. Use the SwiftUI/UIKit APIs in the app; values may fluctuate by release. Format: R / G / B (0–255). [S5]

| Color | SwiftUI API | Default (light) | Default (dark) | Increased contrast (light) | Increased contrast (dark) |
|---|---|---|---|---|---|
| Red | `red` | R 255 / G 56 / B 60 | R 255 / G 66 / B 69 | R 233 / G 21 / B 45 | R 255 / G 97 / B 101 |
| Orange | `orange` | R 255 / G 141 / B 40 | R 255 / G 146 / B 48 | R 197 / G 83 / B 0 | R 255 / G 160 / B 86 |
| Yellow | `yellow` | R 255 / G 204 / B 0 | R 255 / G 214 / B 0 | R 161 / G 106 / B 0 | R 254 / G 223 / B 67 |
| Green | `green` | R 52 / G 199 / B 89 | R 48 / G 209 / B 88 | R 0 / G 137 / B 50 | R 74 / G 217 / B 104 |
| Mint | `mint` | R 0 / G 200 / B 179 | R 0 / G 218 / B 195 | R 0 / G 133 / B 117 | R 84 / G 223 / B 203 |
| Teal | `teal` | R 0 / G 195 / B 208 | R 0 / G 210 / B 224 | R 0 / G 129 / B 152 | R 59 / G 221 / B 236 |
| Cyan | `cyan` | R 0 / G 192 / B 232 | R 60 / G 211 / B 254 | R 0 / G 126 / B 174 | R 109 / G 217 / B 255 |
| Blue | `blue` | R 0 / G 136 / B 255 | R 0 / G 145 / B 255 | R 30 / G 110 / B 244 | R 92 / G 184 / B 255 |
| Indigo | `indigo` | R 97 / G 85 / B 245 | R 109 / G 124 / B 255 | R 86 / G 74 / B 222 | R 167 / G 170 / B 255 |
| Purple | `purple` | R 203 / G 48 / B 224 | R 219 / G 52 / B 242 | R 176 / G 47 / B 194 | R 234 / G 141 / B 255 |
| Pink | `pink` | R 255 / G 45 / B 85 | R 255 / G 55 / B 95 | R 231 / G 18 / B 77 | R 255 / G 138 / B 196 |
| Brown | `brown` | R 172 / G 127 / B 94 | R 183 / G 138 / B 102 | R 149 / G 109 / B 81 | R 219 / G 166 / B 121 |

### iOS/iPadOS system gray colors

| Color | UIKit API | Default (light) | Default (dark) | Increased contrast (light) | Increased contrast (dark) |
|---|---|---|---|---|---|
| Gray | `systemGray` | R 142 / G 142 / B 147 | R 142 / G 142 / B 147 | R 108 / G 108 / B 112 | R 174 / G 174 / B 178 |
| Gray (2) | `systemGray2` | R 174 / G 174 / B 178 | R 99 / G 99 / B 102 | R 142 / G 142 / B 147 | R 124 / G 124 / B 128 |
| Gray (3) | `systemGray3` | R 199 / G 199 / B 204 | R 72 / G 72 / B 74 | R 174 / G 174 / B 178 | R 84 / G 84 / B 86 |
| Gray (4) | `systemGray4` | R 209 / G 209 / B 214 | R 58 / G 58 / B 60 | R 188 / G 188 / B 192 | R 68 / G 68 / B 70 |
| Gray (5) | `systemGray5` | R 229 / G 229 / B 234 | R 44 / G 44 / B 46 | R 216 / G 216 / B 220 | R 54 / G 54 / B 56 |
| Gray (6) | `systemGray6` | R 242 / G 242 / B 247 | R 28 / G 28 / B 30 | R 235 / G 235 / B 240 | R 36 / G 36 / B 38 |

## Typography

- **System fonts:** SF Pro is the system font on iOS and iPadOS; New York (NY) is also available. In general, avoid light font weights (Ultralight, Thin, Light); prefer Regular, Medium, Semibold, or Bold. [S6]
- **Recommended text sizes (iOS, iPadOS):** default 17 pt, minimum 11 pt. [S6]
- **Use built-in text styles.** Consider using the built-in text styles; system text styles combine weight, point size, and leading, and scale with Dynamic Type. Custom fonts must follow the same recommended sizes and support accessibility features such as Bold Text and Dynamic Type. [S6]
- **Dynamic Type categories:** xSmall, Small, Medium, Large (default), xLarge, xxLarge, xxxLarge, plus accessibility sizes AX1–AX5. The table below is the Large (default) specification. [S6]
- **Scaling example:** Body is 14 pt at xSmall, 17 pt at Large (default), and 53 pt at AX5; Large Title is 31 pt at xSmall, 34 pt at Large (default), and 60 pt at AX5 (leading scales with size). [S6]
- **Layout at large sizes:** keep the hierarchy consistent, let text wrap rather than truncating, consider stacking inline items, and reduce columns as text grows. [S6]

### Dynamic Type text styles — iOS, iPadOS — Large (default)

| Style | Weight | Size (pt) | Leading (pt) | Emphasized weight |
|---|---|---|---|---|
| Large Title | Regular | 34 | 41 | Bold |
| Title 1 | Regular | 28 | 34 | Bold |
| Title 2 | Regular | 22 | 28 | Bold |
| Title 3 | Regular | 20 | 25 | Semibold |
| Headline | Semibold | 17 | 22 | Semibold |
| Body | Regular | 17 | 22 | Semibold |
| Callout | Regular | 16 | 21 | Semibold |
| Subhead | Regular | 15 | 20 | Semibold |
| Footnote | Regular | 13 | 18 | Semibold |
| Caption 1 | Regular | 12 | 16 | Semibold |
| Caption 2 | Regular | 11 | 13 | Semibold |

## Spacing

- **No fixed spacing scale.** HIG does not publish a numeric spacing/margin scale for iOS or iPadOS; it directs designers to respect system layout guides, margins, and safe areas, and to let layouts adapt to size classes and Dynamic Type. [S7]
- **Accessibility spacing:** HIG suggests about 12 pt of padding around elements that include a bezel and about 24 pt around elements without a bezel (around the visible edges). [S11]
- **Text fields:** evenly space multiple text fields, stack them vertically when possible, and use consistent widths. [S85]
- **Fixed spacing tokens:** `[unverified]` — HIG publishes none for iOS/iPadOS; use system components and their default margins.
- **Touch target sizes:** see `skills/ux-accessibility/references/a11y.md`; the minimums are not duplicated here.

## Shape and radius

- **No numeric corner-radius scale.** HIG does not publish corner-radius values for iOS/iPadOS controls; shapes come from the system components (Liquid Glass buttons, capsules, rounded rectangles, etc.). `[unverified]` for any specific radius; use the system component. [S8] [S53]
- **App icon shape (iOS, iPadOS):** layout size 1024x1024 px on a square canvas; the system masks it to a rounded rectangle. Supported appearances: default, dark, clear light, clear dark, tinted light, tinted dark. [S16]
- **SF Symbols:** variants include outline, fill, slash, and enclosed; 9 weights (ultralight to black) and 3 scales (small, medium default, large). A fill variant is preferred for iOS tab bars and swipe actions; toolbars use outline. [S15]
- **Materials:** Liquid Glass comes in `regular` and `clear` variants; standard materials are ultra-thin, thin, regular, and thick. [S8]

## Elevation and materials

- **Two material layers.** Liquid Glass forms the functional layer for controls and navigation that floats above content; standard materials add visual separation inside the content layer. Don't use Liquid Glass in the content layer, with an explicit exception: controls in the content layer with a transient interactive element like sliders and toggles take on a Liquid Glass appearance to emphasize their interactivity when a person activates them. [S8]
- **Liquid Glass variants.** `regular` blurs and adjusts the luminosity of background content and is used by most system components; `clear` is highly translucent for media-rich backgrounds. For `clear` over bright content, consider a dark dimming layer of 35% opacity. [S8]
- **Standard materials (iOS, iPadOS):** ultra-thin, thin, regular (default), thick. [S8]
- **Use system effects.** Standard components adopt Liquid Glass automatically; apply Liquid Glass to custom controls sparingly. Label vibrancy includes default, secondary, tertiary, and quaternary. In general, avoid quaternary on thin and ultra-thin materials. Vibrancy styles exist for fills (default, secondary, tertiary), and one separator level. [S8]
- **Scroll edge effect:** separates scrolling content from floating controls (e.g., toolbars); prefer the automatic style, with hard and soft alternatives. [S74]
- **No numeric elevation/shadow tokens.** `[unverified]` — HIG publishes no shadow or z-height scale for iOS/iPadOS; use materials and system components. [S8]

## Motion

- **No published duration/easing table.** HIG gives criteria, not numeric durations or bezier curves, for iOS/iPadOS motion. Use system components and their built-in motion first. `[unverified]` for duration/easing tokens. [S9]
- **Custom motion:** add motion purposefully, keep feedback animations brief and precise, generally avoid adding motion to frequent UI interactions, don't make people wait for an animation, and let people cancel motion. [S9]
- **Respect Reduce Motion:** reduce automatic/repetitive animations (zooming, scaling, peripheral motion), tighten animation springs, track gestures directly, avoid depth changes on the z-axis, replace x/y/z transitions with fades, and avoid animating into and out of blurs. [S11]
- **Games:** a consistent 30 to 60 fps typically reads as smooth. [S9]

## Layout, breakpoints, safe areas

- **Size classes, not breakpoints.** iOS and iPadOS use compact and regular size classes for both horizontal and vertical dimensions; the system sets them from device type, window configuration, and multitasking state. Design by size class, not device type or orientation, and consider all possible combinations of size classes. HIG publishes no numeric width breakpoints. [S7]
- **Adapt without changing functionality.** Keep functionality the same as size classes change; you may change how much is visible (for example, switch from a tab bar to a sidebar, or expose items previously in an overflow menu). [S7]
- **Safe areas.** A safe area is the region not covered by a hardware feature (e.g., Dynamic Island) or system UI (toolbar, tab bar, status bar). Respect system-defined safe areas, margins, and layout guides; HIG publishes no fixed inset values because they vary by device and configuration. `[unverified]` for fixed safe-area numbers. [S7]
- **Bars by platform:** on iOS a tab bar floats above content at the bottom of the screen on a Liquid Glass background; on iPadOS the tab bar appears near the top and can be fixed or convertible to a sidebar. [S67]
- **Windows and split views (iPadOS):** windows can be full screen or freely resizable/windowed; a split view can show two vertical panes or three vertical panes. Prefer split views in a regular, not compact, environment. [S76] [S50]
- **Status bar:** transparent by default; prefer using a scroll edge effect to place a blurred view behind the status bar rather than letting controls sit unreadably under it; don't hide it permanently. [S98]

## Images and app icons

- **Image scale factors:** iPadOS @2x; iOS @2x and @3x. Use PNG for bitmap/raster, JPEG or HEIC for photos, and PDF or SVG for flat icons and scalable artwork. [S14]
- **App icon:** 1024x1024 px square layout; system applies the rounded-rectangle mask. [S16]

## Not covered here

- Touch-target minimums, contrast ratios, and accessibility criteria → `skills/ux-accessibility/references/a11y.md`.
- Component-specific defaults → `components/*.md`.
