# HIG reference (iOS, iPadOS)

> The Human Interface Guidelines are © Apple Inc. All rights reserved. These files summarize them and include wording taken from or close to the original; that material is not covered by pustack's MIT License. Not affiliated with or endorsed by Apple Inc. See `NOTICE.md` at the package root.

Summaries here are for quick lookup; the official source pages in the source table decide strength, exceptions and scope.

Apple Human Interface Guidelines (HIG) reference set for design work when HIG and Apple system components are the base design system (or the platform default on iOS/iPadOS). Checked **2026-12-22**. Source IDs `S1`–`S101` are listed below; every value in these files carries a source ID or is marked `[unverified]`.

**System / version.** Apple HIG, current English web edition on developer.apple.com (site copyright 2026; HIG publishes no single global version number). Page-level versions are captured by each page's change-log date in the source table. Latest page updates observed: App icons October 28, 2026; Live Activities and Widgets October 13, 2026; Layout and Branding September 9, 2026; Design principles June 8, 2026 (reintroduced); Liquid Glass guidance December 16, 2025. The reference covers iOS and iPadOS; component files for HIG components that exist only on other Apple platforms are included for completeness and marked not available on iOS/iPadOS.

**Status.** Reference values, not audit rules. When a product adopts HIG/system components (or they are the platform default), use these values and behavior descriptions. Units stay native (`pt`, `px`); never convert. Where HIG gives no fixed number, the files say "use system component" and name what the system component provides, rather than inventing sizes.

## How to use

| Open this | When you need |
|---|---|
| `README.md` | System version, source IDs, mapping from our common component names to HIG components, unverified list |
| `principles.md` | Apple's own design principles, iOS/iPadOS priorities, and cross-cutting HIG stances that change design decisions |
| `foundations.md` | Color roles and published RGB values, Dynamic Type styles/default sizes, spacing, shape, materials/elevation, motion, layout/size classes/safe area, image and app-icon specs |
| `components/<name>.md` | One HIG component page: purpose, use/avoid, variants, size/layout table, states, behavior, platform notes, sources. `components/` covers all 64 HIG component pages (see list below) |
| `skills/ux-accessibility/references/a11y.md` | Touch-target minimums and accessibility criteria (not duplicated in this set) |

## Component mapping — our common names to HIG

