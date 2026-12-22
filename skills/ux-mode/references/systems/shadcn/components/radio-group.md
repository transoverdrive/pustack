# Radio Group

**Read first for usage:** [shadcn docs](../docs/shadcn/radio-group.mdx), [Base UI radio](../docs/base-ui/radio.mdx). This file adds selection notes, values, and corrections.

A set of checkable buttons—known as radio buttons—where no more than one of the buttons can be checked at a time. [S77]

## Use / avoid
- Use as a set of radio buttons where no more than one can be checked at a time [S77].
- Use `FieldSet` and `FieldLegend` to group radio items with a label and description; use `FieldLabel` to wrap the entire `Field` for a clickable card-style selection [S77].
- Base UI: radio group form controls must have an accessible name; it can be created using `<label>` elements, or the `Field` and `Fieldset` components [S217].

## Variants
- **states:** selected/unselected (`data-checked`), disabled (on group or item), invalid (`aria-invalid` on item + `data-invalid` on `Field`) [S77, S11].
- **layout:** `RadioGroup` is a grid with `gap-2` (`0.5rem`) [S11].

Composition:
```text
RadioGroup
├── RadioGroupItem
└── RadioGroupItem
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-radio-group` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-radio-group-item` (source rule) | `size-4` → `1rem`; `rounded-full` → `calc(infinity * 1px)` | Tailwind class / CSS value | S11, S17 |
| `.cn-radio-group-indicator` (source rule) | `size-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-radio-group-indicator-icon` (source rule) | `size-2` → `0.5rem`; `rounded-full` → `calc(infinity * 1px)`; `top-1/2` → `50%`; `left-1/2` → `50%`; `-translate-x-1/2` → `-50%`; `-translate-y-1/2` → `-50%` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`radio-group.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S145, S17 |

## States
- `.cn-radio-group-item` — `data-checked:bg-primary`; `data-checked:text-primary-foreground`; `dark:data-checked:bg-primary`; `data-checked:border-primary`; `aria-invalid:aria-checked:border-primary`; `aria-invalid:border-destructive`; `focus-visible:border-ring`; `focus-visible:ring-ring/50`; `focus-visible:ring-3` → `3px`; `aria-invalid:ring-destructive/20`; `dark:aria-invalid:ring-destructive/40`; `group-has-[:focus-visible]/field-label:ring-0` (in a card-style `FieldLabel` the card shows the ring, not the item) [S11]
- Inline TSX state classes — `disabled:cursor-not-allowed`; `disabled:opacity-50` [S145]

## Behavior
- Base UI Radio Group + Radio manage exclusive selection and keyboard navigation; group can be disabled as a whole and items can be invalidated [S77, S145, S217].
- Item indicator is a `size-2` (`0.5rem`) dot centered inside the `size-4` (`1rem`) radio circle [S11].

## Platform notes
- Uses Base UI Radio Group and Radio (`@base-ui/react/radio-group`, `@base-ui/react/radio`) [S145].

## Sources
- [S77] Radio Group docs — https://ui.shadcn.com/docs/components/base/radio-group (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/radio-group.md`)
- [S145] Radio Group registry source (`apps/v4/registry/bases/base/ui/radio-group.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/radio-group.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S217] Base UI Radio Group — https://base-ui.com/react/components/radio-group (checked 2026-12-22; fetched as `https://base-ui.com/react/components/radio-group.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
