# Material 3 foundations

Reference values from M3 specs and Compose Material3 implementation defaults. Checked **2026-12-22**. Units stay native (`dp`, `sp`, ms). Touch-target minimums are in `skills/ux-accessibility/references/a11y.md` (not duplicated).

## Color roles (baseline scheme)

M3 maps semantic color roles to components. Apply colors only in intended pairs (`primary`/`on primary`, `surface`/`on surface`, `container`/`on container`). The values below are the **static baseline scheme** in Compose Material3 tokens (S61); dynamic color generates the same roles from a source color. Values in parentheses are hex.

| Role | Purpose (M3) | Light baseline | Dark baseline | Source |
|---|---|---|---|---|
| primary | High-emphasis fills, text, icons against surface; active states; FAB/high-emphasis buttons | #6750A4 | #D0BCFF | S44, S61 |
| on-primary | Text and icons against primary | #FFFFFF | #381E72 | S44, S61 |
| primary-container | Standout fill against surface for key components (for example FAB) | #EADDFF | #4F378B | S44, S61 |
| on-primary-container | Text and icons against primary container | #21005D | #EADDFF | S44, S61 |
| primary-fixed | Theme-invariant accent fill (add-on role) | #EADDFF | #EADDFF | S44, S61 |
| primary-fixed-dim | Stronger theme-invariant accent fill (add-on role) | #D0BCFF | #D0BCFF | S44, S61 |
| on-primary-fixed | Text/icons on primary-fixed | #21005D | #21005D | S44, S61 |
| on-primary-fixed-variant | Lower-emphasis text/icons on primary-fixed | #4F378B | #4F378B | S44, S61 |
| secondary | Less prominent fills, text, icons against surface | #625B71 | #CCC2DC | S44, S61 |
| on-secondary | Text and icons against secondary | #FFFFFF | #332D41 | S44, S61 |
| secondary-container | Less prominent fill (tonal buttons, selected navigation indicator) | #E8DEF8 | #4A4458 | S44, S61 |
| on-secondary-container | Text and icons against secondary container | #1D192B | #E8DEF8 | S44, S61 |
| secondary-fixed / secondary-fixed-dim | Theme-invariant secondary accent fills | #E8DEF8 / #CCC2DC | #E8DEF8 / #CCC2DC | S44, S61 |
| on-secondary-fixed / on-secondary-fixed-variant | On-colors for secondary fixed fills | #1D192B / #4A4458 | #1D192B / #4A4458 | S44, S61 |
| tertiary | Contrasting accent that balances primary/secondary or highlights an element (badge, notification, input) | #7D5260 | #EFB8C8 | S44, S61 |
| on-tertiary | Text and icons against tertiary | #FFFFFF | #492532 | S44, S61 |
| tertiary-container | Complementary container color | #FFD8E4 | #633B48 | S44, S61 |
| on-tertiary-container | Text and icons against tertiary container | #31111D | #FFD8E4 | S44, S61 |
| tertiary-fixed / tertiary-fixed-dim | Theme-invariant tertiary accent fills | #FFD8E4 / #EFB8C8 | #FFD8E4 / #EFB8C8 | S44, S61 |
| on-tertiary-fixed / on-tertiary-fixed-variant | On-colors for tertiary fixed fills | #31111D / #633B48 | #31111D / #633B48 | S44, S61 |
| error | Attention-grabbing color for fills, icons, text indicating urgency/error | #B3261E | #F2B8B5 | S44, S61 |
| on-error | Text and icons against error | #FFFFFF | #601410 | S44, S61 |
| error-container | Attention-grabbing error fill | #F9DEDC | #8C1D18 | S44, S61 |
| on-error-container | Text and icons against error container | #410E0B | #F9DEDC | S44, S61 |
| surface | Default background color | #FEF7FF | #141218 | S44, S61 |
| on-surface | Text and icons against any surface or surface container | #1D1B20 | #E6E0E9 | S44, S61 |
| on-surface-variant | Lower-emphasis text and icons against surface/container | #49454F | #CAC4D0 | S44, S61 |
| surface-dim | Dimmest surface (add-on role; keeps relative brightness across themes) | #DED8E1 | #141218 | S44, S61 |
| surface-bright | Brightest surface (add-on role) | #FEF7FF | #3B383E | S44, S61 |
| surface-container-lowest | Lowest-emphasis container | #FFFFFF | #0F0D13 | S44, S61 |
| surface-container-low | Low-emphasis container | #F7F2FA | #1D1B20 | S44, S61 |
| surface-container | Default container (navigation areas, many neutral components) | #F3EDF7 | #211F26 | S44, S61 |
| surface-container-high | High-emphasis container | #ECE6F0 | #2B2930 | S44, S61 |
| surface-container-highest | Highest-emphasis container | #E6E0E9 | #36343B | S44, S61 |
| surface-variant | Compose/M3 role retained in baseline tokens; lower-emphasis surface variant | #E7E0EC | #49454F | S61 |
| inverse-surface | Background for elements contrasting against surface (snackbar) | #322F35 | #E6E0E9 | S44, S61 |
| inverse-on-surface | Text and icons against inverse surface | #F5EFF7 | #322F35 | S44, S61 |
| inverse-primary | Actionable elements (text buttons) against inverse surface | #D0BCFF | #6750A4 | S44, S61 |
| outline | Important boundaries needing contrast (text field outline, meaningful boundary) | #79747E | #938F99 | S44, S61 |
| outline-variant | Decorative elements such as dividers; lower-emphasis boundaries | #CAC4D0 | #49454F | S44, S61 |
| scrim | Modal scrim; M3 uses scrim at 32% opacity | #000000 | #000000 | S44, S47, S61 |
| surface-tint | Deprecated in M3 (use elevation level tokens); Compose baseline maps it to `primary` | #6750A4 | #D0BCFF | S47, S61 |
| background / on-background | Compose baseline legacy roles (equal baseline values to surface / on-surface) | #FEF7FF / #1D1B20 | #141218 / #E6E0E9 | S61 |

