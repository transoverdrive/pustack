# Toggle

**Read first for usage:** [shadcn docs](../docs/shadcn/toggle.mdx), [Base UI toggle](../docs/base-ui/toggle.mdx). This file adds selection notes, values, and corrections.

A two-state button that can be either on or off. [S92]

## Use / avoid
- Use as a two-state button that can be either on or off [S92].
- Use `variant="outline"` for an outline style and `size` (`default`, `sm`, `lg`) to change size [S92, S160].
- No explicit avoid rules on the shadcn docs page [S92].

## Variants
- **variant:** `default`, `outline` (default `default`) [S92, S160].
- **size:** `default`, `sm`, `lg` (default `default`) [S92, S160].
- **states:** pressed (`aria-pressed` / `data-[state=on]`), hover, focus-visible, invalid, disabled [S11, S160].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-toggle` (source rule) | `gap-1` → `0.25rem`; `rounded-lg` → `0.625rem`; `text-sm` → `0.875rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-toggle-size-default` (source rule) | `h-8` → `2rem`; `min-w-8` → `2rem`; `px-2.5` → `0.625rem`; `has-data-[icon=inline-end]:pr-2` → `0.5rem`; `has-data-[icon=inline-start]:pl-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-toggle-size-sm` (source rule) | `h-7` → `1.75rem`; `min-w-7` → `1.75rem`; `rounded-[min(var(--radius-md),12px)]` → `min(var(--radius-md),12px)`; `px-2.5` → `0.625rem`; `text-[0.8rem]` → `0.8rem`; `has-data-[icon=inline-end]:pr-1.5` → `0.375rem`; `has-data-[icon=inline-start]:pl-1.5` → `0.375rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-toggle-size-lg` (source rule) | `h-9` → `2.25rem`; `min-w-9` → `2.25rem`; `px-2.5` → `0.625rem`; `has-data-[icon=inline-end]:pr-2` → `0.5rem`; `has-data-[icon=inline-start]:pl-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |

## States
- `.cn-toggle` — `hover:text-foreground`; `aria-pressed:bg-muted`; `focus-visible:border-ring`; `focus-visible:ring-ring/50`; `aria-invalid:ring-destructive/20`; `dark:aria-invalid:ring-destructive/40`; `aria-invalid:border-destructive` [S11]
- `.cn-toggle-variant-outline` — `hover:bg-muted` [S11]
- Inline TSX state classes — `hover:bg-muted`; `focus-visible:ring-[3px]`; `disabled:pointer-events-none`; `disabled:opacity-50` [S160]

## Behavior
- Base UI Toggle primitive maintains pressed state; source applies muted background for pressed states (`aria-pressed:bg-muted`, `data-[state=on]:bg-muted`) [S160, S11].

## Platform notes
- Uses Base UI Toggle (`@base-ui/react/toggle`) [S160].

## Sources
- [S92] Toggle docs — https://ui.shadcn.com/docs/components/base/toggle (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/toggle.md`)
- [S160] Toggle registry source (`apps/v4/registry/bases/base/ui/toggle.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/toggle.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S225] Base UI Toggle — https://base-ui.com/react/components/toggle (checked 2026-12-22; fetched as `https://base-ui.com/react/components/toggle.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
