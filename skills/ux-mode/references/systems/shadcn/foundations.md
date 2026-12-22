# shadcn/ui foundations

Reference values for the default **Base UI + Nova (`base-nova`) + neutral** shadcn/ui configuration. Checked **2026-12-22**. Units stay native: Tailwind classes, `rem`, CSS `px` for explicit values, `ms`, `%`. Values are implementation defaults from the default theme scaffold (S2) and Tailwind CSS v4.3.5 defaults (S17) mapped through the class-to-value mapping (S18–S26). Touch-target minimums are in `skills/ux-accessibility/references/a11y.md` (not duplicated).

## Color roles and theme variables

shadcn/ui uses semantic background/foreground pairs: the base token controls the surface color and the `-foreground` token controls text/icons that sit on that surface. The `background` suffix is omitted on the surface token, so `primary` pairs with `primary-foreground`. Tailwind maps tokens to utilities such as `bg-background`, `text-foreground`, `border-border`, and `ring-ring`. [S2]

Default `neutral` theme scaffold values from the theming docs (`:root` light, `.dark` dark). All are OKLCH color strings; `--radius` is listed under Shape. [S2]

| Token | Controls (docs) | Used by (docs) | Light (`:root`) | Dark (`.dark`) | Source |
|---|---|---|---|---|---|
| `--background` | Default app background and text color | Page shell, page sections, default text | `oklch(1 0 0)` | `oklch(0.145 0 0)` | S2 |
| `--foreground` | Text/icons on `background` surface | Page shell, page sections, default text | `oklch(0.145 0 0)` | `oklch(0.985 0 0)` | S2 |
| `--card` | Elevated surfaces and content inside them | Card, dashboard panels, settings panels | `oklch(1 0 0)` | `oklch(0.205 0 0)` | S2 |
| `--card-foreground` | Text/icons on `card` surface | Card, dashboard panels, settings panels | `oklch(0.145 0 0)` | `oklch(0.985 0 0)` | S2 |
| `--popover` | Floating surfaces and content inside them | Popover, DropdownMenu, ContextMenu, other overlays | `oklch(1 0 0)` | `oklch(0.205 0 0)` | S2 |
| `--popover-foreground` | Text/icons on `popover` surface | Popover, DropdownMenu, ContextMenu, other overlays | `oklch(0.145 0 0)` | `oklch(0.985 0 0)` | S2 |
| `--primary` | High-emphasis actions and brand surfaces | Default Button, selected states, badges, active accents | `oklch(0.205 0 0)` | `oklch(0.922 0 0)` | S2 |
| `--primary-foreground` | Text/icons on `primary` surface | Default Button, selected states, badges, active accents | `oklch(0.985 0 0)` | `oklch(0.205 0 0)` | S2 |
| `--secondary` | Lower-emphasis filled actions and supporting surfaces | Secondary buttons, secondary badges, supporting UI | `oklch(0.97 0 0)` | `oklch(0.269 0 0)` | S2 |
| `--secondary-foreground` | Text/icons on `secondary` surface | Secondary buttons, secondary badges, supporting UI | `oklch(0.205 0 0)` | `oklch(0.985 0 0)` | S2 |
| `--muted` | Subtle surfaces and lower-emphasis content | Descriptions, placeholders, empty states, helper text, subdued surfaces | `oklch(0.97 0 0)` | `oklch(0.269 0 0)` | S2 |
| `--muted-foreground` | Text/icons on `muted` surface | Descriptions, placeholders, empty states, helper text, subdued surfaces | `oklch(0.556 0 0)` | `oklch(0.708 0 0)` | S2 |
| `--accent` | Interactive hover, focus, and active surfaces | Ghost buttons, menu highlight states, hovered rows, selected items | `oklch(0.97 0 0)` | `oklch(0.269 0 0)` | S2 |
| `--accent-foreground` | Text/icons on `accent` surface | Ghost buttons, menu highlight states, hovered rows, selected items | `oklch(0.205 0 0)` | `oklch(0.985 0 0)` | S2 |
| `--destructive` | Destructive actions and error emphasis | Destructive buttons, invalid states, destructive menu items | `oklch(0.577 0.245 27.325)` | `oklch(0.704 0.191 22.216)` | S2 |
| `--border` | Default borders and separators | Cards, menus, tables, separators, layout dividers | `oklch(0.922 0 0)` | `oklch(1 0 0 / 10%)` | S2 |
| `--input` | Form control borders and input surface treatment | Input, Textarea, Select, outline-style controls | `oklch(0.922 0 0)` | `oklch(1 0 0 / 15%)` | S2 |
| `--ring` | Focus rings and outlines | Buttons, inputs, checkboxes, menus, other focusable controls | `oklch(0.708 0 0)` | `oklch(0.556 0 0)` | S2 |
| `--chart-1` | Default chart palette (chart-1 … chart-5) | Charts and chart-driven dashboard blocks | `oklch(0.646 0.222 41.116)` | `oklch(0.488 0.243 264.376)` | S2 |
| `--chart-2` | Default chart palette | Charts and chart-driven dashboard blocks | `oklch(0.6 0.118 184.704)` | `oklch(0.696 0.17 162.48)` | S2 |
| `--chart-3` | Default chart palette | Charts and chart-driven dashboard blocks | `oklch(0.398 0.07 227.392)` | `oklch(0.769 0.188 70.08)` | S2 |
| `--chart-4` | Default chart palette | Charts and chart-driven dashboard blocks | `oklch(0.828 0.189 84.429)` | `oklch(0.627 0.265 303.9)` | S2 |
| `--chart-5` | Default chart palette | Charts and chart-driven dashboard blocks | `oklch(0.769 0.188 70.08)` | `oklch(0.645 0.246 16.439)` | S2 |
| `--sidebar` | Base sidebar surface and default sidebar text | Sidebar container and its default content | `oklch(0.985 0 0)` | `oklch(0.205 0 0)` | S2 |
| `--sidebar-foreground` | Text/icons on `sidebar` surface | Sidebar container and its default content | `oklch(0.145 0 0)` | `oklch(0.985 0 0)` | S2 |
| `--sidebar-primary` | High-emphasis actions inside the sidebar | Active items, icon tiles, badges, sidebar CTAs | `oklch(0.205 0 0)` | `oklch(0.488 0.243 264.376)` | S2 |
| `--sidebar-primary-foreground` | Text/icons on `sidebar-primary` surface | Active items, icon tiles, badges, sidebar CTAs | `oklch(0.985 0 0)` | `oklch(0.985 0 0)` | S2 |
| `--sidebar-accent` | Hover and selected states inside the sidebar | Sidebar menu hover states, open items, interactive rows | `oklch(0.97 0 0)` | `oklch(0.269 0 0)` | S2 |
| `--sidebar-accent-foreground` | Text/icons on `sidebar-accent` surface | Sidebar menu hover states, open items, interactive rows | `oklch(0.205 0 0)` | `oklch(0.985 0 0)` | S2 |
| `--sidebar-border` | Sidebar-specific borders and separators | Sidebar headers, groups, internal dividers | `oklch(0.922 0 0)` | `oklch(1 0 0 / 10%)` | S2 |
| `--sidebar-ring` | Sidebar-specific focus rings | Focused controls inside the sidebar | `oklch(0.708 0 0)` | `oklch(0.556 0 0)` | S2 |

