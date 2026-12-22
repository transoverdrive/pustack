# Sidebar

**Read first for usage:** [shadcn docs](../docs/shadcn/sidebar.mdx). This file adds selection notes, values, and corrections.

A composable, themeable and customizable sidebar component. [S83]

## Use / avoid
- Use for a composable, themeable, and customizable sidebar component for app layouts [S83].
- Always wrap the application in `SidebarProvider`; use `SidebarHeader` / `SidebarFooter` for sticky regions, `SidebarGroup` for sections, and `SidebarMenuButton` with `render` for links and `isActive` for the current item. `isActive` only changes the style, so also set `aria-current="page"` on the current link [S83, S151].
- Give icon-only `SidebarGroupAction` and `SidebarMenuAction` an `sr-only` text label [S83].
- With `collapsible="icon"`, set `tooltip` on each `SidebarMenuButton`; it shows the label only while collapsed [S151].
- Use `variant` (`sidebar`, `floating`, `inset`), `collapsible` (`offcanvas`, `icon`, `none`), and `side` (`left`, `right`). With `inset`, wrap main content in `SidebarInset` [S83, S151].
- If you use the `inset` variant, remember to wrap main content in `SidebarInset` [S83].

## Variants
- **side:** `left` (default), `right` [S151].
- **variant:** `sidebar` (default), `floating`, `inset` [S151, S83].
- **collapsible:** `offcanvas` (default), `icon`, `none` [S151].
- **menu button variant:** `default`, `outline`; **size:** `default`, `sm`, `lg` [S83, S11].

Composition:
```text
SidebarProvider
├── Sidebar
│   ├── SidebarHeader
│   ├── SidebarContent
│   │   ├── SidebarGroup
│   │   │   ├── SidebarGroupLabel
│   │   │   ├── SidebarGroupAction
│   │   │   ├── SidebarGroupContent
│   │   │   └── SidebarMenu
│   │   │       ├── SidebarMenuItem
│   │   │       │   ├── SidebarMenuButton
│   │   │       │   ├── SidebarMenuAction
│   │   │       │   └── SidebarMenuBadge
│   │   │       └── SidebarMenuItem
│   │   │           ├── SidebarMenuButton
│   │   │           └── SidebarMenuSub
│   │   │               ├── SidebarMenuSubItem
│   │   │               └── SidebarMenuSubItem
│   │   └── SidebarGroup
│   │       └── SidebarMenu
│   │           ├── SidebarMenuItem
│   │           └── SidebarMenuItem
│   ├── SidebarFooter
│   └── SidebarRail
├── SidebarInset
└── SidebarTrigger
```

## Size and layout

**Quick summary (effective defaults; raw rules below).**

