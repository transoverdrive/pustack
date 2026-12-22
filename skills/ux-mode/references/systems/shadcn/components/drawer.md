# Drawer

**Read first for usage:** [shadcn docs](../docs/shadcn/drawer.mdx), [Base UI drawer](../docs/base-ui/drawer.mdx). This file adds selection notes, values, and corrections.

A drawer component for React. [S56]

## Use / avoid
- Use for a drawer with swipe-to-dismiss gestures, snap points, and nested drawer stacking [S56, S210].
- Base UI: if you do not need gestures or snap points, use Dialog instead; use a positioned Dialog for a panel that slides in from the edge without gesture support [S210].
- Use `swipeDirection` to set the side, `showSwipeHandle` to render a swipe handle, and `h-*`/`max-h-*` or `w-*`/`max-w-*` on `DrawerContent` to customize size [S56].
- Pass the button to `DrawerTrigger` / `DrawerClose` with the `render` prop [S56].
- Always include `DrawerTitle`; it names the drawer for assistive technology [S210].
- Base UI: when a bottom drawer contains form fields, wrap `DrawerContent` in `Drawer.VirtualKeyboardProvider`, inside the shadcn `Drawer`, so the focused field stays visible above the software keyboard. Import the provider from `@base-ui/react/drawer`; the shadcn file does not export it [S210].
- `DrawerContent` has no built-in close button; include a visible `DrawerClose`, usually in `DrawerFooter` [S124, S56].
- Docs note the current Base UI Drawer replaces Vaul (the page documents migration: "instead of Vaul") [S56].

## Variants
- **swipeDirection:** `down` (default), `up`, `left`, `right`; sets swipe axis y/x [S124, S56].
- **modal:** `true` by default; `modal={false}` opts out of focus trapping (`disablePointerDismissal` keeps it open on outside clicks) [S124, S210].
- **snapPoints:** optional; vertical drawers only (`swipeDirection` `down` / `up`). Numbers from `0` to `1` are fractions of the viewport height, larger numbers are pixels, and strings take `px` or `rem` [S124, S56].
- **showSwipeHandle:** `false` by default; renders `DrawerSwipeHandle` when true [S124, S56].