- The default scaffold defines **no** `--destructive-foreground` variable (the token table lists `destructive` only; destructive components use `text-destructive` on tinted surfaces or foreground pairs from their variant). [S2]
- Chart colors use `var(--chart-1)` … `var(--chart-5)` in `chartConfig`; `var(--color-KEY)` is used for chart items. [S2, S45]
- Base colors selectable by `tailwind.baseColor`: **Neutral, Stone, Zinc, Mauve, Olive, Mist, Taupe**. The values above are the Neutral palette from the default scaffold. [S2]

### Default preset (Nova) and generated project defaults

- `npx shadcn@latest init --defaults` uses `--template=next --preset=base-nova`. [S14]
- `DEFAULT_PRESETS.nova`: `style: "nova"`, `baseColor: "neutral"`, `theme: "neutral"`, `chartColor: "neutral"`, `iconLibrary: "lucide"`, `font: "geist"`, `fontHeading: "inherit"`, `menuAccent: "subtle"`, `menuColor: "default"`, `radius: "default"`, `rtl: false`. [S13]
- Component docs show `styleName="base-nova"` (the Base UI base + Nova preset). [S10]

### Dark mode and variable modes

- Dark mode works by overriding the same tokens inside a `.dark` selector. The default scaffold emits `@custom-variant dark (&:is(.dark *));`. [S2]
- Next.js setup: `next-themes` `ThemeProvider` with `attribute="class"`, `defaultTheme="system"`, `enableSystem`, `disableTransitionOnChange`; `<html suppressHydrationWarning>`. [S5]
- `tailwind.cssVariables` defaults to `true`. `npx shadcn@latest init --no-css-variables` sets it to `false` and emits inline Tailwind color utilities (for example `bg-zinc-950 text-zinc-50 dark:bg-white dark:text-zinc-950`); this is an installation-time choice and cannot be switched later without deleting and reinstalling components. [S2, S3]
- Adding a token: define it under `:root` and `.dark`, then expose it with `@theme inline` (docs example: `--warning: oklch(0.84 0.16 84); --warning-foreground: oklch(0.28 0.07 46);` in light, `--warning: oklch(0.41 0.11 46); --warning-foreground: oklch(0.99 0.02 95);` in dark, then `--color-warning: var(--warning);`). [S2]