| Item | Effective default | Variants | States | Behavior | Source IDs |
|---|---|---|---|---|---|
| Sidebar | open `true`; `side="left"`; `variant="sidebar"`; `collapsible="offcanvas"`; width `16rem`, mobile `18rem`, icon `3rem` | `side`: `left`/`right`; `variant`: `sidebar`/`floating`/`inset`; `collapsible`: `offcanvas`/`icon`/`none`; menu button `default`/`outline`, size `default`/`sm`/`lg` | `data-state="expanded"`/`"collapsed"`; hover/active/focus-visible, disabled, open submenu; mobile Sheet below `768px` | Provider owns open state, persists cookie `sidebar_state` for 7 days, toggles `Cmd+B`/`Ctrl+B`; width transition `200ms` linear; icon mode hides labels and uses `size-8` buttons with `p-2` (overridden to `p-0` for `size="lg"`); inset content `m-2 ml-0 rounded-xl shadow-sm` at `md` | S83, S151, S11, S27 |

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Sidebar width tokens (source constants) | `--sidebar-width` = `16rem`; `--sidebar-width-icon` = `3rem`; mobile width `18rem` is the constant `SIDEBAR_WIDTH_MOBILE` (the docs mention `--sidebar-width-mobile`, but the source does not read it) | CSS custom property (rem) | S151 |
| Cookie max age / shortcut | `60 * 60 * 24 * 7` seconds (7 days); shortcut key `b` with `metaKey` or `ctrlKey`; mobile breakpoint `768px` | source value | S151, S27 |
| Sidebar transition / variants | `duration-200` → `200ms`; `ease-linear` → `linear`; floating `rounded-lg` → `0.625rem`; `shadow-sm`; inset `m-2` → `0.5rem`, `rounded-xl` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| Sidebar menu button sizes | default `h-8` → `2rem`; sm `h-7` → `1.75rem`; lg `h-12` → `3rem`; gap `0.5rem`; padding `p-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| Group label / group / action | label `h-8` → `2rem`, `px-2` → `0.5rem`, `text-xs` → `0.75rem`; group `p-2` → `0.5rem`; action `w-5` → `1.25rem`, `top-3.5` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| Menu action / badge / skeleton | action `w-5` → `1.25rem`, `top-1.5` → `0.375rem`; badge `h-5` / `min-w-5` → `1.25rem`, `px-1` → `0.25rem`; skeleton `h-8` → `2rem`, icon `size-4` → `1rem`, text `h-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| Sub-menu | sub `mx-3.5` → `0.875rem`, `px-2.5` → `0.625rem`, `py-0.5` → `0.125rem`; sub button `h-7` → `1.75rem`, `px-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-gap` (source rule) | `duration-200` → `200ms`; `ease-linear` → `linear` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-input` (source rule) | `h-8` → `2rem`; `w-full` → `100%` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-header` (source rule) | `gap-2` → `0.5rem`; `p-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-footer` (source rule) | `gap-2` → `0.5rem`; `p-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-separator` (source rule) | `mx-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-group` (source rule) | `p-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-group-content` (source rule) | `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-group-label` (source rule) | `h-8` → `2rem`; `rounded-md` → `0.5rem`; `px-2` → `0.5rem`; `text-xs` → `0.75rem`; `duration-200` → `200ms`; `ease-linear` → `linear`; `font-medium` → `500`; `[&>svg]:size-4` → `1rem`; `group-data-[collapsible=icon]:-mt-8` → `-2rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-group-action` (source rule) | `w-5` → `1.25rem`; `rounded-md` → `0.5rem`; `top-3.5` → `0.875rem`; `right-3` → `0.75rem`; `[&>svg]:size-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-menu-button` (source rule) | `gap-2` → `0.5rem`; `rounded-md` → `0.5rem`; `p-2` → `0.5rem`; `text-sm` → `0.875rem`; `group-data-[collapsible=icon]:size-8!` → `2rem`; `group-data-[collapsible=icon]:p-2!` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-menu-button-size-default` (source rule) | `h-8` → `2rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-menu-button-size-sm` (source rule) | `h-7` → `1.75rem`; `text-xs` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-menu-button-size-lg` (source rule) | `h-12` → `3rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-menu-action` (source rule) | `w-5` → `1.25rem`; `rounded-md` → `0.5rem`; `top-1.5` → `0.375rem`; `right-1` → `0.25rem`; `[&>svg]:size-4` → `1rem`; `peer-data-[size=default]/menu-button:top-1.5` → `0.375rem`; `peer-data-[size=lg]/menu-button:top-2.5` → `0.625rem`; `peer-data-[size=sm]/menu-button:top-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-menu-badge` (source rule) | `h-5` → `1.25rem`; `min-w-5` → `1.25rem`; `rounded-md` → `0.5rem`; `px-1` → `0.25rem`; `text-xs` → `0.75rem`; `font-medium` → `500`; `right-1` → `0.25rem`; `peer-data-[size=default]/menu-button:top-1.5` → `0.375rem`; `peer-data-[size=lg]/menu-button:top-2.5` → `0.625rem`; `peer-data-[size=sm]/menu-button:top-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-menu-skeleton` (source rule) | `h-8` → `2rem`; `gap-2` → `0.5rem`; `rounded-md` → `0.5rem`; `px-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-menu-skeleton-icon` (source rule) | `size-4` → `1rem`; `rounded-md` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-menu-skeleton-text` (source rule) | `h-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-menu-sub` (source rule) | `gap-1` → `0.25rem`; `px-2.5` → `0.625rem`; `py-0.5` → `0.125rem`; `mx-3.5` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sidebar-menu-sub-button` (source rule) | `h-7` → `1.75rem`; `gap-2` → `0.5rem`; `rounded-md` → `0.5rem`; `px-2` → `0.5rem`; `[&>svg]:size-4` → `1rem`; `data-[size=md]:text-sm` → `0.875rem`; `data-[size=sm]:text-xs` → `0.75rem` | Tailwind class / CSS value | S11, S17 |

