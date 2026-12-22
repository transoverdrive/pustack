# Tooltip

**Read first for usage:** [shadcn docs](../docs/shadcn/tooltip.mdx), [Base UI tooltip](../docs/base-ui/tooltip.mdx). This file adds selection notes, values, and corrections.

A popup that displays information related to an element when the element receives keyboard focus or the mouse hovers over it. [S94]

## Use / avoid
- Use as a popup that displays information related to an element when it receives keyboard focus or mouse hover [S94].
- Use `side` to change tooltip position; combine with `Kbd` for keyboard shortcuts and wrap disabled buttons in a `span` [S94].
- Base UI: prefer tooltips as visual labels only for sighted mouse and keyboard users; tooltips alone are not accessible to touch or screen reader users. Put important information in inline text or a Popover; info icons use Popover with `openOnHover`. Tooltips are disabled on touch [S227].
- Base UI: tooltips are not a replacement for labeling the trigger; the trigger must have an `aria-label` closely matching the tooltip content [S227].

## Variants
- **positioning defaults:** `side="top"`, `sideOffset={4}`, `align="center"`, `alignOffset={0}` [S162].
- **TooltipProvider delay:** default `0` [S162].
- **parts:** `TooltipProvider`, `Tooltip`, `TooltipTrigger`, `TooltipContent` [S94].

Composition:
```text
Tooltip
├── TooltipTrigger
└── TooltipContent
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-tooltip-content` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `px-3` → `0.75rem`; `py-1.5` → `0.375rem`; `text-xs` → `0.75rem`; `has-data-[slot=kbd]:pr-1.5` → `0.375rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-tooltip-arrow` (source rule) | `size-2.5` → `0.625rem`; `rounded-[2px]` → `2px`; `translate-y-[calc(-50%-2px)]` → `calc(-50%-2px)` | Tailwind class / CSS value | S11, S17 |
| `.cn-tooltip-arrow-logical` (source rule) | `data-[side=inline-end]:top-1/2!` → `50%`; `data-[side=inline-end]:-left-1` → `-0.25rem`; `data-[side=inline-end]:-translate-y-1/2` → `-50%`; `data-[side=inline-start]:top-1/2!` → `50%`; `data-[side=inline-start]:-right-1` → `-0.25rem`; `data-[side=inline-start]:-translate-y-1/2` → `-50%` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`tooltip.tsx`) | `z-50` → `50` | Tailwind class / CSS value | S162, S17 |
| Inline TSX classes (`tooltip.tsx`) | `max-w-xs` → `20rem`; `z-50` → `50` | Tailwind class / CSS value | S162, S17 |
| Inline TSX classes (`tooltip.tsx`) | `z-50` → `50`; `data-[side=bottom]:top-1` → `0.25rem`; `data-[side=left]:top-1/2!` → `50%`; `data-[side=left]:-right-1` → `-0.25rem`; `data-[side=left]:-translate-y-1/2` → `-50%`; `data-[side=right]:top-1/2!` → `50%`; `data-[side=right]:-left-1` → `-0.25rem`; `data-[side=right]:-translate-y-1/2` → `-50%`; `data-[side=top]:-bottom-2.5` → `-0.625rem` | Tailwind class / CSS value | S162, S17 |

## States
- `.cn-tooltip-content` — `data-open:animate-in`; `data-open:fade-in-0`; `data-open:zoom-in-95`; `data-closed:animate-out`; `data-closed:fade-out-0`; `data-closed:zoom-out-95` [S11]

## Behavior
- Base UI Tooltip opens on hover/focus of trigger, renders in a portal with an arrow, and is for sighted users; trigger naming must be provided separately [S162, S227].
- Content is `w-fit max-w-xs` (`20rem`), `rounded-md` (`0.5rem`), `px-3` (`0.75rem`), `py-1.5` (`0.375rem`), `text-xs` (`0.75rem`) with an arrow `size-2.5` (`0.625rem`) [S162, S11].

## Platform notes
- Uses Base UI Tooltip (`@base-ui/react/tooltip`) [S162].

## Sources
- [S94] Tooltip docs — https://ui.shadcn.com/docs/components/base/tooltip (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/tooltip.md`)
- [S162] Tooltip registry source (`apps/v4/registry/bases/base/ui/tooltip.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/tooltip.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S227] Base UI Tooltip — https://base-ui.com/react/components/tooltip (checked 2026-12-22; fetched as `https://base-ui.com/react/components/tooltip.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