| Our common name | HIG component / mapping | File to open |
|---|---|---|
| button | Buttons (use system button: SwiftUI `Button`, UIKit `UIButton`) | `components/buttons.md` |
| icon button | No separate page; use Buttons with an SF Symbol, or a toolbar item | `components/buttons.md`, `components/toolbars.md`, `foundations.md` (SF Symbols) |
| text field | Text fields | `components/text-fields.md` |
| select / picker | Pickers; for short option lists also Pop-up buttons (flat mutually exclusive options) and Pull-down buttons (commands) | `components/pickers.md`, `components/pop-up-buttons.md`, `components/pull-down-buttons.md` |
| checkbox | None on iOS/iPadOS (HIG Toggles describes checkboxes under macOS); use a system switch in a list row, a picker, or a button that behaves like a toggle | `components/toggles.md` |
| radio | None on iOS/iPadOS (Toggles describes radio buttons under macOS); use Pickers, Segmented controls, or Pop-up buttons | `components/toggles.md`, `components/pickers.md`, `components/segmented-controls.md` |
| switch | Toggles (switch style; on iOS/iPadOS use a switch only in a list row) | `components/toggles.md` |
| slider | Sliders | `components/sliders.md` |
| chip | None; search fields support tokens for search terms (macOS has Token fields) | `components/search-fields.md`, `components/token-fields.md` |
| tabs | Tab bars for top-level navigation; Segmented controls for closely related subviews; Tab views is macOS/watchOS only | `components/tab-bars.md`, `components/segmented-controls.md`, `components/tab-views.md` |
| segmented control | Segmented controls | `components/segmented-controls.md` |
| bottom sheet | Sheets (iOS sheet presentation; in compact views popovers become sheets) | `components/sheets.md`, `components/popovers.md` |
| dialog / alert | Alerts for critical information; Action sheets for choices related to an action | `components/alerts.md`, `components/action-sheets.md` |
| full-screen modal | No standalone component page; use the full-screen modal style described in Sheets and Modality | `components/sheets.md`, `principles.md` (Modality) |
| menu / action sheet | Menus; Context menus; Pull-down buttons for commands; Pop-up buttons for exclusive choices; Action sheets for action-related choices | `components/menus.md`, `components/context-menus.md`, `components/pull-down-buttons.md`, `components/pop-up-buttons.md`, `components/action-sheets.md` |
| snackbar / toast | None; HIG has no toast/snackbar component; use inline status feedback, alerts, or notifications per Feedback | `principles.md` (Feedback), `components/alerts.md`, `components/notifications.md` |
| tooltip / popover | Popovers (wide/regular views; in compact views use a sheet); hover tooltips are macOS/visionOS only (Offering help) | `components/popovers.md`, `principles.md` |
| bottom navigation / tab bar | Tab bars | `components/tab-bars.md` |
| top app bar / navigation bar | Toolbars (the iOS navigation-specific toolbar is sometimes called a navigation bar) | `components/toolbars.md` |
| navigation drawer / rail / sidebar | Sidebars; Split views; Tab bars with sidebarAdaptable style | `components/sidebars.md`, `components/split-views.md`, `components/tab-bars.md` |
| list item | Lists and tables (rows); Collections for image-based grids; Outline views (macOS) for hierarchies | `components/lists-and-tables.md`, `components/collections.md`, `components/outline-views.md` |
| card | Boxes (grouped content with border/background); Lockups are tvOS only | `components/boxes.md`, `components/lockups.md` |
| progress indicator | Progress indicators (determinate/indeterminate, refresh control); Gauges for a value in a range | `components/progress-indicators.md`, `components/gauges.md` |
| search | Search fields; Searching pattern; search tab/toolbar/inline placement on iOS | `components/search-fields.md` |
| date / time picker | Pickers (date picker styles: compact, inline, wheels, automatic; modes: date, time, date and time, countdown timer) | `components/pickers.md` |
| badge | No standalone page; Notifications > Badging (app icon badge) and Tab bars (badge on a tab) | `components/notifications.md`, `components/tab-bars.md` |
| avatar | None; use Image views or system-provided imagery where contact imagery is needed | `components/image-views.md` |
| divider | None; system Separator / Opaque separator colors are defined in Color | `foundations.md` (Color) |
| data table | Lists and tables (multicolumn tables) | `components/lists-and-tables.md` |
| carousel | None; use Collections or Scroll views with Page controls for page-by-page browsing | `components/collections.md`, `components/scroll-views.md`, `components/page-controls.md` |

## Official sources (checked 2026-12-22)

All URLs are official Apple sources on `developer.apple.com`. `Platforms` is the `supported-platforms` metadata published in each page's JSON (`ios,ipados` = available on iOS and iPadOS). `Version` is the latest change-log date captured from the page (or its `alert-date` when no table was present).

