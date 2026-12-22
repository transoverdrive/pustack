# Navigation Menu

**Read first for usage:** [shadcn docs](../docs/shadcn/navigation-menu.mdx), [Base UI navigation-menu](../docs/base-ui/navigation-menu.mdx). This file adds selection notes, values, and corrections.

A collection of links for navigating websites. [S72]

## Use / avoid
- Use as a collection of links for navigating websites [S72].
- Use `render` to compose a custom link component such as a Next.js `Link` [S72].
- For a top-level item that is a plain link, add `navigationMenuTriggerStyle()` to `NavigationMenuLink` so it matches the triggers [S72].
- Set `active` on the `NavigationMenuLink` of the current page; it adds `aria-current="page"` [S214].
- `NavigationMenuLink` does not close the menu when clicked by default; with client-side routing, set `closeOnClick` [S214].
- No explicit avoid rules on the shadcn docs page [S72].

## Variants
- **align:** `start` (default) on root/positioner; `side` `bottom` default, `sideOffset` `8`, `alignOffset` `0` [S140].
- **parts:** `NavigationMenu`, `NavigationMenuList`, `NavigationMenuItem`, `NavigationMenuTrigger`, `NavigationMenuContent`, `NavigationMenuLink`, `NavigationMenuPositioner`, `NavigationMenuIndicator` [S72].

Composition:
```text
NavigationMenu
└── NavigationMenuList
    ├── NavigationMenuItem
    │   ├── NavigationMenuTrigger
    │   └── NavigationMenuContent
    │       ├── NavigationMenuLink
    │       └── NavigationMenuLink
    └── NavigationMenuItem
        └── NavigationMenuLink
```

`NavigationMenuIndicator` is optional and must sit inside a `NavigationMenuItem`: it wraps the Base UI `Icon`, which throws an error outside an item. The docs composition places it outside; do not copy that [S140, S214].

## Size and layout

**Quick summary (effective defaults; raw rules below).**

