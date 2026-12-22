# Popover

**Read first for usage:** [shadcn docs](../docs/shadcn/popover.mdx), [Base UI popover](../docs/base-ui/popover.mdx). This file adds selection notes, values, and corrections.

Displays rich content in a portal, triggered by a button. [S74]

## Use / avoid
- Use to display rich content in a portal, triggered by a button [S74].
- Use `align` on `PopoverContent` to control horizontal alignment; compose `PopoverHeader`, `PopoverTitle`, `PopoverDescription` for content [S74].
- No explicit avoid rules on the shadcn docs page [S74].

## Variants
- **placement defaults:** `side="bottom"`, `sideOffset={4}`, `align="center"`, `alignOffset={0}` [S142].
- **width:** `w-72` (`18rem`) default on `PopoverContent` [S142].
- **parts:** `Popover`, `PopoverTrigger`, `PopoverContent`, `PopoverHeader`, `PopoverTitle`, `PopoverDescription` [S74].

Composition:
```text
Popover
├── PopoverTrigger
└── PopoverContent
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-popover-content` (source rule) | `gap-2.5` → `0.625rem`; `rounded-lg` → `0.625rem`; `p-2.5` → `0.625rem`; `text-sm` → `0.875rem`; `shadow-md` (Tailwind --shadow-md); `duration-100` → `100ms` | Tailwind class / CSS value | S11, S17 |
| `.cn-popover-header` (source rule) | `gap-0.5` → `0.125rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-popover-title` (source rule) | `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`popover.tsx`) | `z-50` → `50` | Tailwind class / CSS value | S142, S17 |
| Inline TSX classes (`popover.tsx`) | `w-72` → `18rem`; `z-50` → `50` | Tailwind class / CSS value | S142, S17 |

## States
- `.cn-popover-content` — `data-open:animate-in`; `data-closed:animate-out`; `data-closed:fade-out-0`; `data-open:fade-in-0`; `data-closed:zoom-out-95`; `data-open:zoom-in-95` [S11]

## Behavior
- Base UI Popover manages open state, outside dismissal, and focus; popup renders in a portal positioned with `side` / `align` [S142, S215].
- Base UI example supports opening on hover with `openOnHover` and `delay` (in milliseconds); those are Base UI Popover options, not shadcn defaults [S215].

## Platform notes
- Uses Base UI Popover (`@base-ui/react/popover`) [S142].

## Sources
- [S74] Popover docs — https://ui.shadcn.com/docs/components/base/popover (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/popover.md`)
- [S142] Popover registry source (`apps/v4/registry/bases/base/ui/popover.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/popover.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S215] Base UI Popover — https://base-ui.com/react/components/popover (checked 2026-12-22; fetched as `https://base-ui.com/react/components/popover.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
