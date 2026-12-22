# Switch

**Read first for usage:** [shadcn docs](../docs/shadcn/switch.mdx), [Base UI switch](../docs/base-ui/switch.mdx). This file adds selection notes, values, and corrections.

A control that allows the user to toggle between checked and not checked. [S87]

## Use / avoid
- Use to let the user toggle between checked and not checked [S87].
- Use the `size` prop to change switch size; docs show `size="sm"` and `size="default"` [S87, S155].
- Base UI: switch form controls must have an accessible name; it can be created using a `<label>` element or the `Field` component [S222].

## Variants
- **size:** `default`, `sm` (default `default`) [S87, S155].
- **states:** checked (`data-checked`), unchecked (`data-unchecked`), disabled (`data-disabled`), invalid (`aria-invalid`) [S11, S87].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-switch` (source rule) | `rounded-full` → `calc(infinity * 1px)`; `data-[size=default]:h-[18.4px]` → `18.4px`; `data-[size=default]:w-[32px]` → `32px`; `data-[size=sm]:h-[14px]` → `14px`; `data-[size=sm]:w-[24px]` → `24px` | Tailwind class / CSS value | S11, S17 |
| `.cn-switch-thumb` (source rule) | `rounded-full` → `calc(infinity * 1px)`; `group-data-[size=default]/switch:size-4` → `1rem`; `group-data-[size=sm]/switch:size-3` → `0.75rem`; `group-data-[size=default]/switch:data-checked:translate-x-[calc(100%-2px)]` → `calc(100%-2px)`; `group-data-[size=sm]/switch:data-checked:translate-x-[calc(100%-2px)]` → `calc(100%-2px)` | Tailwind class / CSS value | S11, S17 |

## States
- `.cn-switch` — `data-checked:bg-primary`; `data-unchecked:bg-input`; `focus-visible:border-ring`; `focus-visible:ring-ring/50`; `aria-invalid:ring-destructive/20`; `dark:aria-invalid:ring-destructive/40`; `aria-invalid:border-destructive`; `dark:aria-invalid:border-destructive/50`; `dark:data-unchecked:bg-input/80`; `focus-visible:ring-3` [S11]
- `.cn-switch-thumb` — `dark:data-unchecked:bg-foreground`; `dark:data-checked:bg-primary-foreground`; `group-data-[size=default]/switch:data-checked:translate-x-[calc(100%-2px)]`; `group-data-[size=sm]/switch:data-checked:translate-x-[calc(100%-2px)]`; `group-data-[size=default]/switch:data-unchecked:translate-x-0`; `group-data-[size=sm]/switch:data-unchecked:translate-x-0` [S11]
- Inline TSX state classes — `data-disabled:cursor-not-allowed`; `data-disabled:opacity-50` [S155]

## Behavior
- Base UI Switch primitive toggles checked state; thumb translates by `calc(100%-2px)` when checked and returns to `0` when unchecked [S155, S11].

## Platform notes
- Uses Base UI Switch (`@base-ui/react/switch`) [S155].

## Sources
- [S87] Switch docs — https://ui.shadcn.com/docs/components/base/switch (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/switch.md`)
- [S155] Switch registry source (`apps/v4/registry/bases/base/ui/switch.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/switch.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S222] Base UI Switch — https://base-ui.com/react/components/switch (checked 2026-12-22; fetched as `https://base-ui.com/react/components/switch.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
