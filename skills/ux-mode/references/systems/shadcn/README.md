# shadcn/ui reference (web: React + Tailwind CSS v4)

Usage comes from the official docs bundled in `docs/`; the files in `components/` add selection notes, values, and corrections.

## Official docs (bundled, unmodified)

- `docs/shadcn/<name>.mdx`: shadcn/ui docs at commit `b37b8de8`. `docs/base-ui/<name>.mdx`: docs of the Base UI primitives those components use, v1.6.0. Both are MIT licensed; the license files are in each folder. Do not edit them; replace them when the version changes.
- Before building a component, read its shadcn doc, then the Base UI doc for behavior, naming, and accessibility, then the file in `components/`. Open only the components you use.
- If they disagree, follow the installed component source first, then the correction in `components/`, then the docs. If the project has a different shadcn/ui or Base UI version, check the docs for that version.
- `<ComponentPreview name="x" />` in the shadcn docs stands for example code that is not bundled: `https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/examples/base/x.tsx`. `<Types…>` and `<Demo…>` in the Base UI docs stand for API tables and demos that are not bundled; the prop types are in the installed `@base-ui/react` package.
- Lines in `components/` that cite Base UI come from the live docs checked 2026-12-22. Some of that guidance is newer than the bundled v1.6.0 docs and is not in them.
- Ignore the installation steps for other bases, the changelogs, and page metadata.

Where the shadcn docs do not match their own source or leave a gap (details in the component files):

| Docs | Correction |
|---|---|
| Navigation Menu composition puts `NavigationMenuIndicator` outside an item | It throws an error there; place it inside a `NavigationMenuItem` |
| The Select example shows `FieldLabel` without `htmlFor` | The label is not tied to the control; match `htmlFor` to the `id` on `SelectTrigger`, as the Field docs do for inputs |
| Combobox uses `itemToStringValue` for display text | It converts the submitted value; `itemToStringLabel` converts the text shown |
| Sidebar documents `--sidebar-width-mobile` | The source does not read it; change `SIDEBAR_WIDTH_MOBILE` |
| Item mentions `ItemMedia variant="avatar"` | The source defines only `default`, `icon`, and `image` |

shadcn/ui reference set for web design work when shadcn/ui is the base design system or the web platform default (React + Tailwind). Checked **2026-12-22**. Source IDs S1–S27, S31–S96, S101–S163, S201–S227, S228–S229 are listed below; every value carries a source ID or is marked `[unverified]`.

**System / generation.** shadcn/ui is a code distribution system for React components styled with Tailwind CSS, not a fixed component package: the CLI copies component source into your project, using headless primitives (Base UI by default) for behavior and accessibility. The current default configuration (`npx shadcn@latest init --defaults`) is `--template=next --preset=base-nova`: **Base UI base (`base`) + Nova preset** (Lucide icons, Geist font, neutral base/theme/chart, default radius). Component docs show `styleName="base-nova"`. The legacy `new-york` style still appears in the `components.json` docs sample, but is not the current init default. Other bases (radix, aria, ui-sdk) and other presets (vega, maia, lyra, mira, luma, sera, rhea) are not covered.

**Versions captured.**
- shadcn CLI/package `4.24.1` (`packages/shadcn/package.json`; release `shadcn@4.24.1` published 2026-12-04).
- `shadcn-ui/ui` repository main at commit `b37b8de86abf8da35698ac8a0249118959330ed6` (2026-12-18); docs checked 2026-12-22.
- Style source: `apps/v4/registry/styles/style-nova.css` (Nova preset rules) and `packages/shadcn/src/tailwind.css` (custom variants/utilities/keyframes).
- Tailwind CSS `v4.3.5` default theme (`packages/tailwindcss/theme.css`, tag `v4.3.5`).
- Behavior/accessibility source: Base UI docs linked from each component page; third-party primitives (react-day-picker, Embla, Recharts, cmdk, input-otp, react-resizable-panels, @shadcn/react) where the docs name them.

