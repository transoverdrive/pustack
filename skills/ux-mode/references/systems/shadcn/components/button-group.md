# Button Group

**Read first for usage:** [shadcn docs](../docs/shadcn/button-group.mdx). This file adds selection notes, values, and corrections.

A container that groups related buttons together with consistent styling. [S41]

## Use / avoid
- Use to group related buttons together with consistent styling [S41].
- Use with a Popover, Select, or Input Group as shown in docs examples [S41].
- Use a separator between non-outline buttons (recommended); outline needs none [S41].
- No explicit avoid rules on the shadcn docs page [S41].

## Variants
- **orientation:** `horizontal` (default on `ButtonGroup`), `vertical`; `ButtonGroupSeparator` defaults to `vertical` [S41, S111].
- **parts:** `ButtonGroup` and `ButtonGroupSeparator` accept `orientation`; `ButtonGroupText` accepts `render` [S41, S111].

Composition:
```text
ButtonGroup
├── Button or Input
├── ButtonGroupSeparator
└── ButtonGroupText
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-button-group-orientation-horizontal` (source rule) | `[&>[data-slot]:not(:has(~[data-slot]))]:rounded-r-lg!` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-button-group-orientation-vertical` (source rule) | `[&>[data-slot]:not(:has(~[data-slot]))]:rounded-b-lg!` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-button-group-text` (source rule) | `gap-2` → `0.5rem`; `rounded-lg` → `0.625rem`; `px-2.5` → `0.625rem`; `text-sm` → `0.875rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`button-group.tsx`) | `*:focus-visible:z-10` → `10` | Tailwind class / CSS value | S111, S17 |
| Inline TSX classes (`button-group.tsx`) | `data-horizontal:w-auto` → `auto`; `data-vertical:h-auto` → `auto` | Tailwind class / CSS value | S111, S17 |

## States
- Inline TSX state classes — `*:focus-visible:relative`; `*:focus-visible:z-10` [S111]

## Behavior
- Rounds the trailing item in horizontal orientation and the bottom item in vertical orientation (`rounded-r-lg` / `rounded-b-lg`); nested `ButtonGroup`s are spaced `0.5rem` apart (`has-[>[data-slot=button-group]]:gap-2`) [S11].
- When used with a `Select`, the select trigger as last child gets the right radius; buttons inside inherit rounded group corners [S11].

## Platform notes
- Plain React container using Base UI `useRender`; no stateful primitive [S111].

## Sources
- [S41] Button Group docs — https://ui.shadcn.com/docs/components/base/button-group (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/button-group.md`)
- [S111] Button Group registry source (`apps/v4/registry/bases/base/ui/button-group.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/button-group.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
