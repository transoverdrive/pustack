# Badge

**Read first for usage:** [shadcn docs](../docs/shadcn/badge.mdx). This file adds selection notes, values, and corrections.

Displays a badge or a component that looks like a badge. [S37]

## Use / avoid
- Use for labels, status indicators, or anything that looks like a badge [S37].
- Use `render` to render a link as a badge; use `data-icon="inline-start"` / `data-icon="inline-end"` to place an icon [S37].
- No explicit avoid rules on the shadcn docs page [S37].

## Variants
- **variant:** `default`, `secondary`, `destructive`, `outline`, `ghost`, `link` (default `default`) [S37].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-badge` (source rule) | `h-5` → `1.25rem`; `gap-1` → `0.25rem`; `rounded-4xl` → `1.625rem`; `px-2` → `0.5rem`; `py-0.5` → `0.125rem`; `text-xs` → `0.75rem`; `font-medium` → `500`; `[&>svg]:size-3!` → `0.75rem`; `has-data-[icon=inline-end]:pr-1.5` → `0.375rem`; `has-data-[icon=inline-start]:pl-1.5` → `0.375rem` | Tailwind class / CSS value | S11, S17 |

## States
- `.cn-badge-variant-default` — `[a]:hover:bg-primary/80` [S11]
- `.cn-badge-variant-secondary` — `[a]:hover:bg-secondary/80` [S11]
- `.cn-badge-variant-outline` — `[a]:hover:bg-muted`; `[a]:hover:text-muted-foreground` [S11]
- `.cn-badge-variant-destructive` — `[a]:hover:bg-destructive/20`; `focus-visible:ring-destructive/20`; `dark:focus-visible:ring-destructive/40` [S11]
- `.cn-badge-variant-ghost` — `hover:bg-muted`; `hover:text-muted-foreground`; `dark:hover:bg-muted/50` [S11]
- `.cn-badge-variant-link` — `hover:underline` [S11]
- Inline TSX state classes — `focus-visible:border-ring`; `focus-visible:ring-[3px]`; `focus-visible:ring-ring/50`; `aria-invalid:border-destructive`; `aria-invalid:ring-destructive/20`; `dark:aria-invalid:ring-destructive/40` [S107]

## Behavior
- `Badge` renders a `span` by default and accepts `render` to change the element (for example a link) [S107].
- Icons have a fixed `size-3` (`0.75rem`) inside the badge [S11].

## Platform notes
- Uses Base UI `useRender` for polymorphism; no stateful primitive [S107].

## Sources
- [S37] Badge docs — https://ui.shadcn.com/docs/components/base/badge (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/badge.md`)
- [S107] Badge registry source (`apps/v4/registry/bases/base/ui/badge.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/badge.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