**Status.** Reference values, not audit rules. Use these values when a product adopts shadcn/ui (or it is the web platform default for React + Tailwind). Units stay native: Tailwind utility classes, `rem`, CSS `px` for explicit values, `ms`, `%`. Values are implementation defaults from the registry source mapped through Tailwind v4 defaults; there are no separate shadcn design specs. Touch-target minimums and accessibility criteria are **not duplicated** here; see `skills/ux-accessibility/references/a11y.md`.

## How to use

| Open this | When you need |
|---|---|
| `README.md` | Version/generation, source IDs, mapping from our common component names to shadcn/ui components, coverage and unverified list |
| `principles.md` | What shadcn/ui states as its own principles and stances (open code, composition, distribution, defaults, theming with CSS variables) |
| `foundations.md` | Theme CSS variables and default light/dark values, radius scale, typography, spacing, shadows, motion, breakpoints, insets, dark mode |
| `docs/shadcn/<name>.mdx`, `docs/base-ui/<name>.mdx` | Official usage, composition, behavior, and accessibility guidance; read before building |
| `components/<name>.md` | One documented component: purpose, use/avoid, variants, size/layout table (Tailwind class → CSS value), states, behavior, platform notes, sources |
| `skills/ux-accessibility/references/a11y.md` | Touch-target minimums and accessibility criteria (not duplicated in this set) |

## Component mapping — our common names to shadcn/ui

| Our common name | shadcn/ui component / mapping | File to open |
|---|---|---|
| button | Button; Button Group for grouped buttons; Toggle for two-state buttons | `components/button.md`, `components/button-group.md`, `components/toggle.md` |
| icon button | Button with `size="icon"` / `icon-xs` / `icon-sm` / `icon-lg` (docs examples add `aria-label`) | `components/button.md` |
| text field | Input, Textarea, Input Group, Input OTP; compose with Field and Label | `components/input.md`, `components/textarea.md`, `components/input-group.md`, `components/input-otp.md`, `components/field.md`, `components/label.md` |
| select / picker | Select, Native Select, Combobox; Calendar + Date Picker for dates | `components/select.md`, `components/native-select.md`, `components/combobox.md`, `components/calendar.md`, `components/date-picker.md` |
| checkbox | Checkbox | `components/checkbox.md` |
| radio | Radio Group | `components/radio-group.md` |
| switch | Switch | `components/switch.md` |
| slider | Slider | `components/slider.md` |
| chip | Badge (display); no general input chip component. Combobox multi-select renders removable chips (`ComboboxChips`, `ComboboxChip`) | `components/badge.md`, `components/combobox.md` |
| tabs | Tabs | `components/tabs.md` |
| segmented control | Toggle Group (single/multiple; `spacing={0}` joins items) or Button Group; no dedicated segmented control | `components/toggle-group.md`, `components/button-group.md` |
| bottom sheet | Sheet with `side="bottom"`, or Drawer (gesture support, snap points) | `components/sheet.md`, `components/drawer.md` |
| dialog / alert | Dialog; Alert Dialog for confirmations requiring a response | `components/dialog.md`, `components/alert-dialog.md` |
| full-screen modal | None dedicated; use Dialog/Sheet/Drawer with consumer classes (Base UI advises avoiding full-screen modals unless the task needs a whole screen) | `components/dialog.md`, `components/sheet.md`, `components/drawer.md` |
| menu / action sheet | Dropdown Menu, Context Menu, Menubar; use Sheet/Drawer from the bottom for a mobile-style action sheet (no dedicated action-sheet component) | `components/dropdown-menu.md`, `components/context-menu.md`, `components/menubar.md`, `components/sheet.md` |
| snackbar / toast | Toast (Base UI Toast); `sonner` exists in registry but is not in the Components index | `components/toast.md` |
| tooltip / popover | Tooltip, Popover, Hover Card | `components/tooltip.md`, `components/popover.md`, `components/hover-card.md` |
| bottom navigation / tab bar | None dedicated; no mobile bottom-navigation component (Tabs is for panels; Navigation Menu/Sidebar for navigation) | — |
| top app bar / navigation bar | None dedicated; compose Navigation Menu, Breadcrumb, Sidebar with a custom header | `components/navigation-menu.md`, `components/breadcrumb.md`, `components/sidebar.md` |
| navigation drawer / rail / sidebar | Sidebar (`collapsible`: offcanvas/icon/none; variants sidebar/floating/inset), Sheet for mobile drawer, Navigation Menu | `components/sidebar.md`, `components/sheet.md`, `components/navigation-menu.md` |
| list item | Item (with ItemGroup, ItemMedia, ItemContent, ItemActions, …) | `components/item.md` |
| card | Card | `components/card.md` |
| progress indicator | Progress, Spinner, Skeleton | `components/progress.md`, `components/spinner.md`, `components/skeleton.md` |
| search | Command (command palette / search menu), Input Group (search-style input addon), Combobox (autocomplete); no dedicated Search component | `components/command.md`, `components/input-group.md`, `components/combobox.md` |
| date / time picker | Calendar; Date Picker is a recipe (Popover + Calendar); no time picker component | `components/calendar.md`, `components/date-picker.md` |
| badge | Badge | `components/badge.md` |
| avatar | Avatar (AvatarImage, AvatarFallback, AvatarBadge, AvatarGroup, AvatarGroupCount) | `components/avatar.md` |
| divider | Separator (horizontal/vertical) | `components/separator.md` |
| data table | Table; Data Table is a recipe built with TanStack Table v9 (no dedicated component) | `components/table.md`, `components/data-table.md` |
| carousel | Carousel (Embla Carousel) | `components/carousel.md` |