### Project mapping — Material HCT roles to shadcn variables (not a shadcn official mapping)

A pustack decision (P1) generates color roles from a primary seed with Material Color Utilities (HCT) and maps them onto shadcn role variables. The mapping below is a pustack convention, not a shadcn or Material specification; values come from the generation step, while variable semantics are shadcn’s (S2).

| Material role (generated) | shadcn variable |
|---|---|
| primary | `--primary` |
| on-primary | `--primary-foreground` |
| secondary | `--secondary` |
| on-secondary | `--secondary-foreground` |
| secondary-container | `--accent` |
| on-secondary-container | `--accent-foreground` |
| surface / surface-container-low | `--background` / `--card` |
| surface-container | `--popover` / `--muted` |
| on-surface | `--foreground` / `--card-foreground` / `--popover-foreground` |
| on-surface-variant | `--muted-foreground` |
| outline-variant | `--border` |
| outline | `--input` |
| primary (focus) | `--ring` |
| error | `--destructive` |
| primary, secondary, tertiary, primary-container, secondary-container | `--chart-1` … `--chart-5` |
| surface-container / on-surface | `--sidebar` / `--sidebar-foreground` |
| primary / on-primary | `--sidebar-primary` / `--sidebar-primary-foreground` |
| secondary-container / on-secondary-container | `--sidebar-accent` / `--sidebar-accent-foreground` |
| outline-variant | `--sidebar-border` |
| primary (focus) | `--sidebar-ring` |

## Typography

- **shadcn/ui ships no typography styles by default.** The Typography docs page states: “We do not ship any typography styles by default. This page is an example of how you can use utility classes to style your text.” [S96]
- **Default preset font:** Nova uses `geist` with `fontHeading: "inherit"` (S13); the neutral theme scaffold does not set a font variable. [S2, S13]
- **Type scale:** Tailwind CSS v4.3.5 default `--text-*` sizes and paired line-height values (used by `text-*` utilities): [S17, S19]

| Utility | Size | Line height | Source |
|---|---|---|---|
| `text-xs` | `0.75rem` | `calc(1 / 0.75)` | S17 |
| `text-sm` | `0.875rem` | `calc(1.25 / 0.875)` | S17 |
| `text-base` | `1rem` | `calc(1.5 / 1)` | S17 |
| `text-lg` | `1.125rem` | `calc(1.75 / 1.125)` | S17 |
| `text-xl` | `1.25rem` | `calc(1.75 / 1.25)` | S17 |
| `text-2xl` | `1.5rem` | `calc(2 / 1.5)` | S17 |
| `text-3xl` | `1.875rem` | `calc(2.25 / 1.875)` | S17 |
| `text-4xl` | `2.25rem` | `calc(2.5 / 2.25)` | S17 |
| `text-5xl` | `3rem` | `1` | S17 |
| `text-6xl` | `3.75rem` | `1` | S17 |
| `text-7xl` | `4.5rem` | `1` | S17 |
| `text-8xl` | `6rem` | `1` | S17 |
| `text-9xl` | `8rem` | `1` | S17 |

