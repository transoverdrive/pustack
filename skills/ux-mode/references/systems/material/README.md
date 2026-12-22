# Material 3 reference (Android)

Summaries here are for quick lookup; the official source pages in the source table decide strength, exceptions and scope.

Material Design 3 (Material 3 / M3) reference set for design work when Material 3 is the base design system or the Android platform default. Checked **2026-12-22**. Source IDs `S1`–`S65` are listed below; every value in these files carries a source ID or is marked `[unverified]`.

**System / generation.** Material 3, including the **M3 Expressive** update (introduced May 2025). The two generations differ on many components: Expressive replaces baseline navigation bar and navigation drawer with flexible navigation bar / expanded navigation rail, deprecates segmented buttons in favor of connected button groups, replaces medium/large app bars with medium flexible / large flexible, adds vertical menus, loading indicator, scroll fields, FAB menu, split button, button groups, toolbars, and adds emphasized type styles and the motion-physics (spring) system. Where they differ, files label `M3 baseline` and `M3 Expressive` separately.

**Versions captured.**
- `m3.material.io` content export: `carbonVersion 2026-12-17_12-20-16` (fetched 2026-12-22; page-level `updatedTimestamp` recorded in the source table).
- Jetpack Compose `androidx.compose.material3`: `androidx-main` snapshot at commit `bbdbff0efed3972f815d09641354bc244292cc9a` (2026-12-21; fetched 2026-12-22). Token files carry generated `VERSION: 41.1.19` (component tokens) and `v0_210` (color tokens). Latest published versions in Google Maven metadata (`lastUpdated 20261216170913`): stable `1.5.0`, latest `1.6.0-alpha03`.
- Material Color Utilities: `main` at commit `e7dd2e6b54aa20d9a820aa11598a020e04ff9aa1` (2026-12-10).
- Android Developers Compose guides and Window Size Classes: checked 2026-12-22 (docs publish no version number).

**Status.** Reference values, not audit rules. When a product adopts Material 3 (or it is the Android platform default), use these values and behavior descriptions. Units stay native (`dp`, `sp`); never convert. Spec values (m3.material.io design specs) and implementation defaults (Compose Material3 source) are labelled separately where they differ. Touch-target minimums are **not duplicated** here; see `skills/ux-accessibility/references/a11y.md`.

## How to use

| Open this | When you need |
|---|---|
| `README.md` | Generation/version, source IDs, mapping from our common component names to M3 components, unverified list |
| `principles.md` | M3's own principles and cross-cutting stances that change design decisions |
| `foundations.md` | Color roles (full list with baseline light/dark values), type scale, spacing, shape, elevation, motion, breakpoints, safe area/insets, interaction states |
| `components/<name>.md` | One M3 component: purpose, use/avoid, variants, size/layout table, states, behavior, platform notes, sources |
| `skills/ux-accessibility/references/a11y.md` | Touch-target minimums and accessibility criteria (not duplicated in this set) |

## Component mapping — our common names to Material 3