| ID | Page | URL | Platforms | Version |
|---|---|---|---|---|
| S1 | Human Interface Guidelines (index) | https://developer.apple.com/design/human-interface-guidelines/ | — | — |
| S2 | Design principles | https://developer.apple.com/design/human-interface-guidelines/design-principles | — | June 8, 2026 |
| S3 | Designing for iOS | https://developer.apple.com/design/human-interface-guidelines/designing-for-ios | — | — |
| S4 | Designing for iPadOS | https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados | — | — |
| S5 | Color | https://developer.apple.com/design/human-interface-guidelines/color | ios,ipados,macos,tvos,visionos,watchos | December 16, 2025 |
| S6 | Typography | https://developer.apple.com/design/human-interface-guidelines/typography | ios,ipados,macos,tvos,visionos,watchos | December 16, 2025 |
| S7 | Layout | https://developer.apple.com/design/human-interface-guidelines/layout | ios,ipados,macos,tvos,visionos,watchos | September 9, 2026 |
| S8 | Materials | https://developer.apple.com/design/human-interface-guidelines/materials | ios,ipados,macos,tvos,visionos,watchos | September 9, 2025 |
| S9 | Motion | https://developer.apple.com/design/human-interface-guidelines/motion | ios,ipados,macos,tvos,visionos,watchos | September 9, 2025 |
| S10 | Dark Mode | https://developer.apple.com/design/human-interface-guidelines/dark-mode | ios,ipados,macos,tvos | August 6, 2024 |
| S11 | Accessibility | https://developer.apple.com/design/human-interface-guidelines/accessibility | ios,ipados,macos,tvos,visionos,watchos | June 9, 2025 |
| S12 | Branding | https://developer.apple.com/design/human-interface-guidelines/branding | ios,ipados,macos,tvos,visionos,watchos | September 9, 2026 |
| S13 | Icons | https://developer.apple.com/design/human-interface-guidelines/icons | ios,ipados,macos,tvos,visionos,watchos | June 9, 2025 |
| S14 | Images | https://developer.apple.com/design/human-interface-guidelines/images | ios,ipados,macos,tvos,visionos,watchos | December 16, 2025 |
| S15 | SF Symbols | https://developer.apple.com/design/human-interface-guidelines/sf-symbols | ios,ipados,macos,tvos,visionos,watchos | July 28, 2025 |
| S16 | App icons | https://developer.apple.com/design/human-interface-guidelines/app-icons | ios,ipados,macos,tvos,visionos,watchos | October 28, 2026 |
| S17 | Writing | https://developer.apple.com/design/human-interface-guidelines/writing | ios,ipados,macos,tvos,visionos,watchos | December 16, 2025 |
| S18 | Modality | https://developer.apple.com/design/human-interface-guidelines/modality | ios,ipados,macos,tvos,visionos,watchos | December 5, 2023 |
| S19 | Feedback | https://developer.apple.com/design/human-interface-guidelines/feedback | ios,ipados,macos,tvos,visionos,watchos | — |
| S20 | Loading | https://developer.apple.com/design/human-interface-guidelines/loading | ios,ipados,macos,tvos,visionos,watchos | June 9, 2025 |
| S21 | Searching | https://developer.apple.com/design/human-interface-guidelines/searching | ios,ipados,macos,tvos,visionos,watchos | June 8, 2026 |
| S22 | Entering data | https://developer.apple.com/design/human-interface-guidelines/entering-data | ios,ipados,macos,tvos,visionos,watchos | June 21, 2023 |
| S23 | Onboarding | https://developer.apple.com/design/human-interface-guidelines/onboarding | ios,ipados,macos,tvos,visionos,watchos | June 10, 2024 |
| S24 | Settings | https://developer.apple.com/design/human-interface-guidelines/settings | ios,ipados,macos,tvos,visionos,watchos | June 10, 2024 |
| S25 | Undo and redo | https://developer.apple.com/design/human-interface-guidelines/undo-and-redo | ios,ipados,macos,visionos | — |
| S26 | Drag and drop | https://developer.apple.com/design/human-interface-guidelines/drag-and-drop | ios,ipados,macos,visionos | October 24, 2023 |
| S27 | Launching | https://developer.apple.com/design/human-interface-guidelines/launching | ios,ipados,macos,tvos,visionos,watchos | June 10, 2024 |
| S28 | Playing haptics | https://developer.apple.com/design/human-interface-guidelines/playing-haptics | ios,ipados,macos,tvos,visionos,watchos | May 7, 2024 |
| S29 | Managing notifications | https://developer.apple.com/design/human-interface-guidelines/managing-notifications | ios,ipados,macos,tvos,visionos,watchos | — |
| S30 | Going full screen | https://developer.apple.com/design/human-interface-guidelines/going-full-screen | ios,ipados,macos | June 9, 2025 |
| S31 | Multitasking | https://developer.apple.com/design/human-interface-guidelines/multitasking | ios,ipados,macos,tvos,visionos | June 9, 2025 |
| S32 | Offering help | https://developer.apple.com/design/human-interface-guidelines/offering-help | ios,ipados,macos,tvos,visionos,watchos | December 5, 2023 |
| S33 | Collaboration and sharing | https://developer.apple.com/design/human-interface-guidelines/collaboration-and-sharing | ios,ipados,macos,visionos,watchos | December 5, 2023 |
| S34 | File management | https://developer.apple.com/design/human-interface-guidelines/file-management | ios,ipados,macos,tvos,visionos,watchos | June 10, 2024 |
| S35 | Inclusion | https://developer.apple.com/design/human-interface-guidelines/inclusion | ios,ipados,macos,tvos,visionos,watchos | — |
| S36 | Privacy | https://developer.apple.com/design/human-interface-guidelines/privacy | ios,ipados,macos,tvos,visionos,watchos | June 21, 2023 |
| S37 | Right to left | https://developer.apple.com/design/human-interface-guidelines/right-to-left | ios,ipados,macos,tvos,visionos,watchos | — |
| S38 | Charts | https://developer.apple.com/design/human-interface-guidelines/charts | ios,ipados,macos,tvos,visionos,watchos | September 23, 2022 |
| S39 | Image views | https://developer.apple.com/design/human-interface-guidelines/image-views | ios,ipados,macos,tvos,visionos,watchos | June 21, 2023 |
| S40 | Text views | https://developer.apple.com/design/human-interface-guidelines/text-views | ios,ipados,macos,tvos,visionos,watchos | June 5, 2023 |
| S41 | Web views | https://developer.apple.com/design/human-interface-guidelines/web-views | ios,ipados,macos,visionos | — |
| S42 | Boxes | https://developer.apple.com/design/human-interface-guidelines/boxes | ios,ipados,macos,visionos | — |
| S43 | Collections | https://developer.apple.com/design/human-interface-guidelines/collections | ios,ipados,macos,tvos,visionos | — |
| S44 | Column views | https://developer.apple.com/design/human-interface-guidelines/column-views | macos | — |
| S45 | Disclosure controls | https://developer.apple.com/design/human-interface-guidelines/disclosure-controls | ios,ipados,macos,visionos | — |
| S46 | Labels | https://developer.apple.com/design/human-interface-guidelines/labels | ios,ipados,macos,tvos,visionos,watchos | June 5, 2023 |
| S47 | Lists and tables | https://developer.apple.com/design/human-interface-guidelines/lists-and-tables | ios,ipados,macos,tvos,visionos,watchos | June 21, 2023 |
| S48 | Lockups | https://developer.apple.com/design/human-interface-guidelines/lockups | tvos | — |
| S49 | Outline views | https://developer.apple.com/design/human-interface-guidelines/outline-views | macos | — |
| S50 | Split views | https://developer.apple.com/design/human-interface-guidelines/split-views | ios,ipados,macos,tvos,visionos,watchos | June 9, 2025 |
| S51 | Tab views | https://developer.apple.com/design/human-interface-guidelines/tab-views | macos,watchos | June 5, 2023 |
| S52 | Activity views | https://developer.apple.com/design/human-interface-guidelines/activity-views | ios,ipados,visionos | — |
| S53 | Buttons | https://developer.apple.com/design/human-interface-guidelines/buttons | ios,ipados,macos,tvos,visionos,watchos | December 16, 2025 |
| S54 | Context menus | https://developer.apple.com/design/human-interface-guidelines/context-menus | ios,ipados,macos,tvos,visionos | December 5, 2023 |
| S55 | Dock menus | https://developer.apple.com/design/human-interface-guidelines/dock-menus | macos | — |
| S56 | Edit menus | https://developer.apple.com/design/human-interface-guidelines/edit-menus | ios,ipados,macos,visionos | June 21, 2023 |
| S57 | Home Screen quick actions | https://developer.apple.com/design/human-interface-guidelines/home-screen-quick-actions | ios,ipados | — |
| S58 | Menus | https://developer.apple.com/design/human-interface-guidelines/menus | ios,ipados,macos,tvos,visionos,watchos | June 8, 2026 |
| S59 | Ornaments | https://developer.apple.com/design/human-interface-guidelines/ornaments | visionos | February 2, 2024 |
| S60 | Pop-up buttons | https://developer.apple.com/design/human-interface-guidelines/pop-up-buttons | ios,ipados,macos,visionos | October 24, 2023 |
| S61 | Pull-down buttons | https://developer.apple.com/design/human-interface-guidelines/pull-down-buttons | ios,ipados,macos,visionos | September 14, 2022 |
| S62 | The menu bar | https://developer.apple.com/design/human-interface-guidelines/the-menu-bar | ipados,macos | June 9, 2025 |
| S63 | Toolbars | https://developer.apple.com/design/human-interface-guidelines/toolbars | ios,ipados,macos,tvos,visionos,watchos | December 16, 2025 |
| S64 | Path controls | https://developer.apple.com/design/human-interface-guidelines/path-controls | macos | — |
| S65 | Search fields | https://developer.apple.com/design/human-interface-guidelines/search-fields | ios,ipados,macos,tvos,visionos,watchos | June 8, 2026 |
| S66 | Sidebars | https://developer.apple.com/design/human-interface-guidelines/sidebars | ios,ipados,macos,tvos,visionos | June 8, 2026 |
| S67 | Tab bars | https://developer.apple.com/design/human-interface-guidelines/tab-bars | ios,ipados,macos,tvos,visionos | June 8, 2026 |
| S68 | Token fields | https://developer.apple.com/design/human-interface-guidelines/token-fields | macos | — |
| S69 | Action sheets | https://developer.apple.com/design/human-interface-guidelines/action-sheets | ios,ipados,macos,tvos,watchos | — |
| S70 | Alerts | https://developer.apple.com/design/human-interface-guidelines/alerts | ios,ipados,macos,tvos,visionos,watchos | February 2, 2024 |
| S71 | Page controls | https://developer.apple.com/design/human-interface-guidelines/page-controls | ios,ipados,tvos,visionos,watchos | June 21, 2023 |
| S72 | Panels | https://developer.apple.com/design/human-interface-guidelines/panels | macos | — |
| S73 | Popovers | https://developer.apple.com/design/human-interface-guidelines/popovers | ios,ipados,macos,visionos | — |
| S74 | Scroll views | https://developer.apple.com/design/human-interface-guidelines/scroll-views | ios,ipados,macos,tvos,visionos,watchos | June 8, 2026 |
| S75 | Sheets | https://developer.apple.com/design/human-interface-guidelines/sheets | ios,ipados,macos,tvos,visionos,watchos | March 24, 2026 |
| S76 | Windows | https://developer.apple.com/design/human-interface-guidelines/windows | ipados,macos,visionos | June 9, 2025 |
| S77 | Color wells | https://developer.apple.com/design/human-interface-guidelines/color-wells | ios,ipados,macos,visionos | — |
| S78 | Combo boxes | https://developer.apple.com/design/human-interface-guidelines/combo-boxes | macos | — |
| S79 | Digit entry views | https://developer.apple.com/design/human-interface-guidelines/digit-entry-views | tvos | — |
| S80 | Image wells | https://developer.apple.com/design/human-interface-guidelines/image-wells | macos | — |
| S81 | Pickers | https://developer.apple.com/design/human-interface-guidelines/pickers | ios,ipados,macos,tvos,visionos,watchos | June 5, 2023 |
| S82 | Segmented controls | https://developer.apple.com/design/human-interface-guidelines/segmented-controls | ios,ipados,macos,tvos,visionos | June 21, 2023 |
| S83 | Sliders | https://developer.apple.com/design/human-interface-guidelines/sliders | ios,ipados,macos,visionos,watchos | June 21, 2023 |
| S84 | Steppers | https://developer.apple.com/design/human-interface-guidelines/steppers | ios,ipados,macos,visionos | — |
| S85 | Text fields | https://developer.apple.com/design/human-interface-guidelines/text-fields | ios,ipados,macos,tvos,visionos,watchos | June 5, 2023 |
| S86 | Toggles | https://developer.apple.com/design/human-interface-guidelines/toggles | ios,ipados,macos,tvos,visionos,watchos | March 29, 2024 |
| S87 | Virtual keyboards | https://developer.apple.com/design/human-interface-guidelines/virtual-keyboards | ios,ipados,tvos,visionos,watchos | June 9, 2025 |
| S88 | Activity rings | https://developer.apple.com/design/human-interface-guidelines/activity-rings | ios,ipados,watchos | March 29, 2024 |
| S89 | Gauges | https://developer.apple.com/design/human-interface-guidelines/gauges | ios,ipados,macos,visionos,watchos | September 23, 2022 |
| S90 | Progress indicators | https://developer.apple.com/design/human-interface-guidelines/progress-indicators | ios,ipados,macos,tvos,visionos,watchos | September 12, 2023 |
| S91 | Rating indicators | https://developer.apple.com/design/human-interface-guidelines/rating-indicators | macos | September 23, 2022 |
| S92 | App Shortcuts | https://developer.apple.com/design/human-interface-guidelines/app-shortcuts | ios,ipados,visionos,watchos | June 8, 2026 |
| S93 | Complications | https://developer.apple.com/design/human-interface-guidelines/complications | watchos | October 24, 2023 |
| S94 | Controls | https://developer.apple.com/design/human-interface-guidelines/controls | ios,ipados,macos | June 10, 2024 |
| S95 | Live Activities | https://developer.apple.com/design/human-interface-guidelines/live-activities | ios,ipados,macos,watchos | October 13, 2026 |
| S96 | Notifications | https://developer.apple.com/design/human-interface-guidelines/notifications | ios,ipados,macos,tvos,visionos,watchos | October 24, 2023 |
| S97 | Snippets | https://developer.apple.com/design/human-interface-guidelines/snippets | ios,ipados,macos | June 8, 2026 |
| S98 | Status bars | https://developer.apple.com/design/human-interface-guidelines/status-bars | ios,ipados | — |
| S99 | Top Shelf | https://developer.apple.com/design/human-interface-guidelines/top-shelf | tvos | — |
| S100 | Watch faces | https://developer.apple.com/design/human-interface-guidelines/watch-faces | watchos | — |
| S101 | Widgets | https://developer.apple.com/design/human-interface-guidelines/widgets | ios,ipados,macos,watchos,visionos | October 13, 2026 |