- **Weights:** `font-thin` 100, `font-extralight` 200, `font-light` 300, `font-normal` 400, `font-medium` 500, `font-semibold` 600, `font-bold` 700, `font-extrabold` 800, `font-black` 900. [S17]
- **Line heights:** `leading-none` 1, `leading-tight` 1.25, `leading-snug` 1.375, `leading-normal` 1.5, `leading-relaxed` 1.625, `leading-loose` 2; numeric `leading-<number>` uses the spacing scale (`leading-7` = 1.75rem). [S17]
- **Tracking:** `tracking-tighter` -0.05em, `tracking-tight` -0.025em, `tracking-normal` 0em, `tracking-wide` 0.025em, `tracking-wider` 0.05em, `tracking-widest` 0.1em. [S17]
- **Docs typography examples:** utility-class examples for h1–h4, paragraphs, blockquote, table, list, inline code, Lead, Large, Small, Muted; see `components/typography.md` for classes and values. [S96]

## Spacing

shadcn/ui defines no separate spacing scale. Tailwind v4 uses one spacing unit variable, `--spacing: 0.25rem`; spacing and sizing utilities calculate from it (`h-<number>`, `p-<number>`, `gap-<number>`, `size-<number>` = `calc(var(--spacing) * <number>)`). [S17, S18, S22, S23]

| Step (Tailwind number) | CSS value (`calc(var(--spacing) * N)`) |
|---|---|
| 0.5 | `calc(var(--spacing) * 0.5)` = `0.125rem` |
| 1 | `calc(var(--spacing) * 1)` = `0.25rem` |
| 1.5 | `calc(var(--spacing) * 1.5)` = `0.375rem` |
| 2 | `calc(var(--spacing) * 2)` = `0.5rem` |
| 2.5 | `calc(var(--spacing) * 2.5)` = `0.625rem` |
| 3 | `calc(var(--spacing) * 3)` = `0.75rem` |
| 3.5 | `calc(var(--spacing) * 3.5)` = `0.875rem` |
| 4 | `calc(var(--spacing) * 4)` = `1rem` |
| 5 | `calc(var(--spacing) * 5)` = `1.25rem` |
| 6 | `calc(var(--spacing) * 6)` = `1.5rem` |
| 8 | `calc(var(--spacing) * 8)` = `2rem` |
| 10 | `calc(var(--spacing) * 10)` = `2.5rem` |
| 12 | `calc(var(--spacing) * 12)` = `3rem` |
| 16 | `calc(var(--spacing) * 16)` = `4rem` |
| 20 | `calc(var(--spacing) * 20)` = `5rem` |
| 24 | `calc(var(--spacing) * 24)` = `6rem` |

- Component sizes are built from these steps; each component file records its exact classes (for example Button default `h-8` = 2rem, `px-2.5` = 0.625rem; input `h-8`, `px-2.5`, `py-1`). With `data-icon="inline-start"` or `inline-end`, corresponding button padding is `0.375rem` for XS/SM and `0.5rem` for default/LG. [S11, S40, S61]
- No px conversion is applied to rem values here; `rem` is the native Tailwind output unit. [S17]

## Shape / corner radius

`--radius` is the base corner radius; the default theme scaffold sets `--radius: 0.625rem` and derives the scale with `calc(var(--radius) * factor)`. Tailwind v4.3.5 stock radius tokens are overridden by the theme scaffold’s `@theme inline` block for `radius-sm` through `radius-4xl`; `radius-xs` stays Tailwind’s value. [S2, S17, S20]