## Components covered (66 documented entries)

All 66 components in the official Components index are covered; none are marked NOT DONE.

`accordion`, `alert`, `alert-dialog`, `aspect-ratio`, `attachment`, `avatar`, `badge`, `breadcrumb`, `bubble`, `button`, `button-group`, `calendar`, `card`, `carousel`, `chart`, `checkbox`, `code-block`, `collapsible`, `combobox`, `command`, `context-menu`, `data-table`, `date-picker`, `dialog`, `direction`, `drawer`, `dropdown-menu`, `empty`, `field`, `hover-card`, `input`, `input-group`, `input-otp`, `item`, `kbd`, `label`, `marker`, `menubar`, `message`, `message-scroller`, `native-select`, `navigation-menu`, `pagination`, `popover`, `progress`, `questionnaire`, `radio-group`, `resizable`, `scroll-area`, `select`, `separator`, `sheet`, `sidebar`, `skeleton`, `slider`, `spinner`, `switch`, `table`, `tabs`, `textarea`, `toast`, `toggle`, `toggle-group`, `tooltip`, `trace`, `typography`.

Notes on the list: `data-table`, `date-picker`, and `typography` are documentation recipes/examples rather than registry UI files (no `*.tsx` source in `registry/bases/base/ui/`). `chart` is a registry UI helper built over Recharts. Newly documented components (`attachment`, `bubble`, `code-block`, `marker`, `message`, `message-scroller`, `questionnaire`, `trace`, etc.) are included. Eight of those new docs pages show `styleName="base-rhea"` in the manual install snippet (attachment, bubble, code-block, drawer, marker, message, message-scroller, trace), but their registry source applies `cn-*` classes; values here come from the default Nova preset (`style-nova.css`).

## Not covered / unverified