- Fixed roles retain their colors across light and dark themes. Avoid using them where contrast is necessary. [S44]

**Color generation (Material Color Utilities).** MCU uses the HCT color space (Hue, Chroma, Tone). A source color (from wallpaper/content or hand-picked) generates five key colors: primary, secondary, tertiary, neutral, neutral variant (plus the error palette). The system creates tonal palettes (tones 0–100; M3 text: steps of 10 plus 95, 98, 99; MCU concepts: 13 tones from tone 0 to tone 100) and assigns tones to the 26 standard roles in light and dark. M3 supports three contrast levels: standard (default), medium, high. Error roles are static by default. [S43] [S44] [S58] [S59]

## Type scale

M3 has 15 baseline and 15 emphasized styles across five roles: display, headline, title, body, label. Default typeface is Roboto; Compose baseline uses `FontFamily.SansSerif` for Brand/Plain tokens. Values below are Compose Material3 `TypeScaleTokens` implementation defaults, matching the baseline M3 scale; **emphasized** styles use the same size/line height/tracking with heavier weight (`Medium` instead of `Regular` for display, headline, body, and title-large; `Bold` instead of `Medium` for title-medium, title-small, and label styles). [S42] [S60]

| Style | Size (sp) | Line height (sp) | Tracking (sp) | Weight (baseline / emphasized) | Source |
|---|---|---|---|---|---|
| display-large | 57 | 64 | -0.25 | 400 / 500 | S60 |
| display-medium | 45 | 52 | 0 | 400 / 500 | S60 |
| display-small | 36 | 44 | 0 | 400 / 500 | S60 |
| headline-large | 32 | 40 | 0 | 400 / 500 | S60 |
| headline-medium | 28 | 36 | 0 | 400 / 500 | S60 |
| headline-small | 24 | 32 | 0 | 400 / 500 | S60 |
| title-large | 22 | 28 | 0 | 400 / 500 | S60 |
| title-medium | 16 | 24 | 0.15 | 500 / 700 | S60 |
| title-small | 14 | 20 | 0.1 | 500 / 700 | S60 |
| body-large | 16 | 24 | 0.5 | 400 / 500 | S60 |
| body-medium | 14 | 20 | 0.25 | 400 / 500 | S60 |
| body-small | 12 | 16 | 0.4 | 400 / 500 | S60 |
| label-large | 14 | 20 | 0.1 | 500 / 700 | S60 |
| label-medium | 12 | 16 | 0.5 | 500 / 700 | S60 |
| label-small | 11 | 16 | 0.5 | 500 / 700 | S60 |