| Token / utility | Tailwind v4.3.5 stock | shadcn default (overridden in theme) | Source |
|---|---|---|---|
| `rounded-none` | `0px` | `0px` | S17, S2 |
| `rounded-xs` | `0.125rem` | `0.125rem` (not overridden) | S17, S2 |
| `rounded-sm` | `0.25rem` | `calc(var(--radius) * 0.6)` = `0.375rem` | S2, S17 |
| `rounded-md` | `0.375rem` | `calc(var(--radius) * 0.8)` = `0.5rem` | S2, S17 |
| `rounded-lg` | `0.5rem` | `var(--radius)` = `0.625rem` | S2, S17 |
| `rounded-xl` | `0.75rem` | `calc(var(--radius) * 1.4)` = `0.875rem` | S2, S17 |
| `rounded-2xl` | `1rem` | `calc(var(--radius) * 1.8)` = `1.125rem` | S2, S17 |
| `rounded-3xl` | `1.5rem` | `calc(var(--radius) * 2.2)` = `1.375rem` | S2, S17 |
| `rounded-4xl` | `2rem` | `calc(var(--radius) * 2.6)` = `1.625rem` | S2, S17 |
| `rounded-full` | `calc(infinity * 1px)` | `calc(infinity * 1px)` | S17 |

- Component-level clamps exist: small buttons/caps use `rounded-[min(var(--radius-md),10px)]` (`icon-xs`, `xs`) and `min(var(--radius-md),12px)` (`sm`, `icon-sm`), capping radius even if `--radius` grows. Inside a button group, these sizes (`xs`, `sm`, `icon-xs`, `icon-sm`) use `rounded-lg` instead of the clamp. [S11, S40]

## Elevation

shadcn/ui has no elevation token scale of its own; components use Tailwind v4.3.5 default shadow utilities plus `ring-1` borders. [S17, S21]

| Utility | Tailwind v4.3.5 value (`--shadow-*`) |
|---|---|
| `shadow-2xs` | `0 1px rgb(0 0 0 / 0.05)` |
| `shadow-xs` | `0 1px 2px 0 rgb(0 0 0 / 0.05)` |
| `shadow-sm` | `0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1)` |
| `shadow-md` | `0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1)` |
| `shadow-lg` | `0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1)` |
| `shadow-xl` | `0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1)` |
| `shadow-2xl` | `0 25px 50px -12px rgb(0 0 0 / 0.25)` |

- Examples in Nova: popovers/menus use `shadow-md` with `ring-1` (`ring-foreground/10`); Sheet and Toast use `shadow-lg`; Chart tooltip uses `shadow-xl`; floating Sidebar uses `shadow-sm`; Card uses `ring-1 ring-foreground/10` without a shadow; dialogs use `ring-1 ring-foreground/10`. [S11]

## Motion

shadcn/ui has no motion token set of its own; motion comes from Tailwind v4 defaults plus `tw-animate-css` enter/exit utilities and component-level durations in `style-nova.css` / TSX. [S11, S12, S15, S17]

**Tailwind v4 defaults:** [S17, S25]

| Item | Value |
|---|---|
| Default transition | `150ms` `cubic-bezier(0.4, 0, 0.2, 1)` |
| `ease-in` / `ease-out` / `ease-in-out` | `cubic-bezier(0.4, 0, 1, 1)` / `cubic-bezier(0, 0, 0.2, 1)` / `cubic-bezier(0.4, 0, 0.2, 1)` |
| `animate-spin` | `spin 1s linear infinite` |
| `animate-ping` | `ping 1s cubic-bezier(0, 0, 0.2, 1) infinite` |
| `animate-pulse` | `pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite` |
| `animate-bounce` | `bounce 1s infinite` |
| `duration-<number>` | `<number>` ms (`duration-100` = `100ms`, `duration-200` = `200ms`, `duration-250` = `250ms`, `duration-450` = `450ms`) |

**Usage in Nova components:** [S11, S12, S17]