| Item | Effective default | Variants | States | Behavior | Source IDs |
|---|---|---|---|---|---|
| Navigation Menu | `align="start"`; positioner `side="bottom"`, `sideOffset={8}`, `alignOffset={0}`; trigger `h-9` (`2.25rem`); link `p-2`; content `p-1` | `align`, `side`, offsets; documented parts only (no color/size variants in source) | trigger hover/focus/open/disabled; link hover/focus/active/focus-visible; popup and content `data-starting-style`/`data-ending-style`; content and positioner transition `0.35s` | Base UI Navigation Menu handles accessible menu navigation and viewport positioning; popup/positioner transitions `0.35s` with `cubic-bezier(0.22,1,0.36,1)`, popup ending `150ms`; nested inline submenus omit Portal and use `defaultValue`; legacy `.cn-navigation-menu-viewport` rule is not applied by active TSX | S72, S140, S11, S17, S214 |

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-navigation-menu-trigger` (source rule) | `rounded-lg` → `0.625rem`; `px-2.5` → `0.625rem`; `py-1.5` → `0.375rem`; `text-sm` → `0.875rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-navigation-menu-link` (source rule) | `gap-2` → `0.5rem`; `rounded-lg` → `0.625rem` (overridden by `in-data-[slot=navigation-menu-content]:rounded-md` → `0.5rem`); `p-2` → `0.5rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-navigation-menu-trigger-icon` (source rule) | `size-3` → `0.75rem`; `duration-300` → `300ms`; `ml-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-navigation-menu-content` (source rule) | `p-1` → `0.25rem`; `ease-[cubic-bezier(0.22,1,0.36,1)]` → `cubic-bezier(0.22,1,0.36,1)`; `group-data-[viewport=false]/navigation-menu:rounded-lg` → `0.625rem`; `group-data-[viewport=false]/navigation-menu:shadow` → `0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1)`; `group-data-[viewport=false]/navigation-menu:duration-300` → `300ms` | Tailwind class / CSS value | S11, S17 |
| `.cn-navigation-menu-indicator-arrow` (source rule) | `rounded-tl-sm` → `0.375rem`; `shadow-md` (Tailwind --shadow-md) | Tailwind class / CSS value | S11, S17 |
| `.cn-navigation-menu-positioner` (source rule) | `duration-300` → `300ms`; `ease-[cubic-bezier(0.22,1,0.36,1)]` → `cubic-bezier(0.22,1,0.36,1)`; `data-[side=bottom]:before:top-[-10px]` → `-10px` | Tailwind class / CSS value | S11, S17 |
| `.cn-navigation-menu-popup` (source rule) | `rounded-lg` → `0.625rem`; `shadow` → `0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1)`; `ease-[cubic-bezier(0.22,1,0.36,1)]` → `cubic-bezier(0.22,1,0.36,1)`; `data-ending-style:duration-150` → `150ms` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`navigation-menu.tsx`) | `h-9` → `2.25rem` | Tailwind class / CSS value | S140, S17 |
| Inline TSX classes (`navigation-menu.tsx`) | `h-full` → `100%`; `w-auto` → `auto`; `duration-[0.35s]` → `0.35s`; `data-ending-style:data-activation-direction=left:translate-x-[50%]` → `50%`; `data-ending-style:data-activation-direction=right:translate-x-[-50%]` → `-50%`; `data-starting-style:data-activation-direction=left:translate-x-[-50%]` → `-50%`; `data-starting-style:data-activation-direction=right:translate-x-[50%]` → `50%` | Tailwind class / CSS value | S140, S17 |
| Inline TSX classes (`navigation-menu.tsx`) | `h-(--positioner-height)` → `var(--positioner-height)`; `w-(--positioner-width)` → `var(--positioner-width)`; `max-w-(--available-width)` → `var(--available-width)`; `duration-[0.35s]` → `0.35s`; `z-50` → `50` | Tailwind class / CSS value | S140, S17 |
| Inline TSX classes (`navigation-menu.tsx`) | `h-(--popup-height)` → `var(--popup-height)`; `w-(--popup-width)` → `var(--popup-width)`; `duration-[0.35s]` → `0.35s`; `ease-[cubic-bezier(0.22,1,0.36,1)]` → `cubic-bezier(0.22,1,0.36,1)`; `xs:w-(--popup-width)` → `var(--popup-width)` | Tailwind class / CSS value | S140, S17 |
| Inline TSX classes (`navigation-menu.tsx`) | `h-1.5` → `0.375rem`; `z-1` → `1` | Tailwind class / CSS value | S140, S17 |
| Inline TSX classes (`navigation-menu.tsx`) | `h-2` → `0.5rem`; `w-2` → `0.5rem`; `top-[60%]` → `60%` | Tailwind class / CSS value | S140, S17 |
| Inline TSX classes (`navigation-menu.tsx`, active `Viewport`) | `relative`; `size-full` → `100%`; `overflow-hidden` | Tailwind class / CSS value | S140, S17 |

### Legacy / unapplied stylesheet rules

- `.cn-navigation-menu-viewport` (style-nova rule; **legacy/unapplied** — active Base UI `navigation-menu.tsx` renders `NavigationMenuPrimitive.Viewport` with `className="relative size-full overflow-hidden"` and does not reference this class): `rounded-lg` → `0.625rem`; `shadow` → `0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1)`; `duration-100` → `100ms`; states `data-open:animate-in`; `data-closed:animate-out`; `data-closed:zoom-out-90`; `data-open:zoom-in-90`. [S11, S140, S17]

## States
- `.cn-navigation-menu-trigger` — `hover:bg-muted`; `focus:bg-muted`; `data-open:hover:bg-muted`; `data-open:focus:bg-muted`; `data-open:bg-muted/50`; `focus-visible:ring-ring/50`; `data-popup-open:hover:bg-muted`; `focus-visible:ring-3`; `focus-visible:outline-1`; `disabled:opacity-50` [S11]
- `.cn-navigation-menu-link` — `data-active:focus:bg-muted`; `data-active:hover:bg-muted`; `data-active:bg-muted/50`; `focus-visible:ring-ring/50`; `hover:bg-muted`; `focus:bg-muted`; `focus-visible:ring-3`; `focus-visible:outline-1` [S11]
- `.cn-navigation-menu-content` — `group-data-[viewport=false]/navigation-menu:data-open:animate-in`; `group-data-[viewport=false]/navigation-menu:data-closed:animate-out`; `group-data-[viewport=false]/navigation-menu:data-closed:zoom-out-95`; `group-data-[viewport=false]/navigation-menu:data-open:zoom-in-95`; `group-data-[viewport=false]/navigation-menu:data-open:fade-in-0`; `group-data-[viewport=false]/navigation-menu:data-closed:fade-out-0` [S11]
- `.cn-navigation-menu-popup` — `data-ending-style:scale-90`; `data-ending-style:opacity-0`; `data-ending-style:duration-150`; `data-starting-style:scale-90`; `data-starting-style:opacity-0` [S11]
- Inline TSX state classes — `disabled:pointer-events-none`; `data-ending-style:data-activation-direction=left:translate-x-[50%]`; `data-ending-style:data-activation-direction=right:translate-x-[-50%]`; `data-starting-style:data-activation-direction=left:translate-x-[-50%]`; `data-starting-style:data-activation-direction=right:translate-x-[50%]`; `data-ending-style:opacity-0`; `data-starting-style:opacity-0`; `**:data-[slot=navigation-menu-link]:focus:ring-0`; `**:data-[slot=navigation-menu-link]:focus:outline-none` [S140]

## Behavior
- Base UI Navigation Menu provides accessible menu navigation and viewport positioning; active content/popup/positioner use the transitions and data-state classes listed above. The stylesheet's `.cn-navigation-menu-viewport` animation rule is legacy/unapplied: active `navigation-menu.tsx` renders the Base UI `Viewport` with `relative size-full overflow-hidden`. [S140, S214]
- Base UI note: for nested inline submenus that stay in the same panel, omit the nested Portal and render only List + Viewport with a `defaultValue`. Build this level from the Base UI parts, because the shadcn `NavigationMenu` always adds a Portal [S214, S140].
- Base UI: when content may not fit the viewport, limit the content and popup to `max-height: var(--available-height)` and let the content scroll [S214].
- Trigger has `h-9` (`2.25rem`) and `px-2.5 py-1.5`; links have `p-2` (`0.5rem`) and `text-sm` [S140, S11].

## Platform notes
- Uses Base UI Navigation Menu (`@base-ui/react/navigation-menu`) [S140].

## Sources
- [S72] Navigation Menu docs — https://ui.shadcn.com/docs/components/base/navigation-menu (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/navigation-menu.md`)
- [S140] Navigation Menu registry source (`apps/v4/registry/bases/base/ui/navigation-menu.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/navigation-menu.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S214] Base UI Navigation Menu — https://base-ui.com/react/components/navigation-menu (checked 2026-12-22; fetched as `https://base-ui.com/react/components/navigation-menu.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