- **No own design guideline.** shadcn/ui has no design principles beyond its docs principles (open code, composition, distribution, beautiful defaults, AI-ready). Principles that come from Base UI or other primitives are cited to those docs where used.
- **Other bases and presets.** Radix, ARIA, and UI-SDK bases and presets vega, maia, lyra, mira, luma, sera, rhea are not covered; this set is Base UI + Nova (`base-nova`).
- **Sonner not covered separately.** `apps/v4/registry/bases/base/ui/sonner.tsx` exists, but the Components index lists `Toast` (Base UI Toast); `components/toast.md` covers Toast. `sonner` has no dedicated component page in the fetched docs.
- **No dedicated components:** bottom navigation/tab bar, top app bar/navigation bar, full-screen modal, general chip, action sheet, time picker, dedicated search, dedicated segmented control, dedicated data table; see the mapping table for closest compositions.
- **`ItemMedia variant="avatar"`**: docs prose mentions it, but the current source only defines `default`, `icon`, `image`; marked `[unverified]` in `components/item.md`.
- **Docs style mismatch:** 8 component docs pages show `styleName="base-rhea"` in the manual install step while the default preset is Nova; this set uses default Nova rules and labels the docs URLs.
- **Keyboard and gesture specifics** not written on a shadcn docs page are delegated to the linked primitive (mostly Base UI); where Base UI docs did not state details, files say behavior is delegated rather than filling gaps from memory.
- **Safe area / insets:** no shadcn-specific safe-area tokens or guidance found in the docs or registry source; marked `[unverified]` / not covered in `foundations.md`.
- **Touch targets:** not duplicated; see `skills/ux-accessibility/references/a11y.md`.
- **Base UI docs gaps:** shadcn docs frontmatter links for Hover Card (`base-ui.com/react/components/hover-card`) and Label (`.../label`) return 404; Hover Card source imports Base UI Preview Card, so Preview Card docs are used; Label has no Base UI doc source (plain `<label>`).
- **`components.json` docs sample** still shows `"style": "new-york"`; current init defaults and docs component source use `base-nova`.
- **Source line numbers** are not used as source IDs; quoted lines and classes are verbatim from the cited source.

## Official sources (checked 2026-12-22)

All URLs are official shadcn/Tailwind/Base UI or the referenced official primitive repositories.

### Shared docs, registry configuration, and Tailwind defaults

| ID | Page / artifact | URL |
|---|---|---|
| S1 | Introduction (shadcn/ui principles) | https://ui.shadcn.com/docs |
| S2 | Theming | https://ui.shadcn.com/docs/theming |
| S3 | components.json | https://ui.shadcn.com/docs/components-json |
| S4 | Installation: Next.js | https://ui.shadcn.com/docs/installation/next |
| S5 | Dark mode: Next.js | https://ui.shadcn.com/docs/dark-mode/next |
| S6 | Tailwind v4 guide | https://ui.shadcn.com/docs/tailwind-v4 |
| S7 | CLI | https://ui.shadcn.com/docs/cli |
| S8 | RTL | https://ui.shadcn.com/docs/rtl |
| S9 | Components index | https://ui.shadcn.com/docs/components |
| S10 | shadcn-ui/ui repository at commit b37b8de86abf8da35698ac8a0249118959330ed6 | https://github.com/shadcn-ui/ui/tree/b37b8de86abf8da35698ac8a0249118959330ed6 |
| S11 | Nova preset styles (style-nova.css) | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css |
| S12 | shadcn tailwind.css (custom variants, utilities, keyframes) | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/packages/shadcn/src/tailwind.css |
| S13 | Preset defaults (preset/defaults.ts) | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/packages/shadcn/src/preset/defaults.ts |
| S14 | init command defaults (commands/init.ts) | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/packages/shadcn/src/commands/init.ts |
| S15 | Base (Base UI) registry configuration (bases/base/registry.ts) | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/registry.ts |
| S16 | shadcn package.json / release shadcn@4.24.1 | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/packages/shadcn/package.json |
| S17 | Tailwind CSS v4.3.5 default theme (theme.css) | https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css |
| S18 | Tailwind CSS docs: Theme | https://tailwindcss.com/docs/theme |
| S19 | Tailwind CSS docs: Font size | https://tailwindcss.com/docs/font-size |
| S20 | Tailwind CSS docs: Border radius | https://tailwindcss.com/docs/border-radius |
| S21 | Tailwind CSS docs: Box shadow | https://tailwindcss.com/docs/box-shadow |
| S22 | Tailwind CSS docs: Height | https://tailwindcss.com/docs/height |
| S23 | Tailwind CSS docs: Padding | https://tailwindcss.com/docs/padding |
| S24 | Tailwind CSS docs: Responsive design | https://tailwindcss.com/docs/responsive-design |
| S25 | Tailwind CSS docs: Transition duration | https://tailwindcss.com/docs/transition-duration |
| S26 | Tailwind CSS docs: Max width | https://tailwindcss.com/docs/max-width |
| S27 | use-mobile hook (768px breakpoint) | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/hooks/use-mobile.ts |
| S228 | Tailwind CSS docs: field-sizing | https://tailwindcss.com/docs/field-sizing |
| S229 | Tailwind CSS docs: Compatibility | https://tailwindcss.com/docs/compatibility |