- Enter/exit utilities from `tw-animate-css`: `animate-in` / `animate-out` with `fade-in-0`, `fade-out-0`, `zoom-in-95`, `zoom-out-95`, and `slide-in-from-{top,right,bottom,left}-2`; popovers/menus/dialogs/alert-dialogs run over `duration-100` (`100ms`). [S11]
- With a translucent `menuColor`, `.cn-menu-translucent` applies `animate-none!` to turn off the enter/exit animation; the default preset does not use it. [S11]
- Sheet and Trace collapsible content use `duration-200` (`200ms`); Sidebar width transitions use `duration-200 ease-linear`; Drawer uses `duration-450` (`450ms`) with `cubic-bezier(0.22,1,0.36,1)` (overlay `cubic-bezier(0.32,0.72,0,1)`), swipe ending duration `calc(var(--drawer-swipe-strength)*400ms)`. [S11, S124, S163]
- Toast root transition shorthand is `transform_500ms_cubic-bezier(0.22,1,0.36,1), opacity_500ms, height_150ms` (separate entries): transform `500ms cubic-bezier(0.22,1,0.36,1)`, opacity `500ms` (no easing specified in the shorthand), height `150ms`; content opacity `250ms cubic-bezier(0.22,1,0.36,1)`. [S159]
- Accordion animates height with `accordion-down` / `accordion-up` keyframes in `packages/shadcn/src/tailwind.css` (`height: 0` ↔ `var(--radix-accordion-content-height, var(--accordion-panel-height, auto))`). [S12]
- Spinner uses `animate-spin`; Skeleton uses `animate-pulse`. [S154, S152]
- Shimmer utility (used while Attachment is uploading/processing and Trace is running) animates over `var(--shimmer-duration, 2s) linear infinite` and is disabled under `@media (prefers-reduced-motion: reduce)`; Trace title adds `motion-reduce:shimmer-none`. [S12, S105, S163]

## Layout breakpoints

Tailwind v4 default breakpoints (mobile-first `min-width`): [S17, S24]

| Prefix | Min width (`rem`) |
|---|---|
| `sm:` | `40rem` |
| `md:` | `48rem` |
| `lg:` | `64rem` |
| `xl:` | `80rem` |
| `2xl:` | `96rem` |

- Common usages in Nova: Dialog content `sm:max-w-sm` (`24rem`); Alert Dialog `data-[size=default]:sm:max-w-sm` and media layout at `sm`; Sheet left/right `w-3/4` with `sm:max-w-sm`; Alert description `md:text-pretty`; Drawer x-axis width `sm: 24rem`. [S11, S33, S82, S124]
- Container-query variant: Field `orientation="responsive"` switches to a row at `@md/field-group` = container width `28rem` (`--container-md`). [S59, S17]
- `max-w-*` maps to Tailwind container tokens (`--container-xs` `20rem`, `--container-sm` `24rem`, `--container-md` `28rem`, etc.). [S17, S26]
- Sidebar mobile switch: `use-mobile.ts` sets `MOBILE_BREAKPOINT = 768` and matches `max-width: ${MOBILE_BREAKPOINT - 1}px`; Sidebar renders in a Sheet below `768px` and is hidden below `md` (`48rem`) on desktop. [S27, S83, S151]

## Safe area / insets

- **Not covered by shadcn/ui docs or source (`[unverified]`).** No safe-area variables or `env(safe-area-inset-*)` usage exist in the default theme scaffold, `style-nova.css`, or `packages/shadcn/src/tailwind.css`. No official shadcn guidance on notch/home-indicator/system-bar insets was found in the fetched sources. [S2, S11, S12]
- Components use viewport-height utilities, not safe-area tokens: SidebarProvider `min-h-svh`; Sidebar container `h-svh`; Drawer `min-h-dvh` and `max-height: calc(100dvh-6rem)`. Project convention (not shadcn guidance): products handle safe areas themselves with CSS `env()` if needed; no official safe-area tokens exist. [S11, S151, S124]

## Interaction states (summary)