Composition:
```text
Drawer
├── DrawerTrigger
└── DrawerContent
    ├── DrawerHeader
    │   ├── DrawerTitle
    │   └── DrawerDescription
    └── DrawerFooter
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Drawer popup width (x axis) | `--drawer-content-width:75%` → `75%`; `sm:` `24rem` (`--container-sm`) | Tailwind class / CSS value | S124, S17 |
| Drawer popup max height (y axis) | `calc(100dvh-6rem)` → `calc(100dvh - 6rem)` | Tailwind arbitrary value | S124 |
| Transitions | `duration-450` → `450ms`; `ease-[cubic-bezier(0.22,1,0.36,1)]` → `cubic-bezier(0.22,1,0.36,1)`; ending duration `calc(var(--drawer-swipe-strength)*400ms)` | Tailwind class / CSS value | S124, S17 |
| Overlay | `duration-450` → `450ms`; `ease-[cubic-bezier(0.32,0.72,0,1)]` → `cubic-bezier(0.32,0.72,0,1)` | Tailwind class / CSS value | S124, S17 |
| Swipe handle (`.cn-drawer-swipe-handle`, used by `DrawerSwipeHandle`) | `after:h-1` → `0.25rem`; `after:w-24` → `6rem`; `after:w-1` → `0.25rem`; `after:h-24` → `6rem`; `h-3` / `w-3` → `0.75rem`; `duration-200` → `200ms` | Tailwind class / CSS value | S11, S124, S17 |
| Drawer header padding (`.cn-drawer-header-base`, used by `DrawerHeader`) | `p-4` → `1rem`; `pb-0` → `0`; `gap-0.5` → `0.125rem`; `md:gap-0.5` → `0.125rem` [md (>= 48rem)] | Tailwind class / CSS value | S11, S124, S17 |
| Drawer footer padding (`.cn-drawer-footer-base`, used by `DrawerFooter`) | `p-4` → `1rem`; `pt-0` → `0`; `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S124, S17 |
| `.cn-drawer-title` (source rule, used by `DrawerTitle`) | `text-base` → `1rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-drawer-description` (source rule, used by `DrawerDescription`) | `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-drawer-popup` (source rule, used by `DrawerContent` popup) | `text-sm` → `0.875rem`; `data-[swipe-direction=down]:rounded-t-xl` → `0.875rem`; `data-[swipe-direction=left]:rounded-r-xl` → `0.875rem`; `data-[swipe-direction=right]:rounded-l-xl` → `0.875rem`; `data-[swipe-direction=up]:rounded-b-xl` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-drawer-content-base` (source rule, used by Base UI `DrawerContent`) | `duration-300` → `300ms`; `ease-[cubic-bezier(0.45,1.005,0,1.005)]` → `cubic-bezier(0.45,1.005,0,1.005)`; `rounded-[inherit]` → `inherit` | Tailwind class / CSS value | S11, S124, S17 |

### Legacy / unapplied stylesheet rules

These rules exist in `style-nova.css` but are not used by the active Base UI `drawer.tsx` implementation (which uses `.cn-drawer-popup`, `.cn-drawer-content-base`, `.cn-drawer-swipe-handle`, `.cn-drawer-header-base`, `.cn-drawer-footer-base`); do not treat them as rendered Base UI defaults. [S11, S124]

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-drawer-content` (legacy/Vaul-oriented stylesheet rule: `data-[vaul-drawer-direction=…]`) | `h-auto` → `auto`; `text-sm` → `0.875rem`; `data-[vaul-drawer-direction=bottom]:rounded-t-xl` → `0.875rem`; `data-[vaul-drawer-direction=left]:rounded-r-xl` → `0.875rem`; `data-[vaul-drawer-direction=right]:rounded-l-xl` → `0.875rem`; `data-[vaul-drawer-direction=top]:rounded-b-xl` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-drawer-handle` (legacy/unapplied stylesheet rule; separate from active `.cn-drawer-swipe-handle`) | `h-1` → `0.25rem`; `w-[100px]` → `100px`; `rounded-full` → `calc(infinity * 1px)`; `mt-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-drawer-header` (unapplied by active Base UI source; active `DrawerHeader` uses `.cn-drawer-header-base`) | `gap-0.5` → `0.125rem`; `p-4` → `1rem`; `md:gap-0.5` → `0.125rem` [md (>= 48rem)] | Tailwind class / CSS value | S11, S17 |
| `.cn-drawer-footer` (unapplied by active Base UI source; active `DrawerFooter` uses `.cn-drawer-footer-base`) | `gap-2` → `0.5rem`; `p-4` → `1rem` | Tailwind class / CSS value | S11, S17 |

## States
- Inline TSX state classes — `data-ending-style:pointer-events-none`; `data-ending-style:opacity-0`; `data-ending-style:duration-[calc(var(--drawer-swipe-strength)*400ms)]`; `data-starting-style:opacity-0`; `data-swiping:duration-0`; `active:cursor-grabbing`; `data-ending-style:transform-(--closed-transform)`; `data-ending-style:opacity-[0.9999]`; `data-ending-style:data-nested-drawer-swiping:duration-[calc(var(--drawer-swipe-strength)*400ms)]`; `data-starting-style:transform-(--closed-transform)`; `data-ending-style:data-swiping:duration-[calc(var(--drawer-swipe-strength)*400ms)]` [S124]

## Behavior
- Base UI Drawer supports swipe gestures to dismiss, snap points, and nested drawers; `data-base-ui-swipe-ignore` opts a descendant out of swipe dismissal [S210].
- `DrawerContent` sets width `75%` on the x axis and `sm` width `24rem`; y-axis max height is `calc(100dvh-6rem)`; transition duration `450ms` with `cubic-bezier(0.22,1,0.36,1)` (overlay `450ms`, `cubic-bezier(0.32,0.72,0,1)`) [S124].
- Content does not scroll by itself: make the scroll region a flex item with its own overflow (`flex-1 overflow-y-auto`), and avoid `h-full`, which does not resolve inside a content-sized drawer [S56, S124].
- Swipe handle is a bar (`after:h-1` / `after:w-24` for y-axis; `after:w-1` / `after:h-24` for x-axis) positioned by direction [S11].

## Platform notes
- Uses Base UI Drawer (`@base-ui/react/drawer`); docs include an iOS Safari note that the overlay is absolutely positioned and needs a positioned `body` [S124, S56].

## Sources
- [S56] Drawer docs — https://ui.shadcn.com/docs/components/base/drawer (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/drawer.md`)
- [S124] Drawer registry source (`apps/v4/registry/bases/base/ui/drawer.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/drawer.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S210] Base UI Drawer — https://base-ui.com/react/components/drawer (checked 2026-12-22; fetched as `https://base-ui.com/react/components/drawer.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