## Official component list covered

All 64 HIG component pages in the HIG Components section are covered as files in `components/` (kebab-case slugs):

`charts`, `image-views`, `text-views`, `web-views`, `boxes`, `collections`, `column-views`, `disclosure-controls`, `labels`, `lists-and-tables`, `lockups`, `outline-views`, `split-views`, `tab-views`, `activity-views`, `buttons`, `context-menus`, `dock-menus`, `edit-menus`, `home-screen-quick-actions`, `menus`, `ornaments`, `pop-up-buttons`, `pull-down-buttons`, `the-menu-bar`, `toolbars`, `path-controls`, `search-fields`, `sidebars`, `tab-bars`, `token-fields`, `action-sheets`, `alerts`, `page-controls`, `panels`, `popovers`, `scroll-views`, `sheets`, `windows`, `color-wells`, `combo-boxes`, `digit-entry-views`, `image-wells`, `pickers`, `segmented-controls`, `sliders`, `steppers`, `text-fields`, `toggles`, `virtual-keyboards`, `activity-rings`, `gauges`, `progress-indicators`, `rating-indicators`, `app-shortcuts`, `complications`, `controls`, `live-activities`, `notifications`, `snippets`, `status-bars`, `top-shelf`, `watch-faces`, `widgets`

Components not available on iOS/iPadOS (files exist, marked not available): Column views, Lockups, Outline views, Tab views, Dock menus, Ornaments, Path controls, Token fields, Panels, Combo boxes, Digit entry views, Image wells, Rating indicators, Complications, Top Shelf, Watch faces.

