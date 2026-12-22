# Button

**Read first for usage:** [shadcn docs](../docs/shadcn/button.mdx), [Base UI button](../docs/base-ui/button.mdx). This file adds selection notes, values, and corrections.

Displays a button or a component that looks like a button. [S40]

## Use / avoid
- Use to trigger an action or render something that looks like a button [S40].
- Use `size="icon"` (or `icon-xs`, `icon-sm`, `icon-lg`) for icon-only buttons with an `aria-label`, as in docs examples [S40].
- Use the `buttonVariants` helper to style a link like a button; docs explicitly say **do not** use `<Button render={<a />} nativeButton={false} />` for links because Base UI Button always applies `role="button"`. Use `buttonVariants` with a plain `<a>` tag instead [S40].

## Variants
- **variant:** `default`, `outline`, `secondary`, `ghost`, `destructive`, `link` (default `default`) [S40].
- **size:** `default`, `xs`, `sm`, `lg`, `icon`, `icon-xs`, `icon-sm`, `icon-lg` (default `default`) [S40].
- **rounded:** add `rounded-full` for a pill shape [S40].
- **loading:** render `<Spinner data-icon="inline-start" />` inside a disabled Button [S40].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-button` (source rule) | `rounded-lg` → `0.625rem`; `text-sm` → `0.875rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-button-size-xs` (source rule) | `h-6` → `1.5rem`; `gap-1` → `0.25rem`; `rounded-[min(var(--radius-md),10px)]` → `min(var(--radius-md),10px)`; `in-data-[slot=button-group]:rounded-lg` → `0.625rem`; `px-2` → `0.5rem`; `has-data-[icon=inline-start]:pl-1.5` / `has-data-[icon=inline-end]:pr-1.5` → `0.375rem`; `text-xs` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-button-size-sm` (source rule) | `h-7` → `1.75rem`; `gap-1` → `0.25rem`; `rounded-[min(var(--radius-md),12px)]` → `min(var(--radius-md),12px)`; `in-data-[slot=button-group]:rounded-lg` → `0.625rem`; `px-2.5` → `0.625rem`; `has-data-[icon=inline-start]:pl-1.5` / `has-data-[icon=inline-end]:pr-1.5` → `0.375rem`; `text-[0.8rem]` → `0.8rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-button-size-default` (source rule) | `h-8` → `2rem`; `gap-1.5` → `0.375rem`; `px-2.5` → `0.625rem`; `has-data-[icon=inline-start]:pl-2` / `has-data-[icon=inline-end]:pr-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-button-size-lg` (source rule) | `h-9` → `2.25rem`; `gap-1.5` → `0.375rem`; `px-2.5` → `0.625rem`; `has-data-[icon=inline-start]:pl-2` / `has-data-[icon=inline-end]:pr-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-button-size-icon-xs` (source rule) | `size-6` → `1.5rem`; `rounded-[min(var(--radius-md),10px)]` → `min(var(--radius-md),10px)`; `in-data-[slot=button-group]:rounded-lg` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-button-size-icon-sm` (source rule) | `size-7` → `1.75rem`; `rounded-[min(var(--radius-md),12px)]` → `min(var(--radius-md),12px)`; `in-data-[slot=button-group]:rounded-lg` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-button-size-icon` (source rule) | `size-8` → `2rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-button-size-icon-lg` (source rule) | `size-9` → `2.25rem` | Tailwind class / CSS value | S11, S17 |

## States
- `.cn-button` — `focus-visible:border-ring`; `focus-visible:ring-ring/50`; `aria-invalid:ring-destructive/20`; `dark:aria-invalid:ring-destructive/40`; `aria-invalid:border-destructive`; `dark:aria-invalid:border-destructive/50`; `focus-visible:ring-3`; `aria-invalid:ring-3`; `active:not-aria-[haspopup]:translate-y-px` [S11]
- `.cn-button-variant-default` — `hover:bg-primary/80` [S11]
- `.cn-button-variant-outline` — `hover:bg-muted`; `hover:text-foreground`; `dark:hover:bg-input/50`; `aria-expanded:bg-muted`; `aria-expanded:text-foreground` [S11]
- `.cn-button-variant-secondary` — `hover:bg-[color-mix(in_oklch,var(--secondary),var(--foreground)_5%)]`; `aria-expanded:bg-secondary`; `aria-expanded:text-secondary-foreground` [S11]
- `.cn-button-variant-ghost` — `hover:bg-muted`; `hover:text-foreground`; `dark:hover:bg-muted/50`; `aria-expanded:bg-muted`; `aria-expanded:text-foreground` [S11]
- `.cn-button-variant-destructive` — `hover:bg-destructive/20`; `focus-visible:ring-destructive/20`; `dark:focus-visible:ring-destructive/40`; `focus-visible:border-destructive/40`; `dark:hover:bg-destructive/30` [S11]
- Inline TSX state classes — `disabled:pointer-events-none`; `disabled:opacity-50` [S110]

## Behavior
- Renders a Base UI Button (`@base-ui/react/button`); variant and size map to `cn-button-*` classes [S110].
- Tailwind v4 uses `cursor: default` for buttons; docs give an opt-in CSS snippet (`cursor: pointer`) or `npx shadcn@latest init --pointer` to restore pointer cursor [S40].
- The base class translates active non-popup buttons by 1px (`active:not-aria-[haspopup]:translate-y-px`) [S11].

## Platform notes
- Uses Base UI Button (`@base-ui/react/button`); to render a semantic link, use `buttonVariants` on `<a>` rather than the Button primitive [S40, S110].

## Sources
- [S40] Button docs — https://ui.shadcn.com/docs/components/base/button (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/button.md`)
- [S110] Button registry source (`apps/v4/registry/bases/base/ui/button.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/button.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