| Our common name | M3 component / mapping | File to open |
|---|---|---|
| button | Buttons (common buttons: elevated, filled, tonal, outlined, text; sizes XS–XL; default and toggle variants) | `components/buttons.md` |
| icon button | Icon buttons (default and toggle; filled, tonal, outlined, standard; XS–XL; narrow/default/wide) | `components/icon-buttons.md` |
| text field | Text fields (filled and outlined); Scroll fields for numeric wheel-style input | `components/text-fields.md`, `components/scroll-fields.md` |
| select / picker | None named "select": Menus (dropdown/exposed dropdown), Chips (filter/input), Radio buttons, Date pickers, Time pickers | `components/menus.md`, `components/chips.md`, `components/radio-button.md`, `components/date-pickers.md`, `components/time-pickers.md` |
| checkbox | Checkbox (selected, unselected, indeterminate, error) | `components/checkbox.md` |
| radio | Radio button | `components/radio-button.md` |
| switch | Switch | `components/switch.md` |
| slider | Sliders (standard, centered, range; XS–XL; horizontal/vertical; stops; inset icon) | `components/sliders.md` |
| chip | Chips (filter, input; baseline assist/suggestion; people chips) | `components/chips.md` |
| tabs | Tabs (primary and secondary) | `components/tabs.md` |
| segmented control | Segmented buttons (M3 baseline; no longer recommended in Expressive) or connected button group (Expressive replacement) | `components/button-groups.md`, `components/segmented-buttons.md` |
| bottom sheet | Bottom sheets (standard and modal) | `components/bottom-sheets.md` |
| dialog / alert | Dialogs (basic and full-screen); Compose `AlertDialog` is the basic dialog API | `components/dialogs.md` |
| full-screen modal | Full-screen dialog variant of Dialogs | `components/dialogs.md` |
| menu / action sheet | Menus (vertical, baseline), FAB menu, bottom sheets for long action lists | `components/menus.md`, `components/fab-menu.md`, `components/bottom-sheets.md` |
| snackbar / toast | Snackbar | `components/snackbar.md` |
| tooltip / popover | Tooltips (plain and rich); Menus for popover-style action surfaces | `components/tooltips.md`, `components/menus.md` |
| bottom navigation / tab bar | Navigation bar (flexible; baseline) on compact/medium; Navigation rail on medium+; Tabs for peer content | `components/navigation-bar.md`, `components/navigation-rail.md`, `components/tabs.md` |
| top app bar / navigation bar | App bars (search, small, medium flexible, large flexible); Toolbars (docked/floating) for action rows | `components/app-bars.md`, `components/toolbars.md` |
| navigation drawer / rail / sidebar | Navigation rail (collapsed/expanded; expanded replaces drawer), Navigation drawer (baseline, no longer recommended), Side sheets | `components/navigation-rail.md`, `components/navigation-drawer.md`, `components/side-sheets.md` |
| list item | Lists (list items: standard/segmented; heights 56/72/88dp) | `components/lists.md` |
| card | Cards (elevated, filled, outlined) | `components/cards.md` |
| progress indicator | Progress indicators (linear/circular; determinate/indeterminate; flat/wavy); Loading indicator | `components/progress-indicators.md`, `components/loading-indicator.md` |
| search | Search (search bar + search view; contained/divided; docked/full-screen) | `components/search.md` |
| date / time picker | Date pickers (docked, modal, modal input); Time pickers (scroll, input, dial) | `components/date-pickers.md`, `components/time-pickers.md` |
| badge | Badges (small and large) | `components/badges.md` |
| avatar | None — no standalone M3 component. Use an image/icon in supported slots (app bar, list leading slot, chip avatar); see files | `components/app-bars.md`, `components/lists.md`, `components/chips.md` |
| divider | Divider (full-width, inset, middle-inset, vertical) | `components/divider.md` |
| data table | None — M3 component catalog has no data table component [unverified: not in S1] | — |
| carousel | Carousel (multi-browse, uncontained, uncontained multi-aspect ratio, hero, center-aligned hero, full-screen) | `components/carousel.md` |

## Components produced (official m3.material.io component catalog)

`app-bars`, `badges`, `bottom-sheets`, `button-groups`, `buttons`, `cards`, `carousel`, `checkbox`, `chips`, `date-pickers`, `dialogs`, `divider`, `extended-fab`, `fab`, `fab-menu`, `icon-buttons`, `lists`, `loading-indicator`, `menus`, `navigation-bar`, `navigation-drawer`, `navigation-rail`, `progress-indicators`, `radio-button`, `scroll-fields`, `search`, `segmented-buttons`, `side-sheets`, `sliders`, `snackbar`, `split-button`, `switch`, `tabs`, `text-fields`, `time-pickers`, `toolbars`, `tooltips`.

`components/all-buttons` on the M3 site is an overview hub, not a separate component; its button guidance lives in `components/buttons.md`.

## Not covered / unverified

- **No M3 component page / not covered:** avatar, data table (see mapping), pull-to-refresh, swipe-to-dismiss. Pull-to-refresh and swipe-to-dismiss exist as Compose/Android patterns (`S57`) but have no m3.material.io component page in the 2026-12-17 export.
- **Spec values shown only as measurement images:** on some component pages (e.g., button size diagrams, date picker measurement images, progress indicator size diagrams, navigation rail/bar diagrams), detailed numeric measurements are in images rather than machine-readable text. Where a value could not be read from text or code, it is marked `[unverified]`; implementation values come from Compose tokens (`S64`), labelled "Compose default".
- **Component behaviors not published in M3 text or Compose source** (e.g., exact keyboard maps for every component, exact haptics) are marked `[unverified]` or omitted.
- **Non-Android platform specifics** (web, Flutter, MDC-Android differences) are covered only where the M3 pages state them; otherwise Android/Compose is the reference platform.
- **M3 baseline values deprecated in Expressive** are included as baseline and marked not recommended per the M3 pages.
- **Exact text of official measurement images** was not OCR'd; numbers are from the M3 text tables (where present), Compose token source, or Android Compose guide pages.