- **Emphasized styles** are added in M3 Expressive; Material components do not use them by default — swap baseline token for emphasized token (for example `md.sys.typescale.emphasized.display-large`). [S42]
- **Language height adaptation:** line height can adapt by language height category — small (base), medium (~7% taller), large (~30% taller), extra large (~100% taller); default recommendation is medium (M3 typography page recommends defaulting to medium). [S42]
- **Line-height values** shown are the English/base tokens; line heights can grow with language category. [S42] [S60]

## Spacing

Base unit: 8dp scale, `space100 = 8dp`. Compose `MeasurementTokens` implementation defaults: [S46] [S64]

| Token | Value (dp) |
|---|---|
| space0 | 0 |
| space25 | 2 |
| space50 | 4 |
| space75 | 6 |
| space100 / space125 / space150 | 8 / 10 / 12 |
| space175 / space200 | 14 / 16 |
| space250 / space300 | 20 / 24 |
| space400 / space450 | 32 / 36 |
| space500 / space600 / space700 | 40 / 48 / 56 |
| space800 / space900 | 64 / 72 |

- Nested units outside multiples of 8 (2dp, 4dp, 6dp, 10dp) are used for specific component/layout details. [S46]
- Layout compact margins: 16dp leading/trailing from the window edge. [S51]
- Density: higher density typically reduces top/bottom padding or overall height by 4dp per step (M3 says density is applied to height for some components, e.g. segmented buttons remove 4dp per step). [S52] [S8]
- Spacing is preserved when text scales up to 200% by default. [S46]

## Shape / corner radius

Ten-step shape scale (M3 text + Compose `ShapeTokens`; Expressive update added large increased, extra-large increased, extra-extra-large, and `full` as full rounding): [S45] [S62]

| Shape style | Corner radius (dp) | Compose token |
|---|---|---|
| none | 0 | CornerNone |
| extra-small | 4 | CornerExtraSmall |
| small | 8 | CornerSmall |
| medium | 12 | CornerMedium |
| large | 16 | CornerLarge |
| large increased | 20 | CornerLargeIncreased |
| extra-large | 28 | CornerExtraLarge |
| extra-large increased | 32 | CornerExtraLargeIncreased |
| extra-extra-large | 48 | CornerExtraExtraLarge |
| full | fully rounded (circle/capsule) | CornerFull (CircleShape) |

- Optical roundness for nested shapes: `outer radius - padding = inner radius` (M3 example: 48dp - 14dp = 34dp). [S45]

## Elevation

Elevation is distance along the z-axis in dp. M3 uses tonal surface color and shadows only where needed; levels 0–5 map to dp heights; resting states use levels 0–3, levels 4 and 5 are for hover/drag-type states. Compose `ElevationTokens` matches: Level0 0, Level1 1, Level2 3, Level3 6, Level4 8, Level5 12 dp. [S47] [S62]

| Level | Height (dp) | Resting components (M3) |
|---|---|---|
| 0 | 0 | App bar (not scrolled), filled/tonal/outlined buttons, button groups, filled/outlined cards, carousel, chips, full-screen dialog, extended FAB in navigation rail, FAB in navigation rail, FAB menu items, icon buttons, list, navigation rail, segmented button, docked side sheet, slider, split button, tabs |
| 1 | 1 | Banner, modal bottom sheet, elevated button, elevated card, elevated chips, modal navigation drawer, modal side sheet |
| 2 | 3 | App bar (scrolled), menu, navigation bar, rich tooltip, toolbar |
| 3 | 6 | Date pickers, modal dialogs, extended FAB, FAB, FAB menu close button, search, time pickers |
| 4 | 8 | Not assigned as a resting level (hover/drag) |
| 5 | 12 | Not assigned as a resting level |

