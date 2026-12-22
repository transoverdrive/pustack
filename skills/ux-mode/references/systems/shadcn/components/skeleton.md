# Skeleton

**Read first for usage:** [shadcn docs](../docs/shadcn/skeleton.mdx). This file adds selection notes, values, and corrections.

Use to show a placeholder while content is loading. [S84]

## Use / avoid
- Use to show a placeholder while content is loading [S84].
- No explicit avoid rules on the shadcn docs page [S84].

## Variants
- **single part:** `Skeleton` div; shape/size set via `className` [S152].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-skeleton` (source rule) | `rounded-md` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`skeleton.tsx`) | `animate-pulse` → `pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite` | Tailwind class / CSS value | S152, S17 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S152].

## Behavior
- Renders a `div` with `data-slot="skeleton"`, `bg-muted rounded-md` and Tailwind `animate-pulse` (`pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite`) [S11, S17].
- Source has no ARIA attributes or role; it is purely a visual placeholder [S152].

## Platform notes
- Plain React element; no Base UI primitive [S152].

## Sources
- [S84] Skeleton docs — https://ui.shadcn.com/docs/components/base/skeleton (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/skeleton.md`)
- [S152] Skeleton registry source (`apps/v4/registry/bases/base/ui/skeleton.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/skeleton.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