## Official sources (checked 2026-12-22)

All URLs are official Google/Android sources: `m3.material.io`, `developer.android.com`, `github.com/androidx/androidx`, `github.com/material-foundation/material-color-utilities`, and `dl.google.com`. M3 component pages include tabs Overview / Specs / Guidelines / Accessibility; content was read from the site's published content export (`carbonVersion 2026-12-17_12-20-16`) behind the same URLs.

| ID | Page / artifact | URL | Page updated (m3 export) |
|---|---|---|---|
| S1 | Material 3 components index | https://m3.material.io/components | 2026-11-17 |
| S2 | Buttons | https://m3.material.io/components/buttons/overview | 2026-12-08 |
| S3 | Button groups | https://m3.material.io/components/button-groups/overview | 2026-09-16 |
| S4 | FABs | https://m3.material.io/components/floating-action-button/overview | 2026-12-02 |
| S5 | Extended FABs | https://m3.material.io/components/extended-fab/overview | 2026-07-27 |
| S6 | FAB menu | https://m3.material.io/components/fab-menu/overview | 2026-07-17 |
| S7 | Icon buttons | https://m3.material.io/components/icon-buttons/overview | 2026-07-17 |
| S8 | Segmented buttons | https://m3.material.io/components/segmented-buttons/overview | 2026-09-16 |
| S9 | Split buttons | https://m3.material.io/components/split-button/overview | 2026-09-08 |
| S10 | Toolbars | https://m3.material.io/components/toolbars/overview | 2026-07-28 |
| S11 | Bottom sheets | https://m3.material.io/components/bottom-sheets/overview | 2026-12-03 |
| S12 | Cards | https://m3.material.io/components/cards/overview | 2026-07-24 |
| S13 | Carousel | https://m3.material.io/components/carousel/overview | 2026-11-23 |
| S14 | Chips | https://m3.material.io/components/chips/overview | 2026-12-08 |
| S15 | Dialogs | https://m3.material.io/components/dialogs/overview | 2026-07-28 |
| S16 | Divider | https://m3.material.io/components/divider/overview | 2026-12-03 |
| S17 | Menus | https://m3.material.io/components/menus/overview | 2026-11-23 |
| S18 | Navigation bar | https://m3.material.io/components/navigation-bar/overview | 2026-08-18 |
| S19 | Navigation drawer | https://m3.material.io/components/navigation-drawer/overview | 2026-07-30 |
| S20 | Navigation rail | https://m3.material.io/components/navigation-rail/overview | 2026-07-24 |
| S21 | Loading indicator | https://m3.material.io/components/loading-indicator/overview | 2026-07-29 |
| S22 | Progress indicators | https://m3.material.io/components/progress-indicators/overview | 2026-07-29 |
| S23 | Radio button | https://m3.material.io/components/radio-button/overview | 2026-08-04 |
| S24 | Scroll fields | https://m3.material.io/components/scroll-fields/overview | 2026-11-17 |
| S25 | Search | https://m3.material.io/components/search/overview | 2026-12-14 |
| S26 | Side sheets | https://m3.material.io/components/side-sheets/overview | 2026-07-28 |
| S27 | Sliders | https://m3.material.io/components/sliders/overview | 2026-07-17 |
| S28 | Switch | https://m3.material.io/components/switch/overview | 2026-07-17 |
| S29 | Text fields | https://m3.material.io/components/text-fields/overview | 2026-12-09 |
| S30 | Tooltips | https://m3.material.io/components/tooltips/overview | 2026-12-03 |
| S31 | App bars | https://m3.material.io/components/app-bars/overview | 2026-07-24 |
| S32 | Lists | https://m3.material.io/components/lists/overview | 2026-12-08 |
| S33 | Badges | https://m3.material.io/components/badges/overview | 2026-07-17 |
| S34 | Tabs | https://m3.material.io/components/tabs/overview | 2026-12-02 |
| S35 | Checkbox | https://m3.material.io/components/checkbox/overview | 2026-08-12 |
| S36 | Date pickers | https://m3.material.io/components/date-pickers/overview | 2026-10-22 |
| S37 | Time pickers | https://m3.material.io/components/time-pickers/overview | 2026-11-23 |
| S38 | Snackbar | https://m3.material.io/components/snackbar/overview | 2026-11-23 |
| S39 | Foundations overview (accessibility principles, assistive technology) | https://m3.material.io/foundations/overview | 2026-07-17 |
| S40 | Designing (contrast, structure, flow, target sizes) | https://m3.material.io/foundations/designing/overview | 2026-07-17 |
| S41 | Usability (M3 Expressive tactics) | https://m3.material.io/foundations/usability/overview | 2026-07-17 |
| S42 | Typography | https://m3.material.io/styles/typography/overview | 2026-11-23 |
| S43 | Color system | https://m3.material.io/styles/color/system/overview | 2026-09-25 |
| S44 | Color roles | https://m3.material.io/styles/color/roles | 2026-07-27 |
| S45 | Shape | https://m3.material.io/styles/shape/overview | 2026-07-17 |
| S46 | Spacing | https://m3.material.io/styles/spacing/overview | 2026-07-17 |
| S47 | Elevation | https://m3.material.io/styles/elevation/overview | 2026-12-01 |
| S48 | Motion physics system overview | https://m3.material.io/styles/motion/overview | 2026-07-17 |
| S49 | Motion easing and duration (tokens & specs) | https://m3.material.io/styles/motion/easing-and-duration/tokens-specs | 2026-12-09 |
| S50 | Motion transitions | https://m3.material.io/styles/motion/transitions/transition-patterns | 2026-07-17 |
| S51 | Layout breakpoints | https://m3.material.io/foundations/layout/breakpoints/overview | 2026-12-15 |
| S52 | Layout grids and spacing (rulers, density) | https://m3.material.io/foundations/layout/grids-spacing/overview | 2026-12-14 |
| S53 | Interaction states (state layers) | https://m3.material.io/foundations/interaction/states/overview | 2026-07-17 |
| S54 | Window size classes (Android Developers) | https://developer.android.com/develop/ui/compose/layouts/adaptive/window-size-classes | — |
| S55 | Window insets / edge-to-edge (Android Developers) | https://developer.android.com/develop/ui/compose/layouts/insets | — |
| S56 | Material Design 3 in Compose (Android Developers) | https://developer.android.com/develop/ui/compose/designsystems/material3 | — |
| S57 | Compose component guides (Android Developers) | https://developer.android.com/develop/ui/compose/components | — |
| S58 | Material Color Utilities README | https://github.com/material-foundation/material-color-utilities | 2026-12-10 |
| S59 | Material Color Utilities concepts: Dynamic Color Scheme, Color terms | https://github.com/material-foundation/material-color-utilities/blob/main/concepts/dynamic_color_scheme.md | 2026-12-10 |
| S60 | Compose Material3 Typography & TypeScaleTokens | https://github.com/androidx/androidx/blob/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/TypeScaleTokens.kt | 2026-12-22 (main) |
| S61 | Compose Material3 color tokens (ColorLightTokens, ColorDarkTokens, PaletteTokens, ColorScheme) | https://github.com/androidx/androidx/blob/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/ColorLightTokens.kt | 2026-12-22 (main) |
| S62 | Compose Material3 ShapeTokens & ElevationTokens | https://github.com/androidx/androidx/blob/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/ShapeTokens.kt | 2026-12-22 (main) |
| S63 | Compose Material3 motion tokens & MotionScheme | https://github.com/androidx/androidx/blob/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/MotionTokens.kt | 2026-12-22 (main) |
| S64 | Compose Material3 component tokens and defaults (androidx-main) | https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 | 2026-12-22 (main) |
| S65 | Compose Material3 Maven metadata (published versions) | https://dl.google.com/android/maven2/androidx/compose/material3/material3/maven-metadata.xml | lastUpdated 2026-12-16 |