## Not covered / unverified

- **Fixed component dimensions.** HIG rarely publishes fixed pt sizes for iOS/iPadOS components. Component files say "use system component"; specific heights (for example tab bar or navigation bar height) are `[unverified]` — HIG publishes no number, so no convention value is asserted.
- **Spacing scale / margins.** No numeric spacing scale or fixed layout margins are published in HIG Layout; use system layout guides, margins, and safe areas. `[unverified]` for any fixed spacing token.
- **Corner radii / shadow elevation.** No numeric corner-radius or shadow/elevation scale for iOS/iPadOS controls is published. `[unverified]`; shapes and depth come from system components/materials.
- **Motion durations and easing.** HIG Motion gives criteria (purposeful, brief, optional, cancellable, honor Reduce Motion) but no duration/easing values. `[unverified]`.
- **Layout breakpoints and safe-area insets.** HIG defines compact/regular size classes and safe areas, not numeric breakpoints or inset values; these vary by device/window/multitasking. `[unverified]`.
- **Touch targets and contrast ratios.** Deliberately not duplicated here; see `skills/ux-accessibility/references/a11y.md`.
- **Components absent from HIG.** Checkbox, radio button, chip, snackbar/toast, avatar, divider, carousel, and a dedicated date/time picker page do not exist as separate iOS/iPadOS HIG component pages. Mapping table says none/nearest system component; nothing was invented.
- **Other Apple platforms.** tvOS, watchOS, macOS, and visionOS platform notes are summarized only where the official page states them; they are not collected as design references for those platforms. Components exclusive to those platforms are included as short files for list completeness.
- **Web/HTML access.** Values were collected from Apple's official HIG page JSON (`developer.apple.com/tutorials/data/design/human-interface-guidelines/<page>.json`) and the public HTML pages; the JSON is the machine-readable source behind the same official pages. No third-party sources were used.