### Component docs pages (fetched as `.md`)

| ID | Component docs page | URL |
|---|---|---|
| S31 | Accordion | https://ui.shadcn.com/docs/components/base/accordion |
| S32 | Alert | https://ui.shadcn.com/docs/components/base/alert |
| S33 | Alert Dialog | https://ui.shadcn.com/docs/components/base/alert-dialog |
| S34 | Aspect Ratio | https://ui.shadcn.com/docs/components/base/aspect-ratio |
| S35 | Attachment | https://ui.shadcn.com/docs/components/base/attachment |
| S36 | Avatar | https://ui.shadcn.com/docs/components/base/avatar |
| S37 | Badge | https://ui.shadcn.com/docs/components/base/badge |
| S38 | Breadcrumb | https://ui.shadcn.com/docs/components/base/breadcrumb |
| S39 | Bubble | https://ui.shadcn.com/docs/components/base/bubble |
| S40 | Button | https://ui.shadcn.com/docs/components/base/button |
| S41 | Button Group | https://ui.shadcn.com/docs/components/base/button-group |
| S42 | Calendar | https://ui.shadcn.com/docs/components/base/calendar |
| S43 | Card | https://ui.shadcn.com/docs/components/base/card |
| S44 | Carousel | https://ui.shadcn.com/docs/components/base/carousel |
| S45 | Chart | https://ui.shadcn.com/docs/components/base/chart |
| S46 | Checkbox | https://ui.shadcn.com/docs/components/base/checkbox |
| S47 | Code Block | https://ui.shadcn.com/docs/components/base/code-block |
| S48 | Collapsible | https://ui.shadcn.com/docs/components/base/collapsible |
| S49 | Combobox | https://ui.shadcn.com/docs/components/base/combobox |
| S50 | Command | https://ui.shadcn.com/docs/components/base/command |
| S51 | Context Menu | https://ui.shadcn.com/docs/components/base/context-menu |
| S52 | Data Table | https://ui.shadcn.com/docs/components/base/data-table |
| S53 | Date Picker | https://ui.shadcn.com/docs/components/base/date-picker |
| S54 | Dialog | https://ui.shadcn.com/docs/components/base/dialog |
| S55 | Direction | https://ui.shadcn.com/docs/components/base/direction |
| S56 | Drawer | https://ui.shadcn.com/docs/components/base/drawer |
| S57 | Dropdown Menu | https://ui.shadcn.com/docs/components/base/dropdown-menu |
| S58 | Empty | https://ui.shadcn.com/docs/components/base/empty |
| S59 | Field | https://ui.shadcn.com/docs/components/base/field |
| S60 | Hover Card | https://ui.shadcn.com/docs/components/base/hover-card |
| S61 | Input | https://ui.shadcn.com/docs/components/base/input |
| S62 | Input Group | https://ui.shadcn.com/docs/components/base/input-group |
| S63 | Input OTP | https://ui.shadcn.com/docs/components/base/input-otp |
| S64 | Item | https://ui.shadcn.com/docs/components/base/item |
| S65 | Kbd | https://ui.shadcn.com/docs/components/base/kbd |
| S66 | Label | https://ui.shadcn.com/docs/components/base/label |
| S67 | Marker | https://ui.shadcn.com/docs/components/base/marker |
| S68 | Menubar | https://ui.shadcn.com/docs/components/base/menubar |
| S69 | Message | https://ui.shadcn.com/docs/components/base/message |
| S70 | Message Scroller | https://ui.shadcn.com/docs/components/base/message-scroller |
| S71 | Native Select | https://ui.shadcn.com/docs/components/base/native-select |
| S72 | Navigation Menu | https://ui.shadcn.com/docs/components/base/navigation-menu |
| S73 | Pagination | https://ui.shadcn.com/docs/components/base/pagination |
| S74 | Popover | https://ui.shadcn.com/docs/components/base/popover |
| S75 | Progress | https://ui.shadcn.com/docs/components/base/progress |
| S76 | Questionnaire | https://ui.shadcn.com/docs/components/base/questionnaire |
| S77 | Radio Group | https://ui.shadcn.com/docs/components/base/radio-group |
| S78 | Resizable | https://ui.shadcn.com/docs/components/base/resizable |
| S79 | Scroll Area | https://ui.shadcn.com/docs/components/base/scroll-area |
| S80 | Select | https://ui.shadcn.com/docs/components/base/select |
| S81 | Separator | https://ui.shadcn.com/docs/components/base/separator |
| S82 | Sheet | https://ui.shadcn.com/docs/components/base/sheet |
| S83 | Sidebar | https://ui.shadcn.com/docs/components/base/sidebar |
| S84 | Skeleton | https://ui.shadcn.com/docs/components/base/skeleton |
| S85 | Slider | https://ui.shadcn.com/docs/components/base/slider |
| S86 | Spinner | https://ui.shadcn.com/docs/components/base/spinner |
| S87 | Switch | https://ui.shadcn.com/docs/components/base/switch |
| S88 | Table | https://ui.shadcn.com/docs/components/base/table |
| S89 | Tabs | https://ui.shadcn.com/docs/components/base/tabs |
| S90 | Textarea | https://ui.shadcn.com/docs/components/base/textarea |
| S91 | Toast | https://ui.shadcn.com/docs/components/base/toast |
| S92 | Toggle | https://ui.shadcn.com/docs/components/base/toggle |
| S93 | Toggle Group | https://ui.shadcn.com/docs/components/base/toggle-group |
| S94 | Tooltip | https://ui.shadcn.com/docs/components/base/tooltip |
| S95 | Trace | https://ui.shadcn.com/docs/components/base/trace |
| S96 | Typography | https://ui.shadcn.com/docs/components/base/typography |

