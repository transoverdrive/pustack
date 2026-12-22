# Scroll Area

**Read first for usage:** [shadcn docs](../docs/shadcn/scroll-area.mdx), [Base UI scroll-area](../docs/base-ui/scroll-area.mdx). This file adds selection notes, values, and corrections.

Augments native scroll functionality for custom, cross-browser styling. [S79]

## Use / avoid
- Use to augment native scroll functionality with custom, cross-browser styled scrollbars [S79].
- Use `ScrollBar` with `orientation="horizontal"` for horizontal scrolling [S79].
- Base UI guideline: wrap content in `ScrollArea.Content` so scrollbars update when content changes size and scrolling stays fast in Safari with many elements [S218]. The shadcn `ScrollArea` does not render it; if you need this, add it inside the Viewport in `scroll-area.tsx` [S147].

## Variants
- **ScrollBar orientation:** `vertical` (default), `horizontal` [S79, S147].
- **parts:** `ScrollArea`, `ScrollBar` [S79].

Composition:
```text
ScrollArea
└── ScrollBar
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-scroll-area-scrollbar` (source rule) | `data-horizontal:h-2.5` → `0.625rem`; `data-vertical:h-full` → `100%`; `data-vertical:w-2.5` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-scroll-area-thumb` (source rule) | `rounded-full` → `calc(infinity * 1px)` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`scroll-area.tsx`) | `rounded-[inherit]` → `inherit` | Tailwind class / CSS value | S147, S17 |

## States
- Inline TSX state classes — `focus-visible:ring-[3px]`; `focus-visible:ring-ring/50`; `focus-visible:outline-1` [S147]

## Behavior
- Wraps Base UI Scroll Area (`@base-ui/react/scroll-area`) with a viewport (`size-full`, focus-visible ring), automatic vertical `ScrollBar`, and corner; scrollbar is `w-2.5` / `h-2.5` (`0.625rem`) and thumb is `rounded-full` [S147, S11, S218].

## Platform notes
- Uses Base UI Scroll Area (`@base-ui/react/scroll-area`) [S147].

## Sources
- [S79] Scroll Area docs — https://ui.shadcn.com/docs/components/base/scroll-area (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/scroll-area.md`)
- [S147] Scroll Area registry source (`apps/v4/registry/bases/base/ui/scroll-area.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/scroll-area.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S218] Base UI Scroll Area — https://base-ui.com/react/components/scroll-area (checked 2026-12-22; fetched as `https://base-ui.com/react/components/scroll-area.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