- Hovering a FAB temporarily raises its elevation from level 3 to level 4. [S47]
- Scrims use the scrim color role at 32% opacity. [S47]
- Surface tint color is deprecated; use elevation level tokens (0–5). [S47]

## Motion

**M3 Expressive motion physics.** Two preset motion schemes: **expressive** (recommended for most situations, hero moments, key interactions; overshoots) and **standard** (utilitarian, minimal bounce). Motion uses springs with three speeds (default, fast, slow) × two types (spatial, effects). Spatial springs can change position, rotation, size, corner shape; effects springs animate color/opacity without overshoot. [S48]

Compose implementation defaults (`StandardMotionTokens` / `ExpressiveMotionTokens`; `MotionScheme.standard()` is the default in `MaterialTheme.motionScheme`; expressive is applied by expressive theme/opt-in): [S63]

| Scheme | Token | Damping ratio | Stiffness |
|---|---|---|---|
| Standard | default spatial | 0.9 | 700 |
| Standard | fast spatial | 0.9 | 1400 |
| Standard | slow spatial | 0.9 | 300 |
| Standard | default effects | 1.0 | 1600 |
| Standard | fast effects | 1.0 | 3800 |
| Standard | slow effects | 1.0 | 800 |
| Expressive | default spatial | 0.8 | 380 |
| Expressive | fast spatial | 0.6 | 800 |
| Expressive | slow spatial | 0.8 | 200 |
| Expressive | default effects | 1.0 | 1600 |
| Expressive | fast effects | 1.0 | 3800 |
| Expressive | slow effects | 1.0 | 800 |

**Legacy easing & duration system** (still used for transitions; no longer maintained after Expressive): [S49]

Emphasis curves:

| Easing | Android PathInterpolator / CSS | Source |
|---|---|---|
| Emphasized | Android `pathInterpolator(M 0,0 C 0.05, 0, 0.133333, 0.06, 0.166666, 0.4 C 0.208333, 0.82, 0.25, 1, 1, 1)`; CSS N/A (use standard fallback); Compose token `EasingEmphasizedCubicBezier = CubicBezierEasing(0.2f, 0.0f, 0.0f, 1.0f)` (implementation default) | S49, S63 |
| Emphasized decelerate | `PathInterpolator(0.05f, 0.7f, 0.1f, 1f)`; CSS `cubic-bezier(0.05, 0.7, 0.1, 1.0)` | S49, S63 |
| Emphasized accelerate | `PathInterpolator(0.3f, 0f, 0.8f, 0.15f)`; CSS `cubic-bezier(0.3, 0.0, 0.8, 0.15)` | S49, S63 |
| Standard | `PathInterpolator(0.2f, 0f, 0f, 1f)`; CSS `cubic-bezier(0.2, 0.0, 0, 1.0)` | S49, S63 |
| Standard decelerate | `PathInterpolator(0f, 0f, 0f, 1f)`; CSS `cubic-bezier(0, 0, 0, 1)` | S49, S63 |
| Standard accelerate | `PathInterpolator(0.3f, 0f, 1f, 1f)`; CSS `cubic-bezier(0.3, 0, 1, 1)` | S49, S63 |

Suggested easing/duration pairs: Emphasized 500ms (begin and end on screen); Emphasized decelerate 400ms (enter); Emphasized accelerate 200ms (exit); Standard 300ms (begin and end on screen); Standard decelerate 250ms (enter); Standard accelerate 200ms (exit). [S49]