### Registry source files (`apps/v4/registry/bases/base/ui/*.tsx`, Base UI, commit `b37b8de86abf8da35698ac8a0249118959330ed6`)

| ID | Source file | URL |
|---|---|---|
| S101 | accordion.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/accordion.tsx |
| S102 | alert.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/alert.tsx |
| S103 | alert-dialog.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/alert-dialog.tsx |
| S104 | aspect-ratio.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/aspect-ratio.tsx |
| S105 | attachment.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/attachment.tsx |
| S106 | avatar.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/avatar.tsx |
| S107 | badge.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/badge.tsx |
| S108 | breadcrumb.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/breadcrumb.tsx |
| S109 | bubble.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/bubble.tsx |
| S110 | button.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/button.tsx |
| S111 | button-group.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/button-group.tsx |
| S112 | calendar.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/calendar.tsx |
| S113 | card.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/card.tsx |
| S114 | carousel.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/carousel.tsx |
| S115 | chart.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/chart.tsx |
| S116 | checkbox.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/checkbox.tsx |
| S117 | code-block.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/code-block.tsx |
| S118 | collapsible.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/collapsible.tsx |
| S119 | combobox.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/combobox.tsx |
| S120 | command.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/command.tsx |
| S121 | context-menu.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/context-menu.tsx |
| S122 | dialog.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/dialog.tsx |
| S123 | direction.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/direction.tsx |
| S124 | drawer.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/drawer.tsx |
| S125 | dropdown-menu.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/dropdown-menu.tsx |
| S126 | empty.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/empty.tsx |
| S127 | field.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/field.tsx |
| S128 | hover-card.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/hover-card.tsx |
| S129 | input.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/input.tsx |
| S130 | input-group.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/input-group.tsx |
| S131 | input-otp.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/input-otp.tsx |
| S132 | item.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/item.tsx |
| S133 | kbd.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/kbd.tsx |
| S134 | label.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/label.tsx |
| S135 | marker.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/marker.tsx |
| S136 | menubar.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/menubar.tsx |
| S137 | message.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/message.tsx |
| S138 | message-scroller.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/message-scroller.tsx |
| S139 | native-select.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/native-select.tsx |
| S140 | navigation-menu.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/navigation-menu.tsx |
| S141 | pagination.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/pagination.tsx |
| S142 | popover.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/popover.tsx |
| S143 | progress.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/progress.tsx |
| S144 | questionnaire.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/questionnaire.tsx |
| S145 | radio-group.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/radio-group.tsx |
| S146 | resizable.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/resizable.tsx |
| S147 | scroll-area.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/scroll-area.tsx |
| S148 | select.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/select.tsx |
| S149 | separator.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/separator.tsx |
| S150 | sheet.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/sheet.tsx |
| S151 | sidebar.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/sidebar.tsx |
| S152 | skeleton.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/skeleton.tsx |
| S153 | slider.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/slider.tsx |
| S154 | spinner.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/spinner.tsx |
| S155 | switch.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/switch.tsx |
| S156 | table.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/table.tsx |
| S157 | tabs.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/tabs.tsx |
| S158 | textarea.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/textarea.tsx |
| S159 | toast.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/toast.tsx |
| S160 | toggle.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/toggle.tsx |
| S161 | toggle-group.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/toggle-group.tsx |
| S162 | tooltip.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/tooltip.tsx |
| S163 | trace.tsx | https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/trace.tsx |