- Base layer from the theme scaffold: `* { @apply border-border outline-ring/50; }` and `body { @apply bg-background text-foreground; }`. [S2]
- **Focus-visible:** border `ring` + `ring-ring/50` + `ring-3` (`3px`) on Nova controls (buttons, inputs, selects, checkboxes, switches, menus); focus rings use `ring-ring/50`. [S11]
- **Invalid:** `aria-invalid:border-destructive` and `aria-invalid:ring-3` with `aria-invalid:ring-destructive/20` (dark `/40`) on inputs, selects, checkboxes, switches (controls with these classes in Nova; sliders do not have an `aria-invalid` treatment). [S11]
- **Disabled:** `disabled:pointer-events-none disabled:opacity-50` or `data-disabled:opacity-50` / `group-has-disabled/field:opacity-50`; disabled inputs also use `disabled:bg-input/50` (dark `/80`). [S11]
- **Hover / active / expanded:** variant styles use `hover:bg-primary/80` (default button), `hover:bg-muted` (outline/ghost), `hover:bg-muted/50` (table rows), `aria-expanded:bg-muted`; pressed buttons translate 1px (`active:not-aria-[haspopup]:translate-y-px`); open/closed overlays use `data-open` / `data-closed` animations. [S11]
- **Cursor:** Tailwind v4 switched buttons to `cursor: default`; docs show an opt-in CSS rule (`button:not(:disabled), [role="button"]:not(:disabled) { cursor: pointer; }`) or `npx shadcn@latest init --pointer`. [S40, S6]

## Sources
- [S2] Theming — https://ui.shadcn.com/docs/theming
- [S3] components.json — https://ui.shadcn.com/docs/components-json
- [S5] Dark mode: Next.js — https://ui.shadcn.com/docs/dark-mode/next
- [S6] Tailwind v4 guide — https://ui.shadcn.com/docs/tailwind-v4
- [S10] shadcn-ui/ui at commit b37b8de86abf8da35698ac8a0249118959330ed6 — https://github.com/shadcn-ui/ui/tree/b37b8de86abf8da35698ac8a0249118959330ed6
- [S11] Nova preset style — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css
- [S12] shadcn tailwind.css — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/packages/shadcn/src/tailwind.css
- [S13] Preset defaults — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/packages/shadcn/src/preset/defaults.ts
- [S14] init command defaults — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/packages/shadcn/src/commands/init.ts
- [S15] Base registry configuration — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/registry.ts
- [S17] Tailwind CSS v4.3.5 theme — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css
- [S18] Tailwind Theme docs — https://tailwindcss.com/docs/theme
- [S19] Tailwind Font size docs — https://tailwindcss.com/docs/font-size
- [S20] Tailwind Border radius docs — https://tailwindcss.com/docs/border-radius
- [S21] Tailwind Box shadow docs — https://tailwindcss.com/docs/box-shadow
- [S22] Tailwind Height docs — https://tailwindcss.com/docs/height
- [S23] Tailwind Padding docs — https://tailwindcss.com/docs/padding
- [S24] Tailwind Responsive design docs — https://tailwindcss.com/docs/responsive-design
- [S25] Tailwind Transition duration docs — https://tailwindcss.com/docs/transition-duration
- [S26] Tailwind Max width docs — https://tailwindcss.com/docs/max-width
- [S27] use-mobile hook — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/hooks/use-mobile.ts
- [S33] Alert Dialog docs — https://ui.shadcn.com/docs/components/base/alert-dialog
- [S40] Button docs — https://ui.shadcn.com/docs/components/base/button
- [S59] Field docs — https://ui.shadcn.com/docs/components/base/field
- [S61] Input docs — https://ui.shadcn.com/docs/components/base/input
- [S82] Sheet docs — https://ui.shadcn.com/docs/components/base/sheet
- [S83] Sidebar docs — https://ui.shadcn.com/docs/components/base/sidebar
- [S96] Typography docs — https://ui.shadcn.com/docs/components/base/typography
- [S105] Attachment source — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/attachment.tsx
- [S45] Chart docs — https://ui.shadcn.com/docs/components/base/chart
- [S124] Drawer source — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/drawer.tsx
- [S151] Sidebar source — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/sidebar.tsx
- [S163] Trace source — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/trace.tsx
- [S154] Spinner source — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/spinner.tsx
- [S152] Skeleton source — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/skeleton.tsx
- [S159] Toast source — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/toast.tsx
- [P1] pustack decision (not an official source): color roles from a primary seed (`skills/ux-mode/references/base-ds.md` "Colors of the default DS"), mapped as in "Project mapping"
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