Duration tokens (ms): short1 50, short2 100, short3 150, short4 200; medium1 250, medium2 300, medium3 350, medium4 400; long1 450, long2 500, long3 550, long4 600; extra-long1 700, extra-long2 800, extra-long3 900, extra-long4 1000. [S49] [S63]

Transition patterns: container transform, forward/backward, lateral, top level, enter/exit (within or beyond screen bounds), and skeleton loaders. [S50]

## Layout breakpoints / window size classes

M3 breakpoints (dp) and Android window size classes (S51, S54):

| Size class | Width range | Height range (Android WSC) | Panes (M3) | Navigation (M3) | Typical devices |
|---|---|---|---|---|---|
| compact | under 600dp | height < 480dp | 1 | navigation bar, modal expanded navigation rail | phone portrait |
| medium | 600–839dp | 480dp ≤ height < 900dp | 1 (recommended) or 2 | collapsed navigation rail, modal expanded navigation rail | tablet portrait, unfolded foldable portrait |
| expanded | 840–1199dp | height ≥ 900dp | 1 or 2 (recommended) | collapsed navigation rail, standard expanded navigation rail | phone landscape, tablet landscape, desktop |
| large | 1200–1599dp | — | 1 or 2 (recommended) | `[unverified]` — not confirmed against S51 | desktop |
| extra-large | 1600dp+ | — | 1 to 3 (recommended) | `[unverified]` — not confirmed against S51 | desktop, ultra-wide |

- Android window size classes use width `< 600dp`, `600dp ≤ width < 840dp`, `840dp ≤ width < 1200dp`, `1200dp ≤ width < 1600dp`, `width ≥ 1600dp`; height classes: `height < 480dp`, `480dp ≤ height < 900dp`, `height ≥ 900dp`. Size classes come from available window size, not device type, and can change during the app's lifetime. [S54]
- M3 breakpoints: Compact 600– under; Medium 600–839dp; Expanded 840–1199dp; Large 1200–1599dp; Extra-large 1600dp+. [S51]
- Common swaps: compact navigation bar → medium/expanded collapsed navigation rail; modal expanded navigation rail → standard expanded navigation rail at expanded; compact bottom sheet / full-screen dialog → menu/basic dialog at larger widths. [S51]
- Pane width reference: fixed panes at expanded breakpoint recommended 412dp; side sheets max-width 400dp; collapsed navigation rail 96dp wide (narrow minimum 80dp); expanded navigation rail minimum 220dp, maximum 360dp (see component file). [S51] [S26] [S20] [S64]

## Safe area / insets

- **Edge-to-edge:** Android 15 (API 35)+ enforces edge-to-edge when an app targets SDK 35; apps draw behind system bars and display cutouts and must handle insets. [S55]
- **WindowInsets types:** `WindowInsets.statusBars`, `navigationBars`, `captionBar`, `systemBars`, `ime`, `tappableElement`, `systemGestures`, `mandatorySystemGestures`, `displayCutout`, `waterfall`; safe composites `safeDrawing` (drawing), `safeGestures` (gesture protection), `safeContent` (both). [S55]
- **Scaffold:** Compose `Scaffold` passes `PaddingValues` from `contentWindowInsets`, default `ScaffoldDefaults.contentWindowInsets = WindowInsets.systemBarsForVisualComponents` (status/navigation bars for visual components); apply the padding to content, and use `consumeWindowInsets` when nesting. [S55] [S64]
- **M3 guidance:** keep content and interactions out of system UI areas; use bar/safety rulers aligned to usable screen edges so app bars and actionable content are not covered by status bar or gesture navigation. [S52] [S55]
- Do not hardcode status/navigation bar heights; obtain them from WindowInsets. `[unverified]` — project convention (not stated verbatim in S55). [S55]

## Interaction states (summary)

States: enabled, disabled, hover, focus, pressed, dragged. State layers use the content color at fixed opacity overlays: hover 8%, focus 10%, press 10%, drag 16%; state layer size is 40dp (interactive target sizing is in a11y.md). Disabled states do not need to meet contrast requirements; disabled components cannot be focused/dragged/pressed. [S53] [S40]