### Base UI docs used for behavior/keyboard (fetched as `.md`)

| ID | Base UI docs page | URL |
|---|---|---|
| S201 | Accordion | https://base-ui.com/react/components/accordion |
| S202 | Alert Dialog | https://base-ui.com/react/components/alert-dialog |
| S203 | Avatar | https://base-ui.com/react/components/avatar |
| S204 | Checkbox | https://base-ui.com/react/components/checkbox |
| S205 | Collapsible | https://base-ui.com/react/components/collapsible |
| S206 | Combobox | https://base-ui.com/react/components/combobox |
| S207 | Context Menu | https://base-ui.com/react/components/context-menu |
| S208 | Dialog | https://base-ui.com/react/components/dialog |
| S209 | Direction Provider | https://base-ui.com/react/components/direction |
| S210 | Drawer | https://base-ui.com/react/components/drawer |
| S211 | Menu | https://base-ui.com/react/components/menu |
| S212 | Preview Card | https://base-ui.com/react/components/preview-card |
| S213 | Menubar | https://base-ui.com/react/components/menubar |
| S214 | Navigation Menu | https://base-ui.com/react/components/navigation-menu |
| S215 | Popover | https://base-ui.com/react/components/popover |
| S216 | Progress | https://base-ui.com/react/components/progress |
| S217 | Radio Group | https://base-ui.com/react/components/radio-group |
| S218 | Scroll Area | https://base-ui.com/react/components/scroll-area |
| S219 | Select | https://base-ui.com/react/components/select |
| S220 | Separator | https://base-ui.com/react/components/separator |
| S221 | Slider | https://base-ui.com/react/components/slider |
| S222 | Switch | https://base-ui.com/react/components/switch |
| S223 | Tabs | https://base-ui.com/react/components/tabs |
| S224 | Toast | https://base-ui.com/react/components/toast |
| S225 | Toggle | https://base-ui.com/react/components/toggle |
| S226 | Toggle Group | https://base-ui.com/react/components/toggle-group |
| S227 | Tooltip | https://base-ui.com/react/components/tooltip |