## States
- `.cn-sidebar-rail` — `hover:after:bg-sidebar-border` [S11]
- `.cn-sidebar-group-label` — `focus-visible:ring-2` [S11]
- `.cn-sidebar-group-action` — `hover:bg-sidebar-accent`; `hover:text-sidebar-accent-foreground`; `focus-visible:ring-2` [S11]
- `.cn-sidebar-menu-button` — `hover:bg-sidebar-accent`; `hover:text-sidebar-accent-foreground`; `active:bg-sidebar-accent`; `active:text-sidebar-accent-foreground`; `data-active:bg-sidebar-accent`; `data-active:text-sidebar-accent-foreground`; `data-open:hover:bg-sidebar-accent`; `data-open:hover:text-sidebar-accent-foreground`; `group-has-data-[sidebar=menu-action]/menu-item:pr-8`; `focus-visible:ring-2` [S11]
- `.cn-sidebar-menu-button-variant-default` — `hover:bg-sidebar-accent`; `hover:text-sidebar-accent-foreground` [S11]
- `.cn-sidebar-menu-button-variant-outline` — `hover:bg-sidebar-accent`; `hover:text-sidebar-accent-foreground`; `hover:shadow-[0_0_0_1px_var(--sidebar-accent)]` [S11]
- Inline TSX state classes — `hover:group-data-[collapsible=offcanvas]:bg-sidebar`; `disabled:pointer-events-none`; `disabled:opacity-50`; `aria-disabled:pointer-events-none`; `aria-disabled:opacity-50`; `aria-expanded:opacity-100` [S151]

## Behavior
- `SidebarProvider` owns open state (default open `true`), mirrors state via `data-state="expanded" | "collapsed"`, persists state in cookie `sidebar_state` for `60 * 60 * 24 * 7` seconds (it only writes the cookie; to restore the state, read it on the server and pass it as `defaultOpen`), and toggles on `Cmd+B` (Mac) / `Ctrl+B` (Windows) [S151, S83, S27].
- Below the mobile breakpoint (`768px`; `use-mobile.ts` `MOBILE_BREAKPOINT = 768`), Sidebar (`offcanvas` and `icon`; `none` stays a fixed-width column at every size) renders inside a `Sheet` with width `18rem` (`SIDEBAR_WIDTH_MOBILE`) and an `sr-only` title/description; desktop sidebar is hidden below `md` and shown at `md` and up [S151, S27].
- Widths: `--sidebar-width` default `16rem`, `--sidebar-width-icon` `3rem`; width transition `duration-200 ease-linear`; inset content uses `m-2 ml-0 rounded-xl shadow-sm` at `md` [S151, S11].
- Collapsed icon mode hides group labels (`-mt-8 opacity-0`) and sets menu buttons to `size-8` with `p-2`; `size="lg"` overrides the padding to `p-0`. It also hides submenus, badges, and group and menu actions, and `SidebarContent` stops scrolling. [S11, S151]

## Platform notes
- Plain React composition using Base UI `useRender` for menu buttons; mobile drawer uses shadcn `Sheet` (Base UI Dialog) [S151].

## Sources
- [S83] Sidebar docs — https://ui.shadcn.com/docs/components/base/sidebar (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/sidebar.md`)
- [S151] Sidebar registry source (`apps/v4/registry/bases/base/ui/sidebar.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/sidebar.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
- [S27] use-mobile hook (768px breakpoint) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/hooks/use-mobile.ts (checked 2026-12-22)
