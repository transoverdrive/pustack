# Input

**Read first for usage:** [shadcn docs](../docs/shadcn/input.mdx), [Base UI input](../docs/base-ui/input.mdx). This file adds selection notes, values, and corrections.

A text input component for forms and user data entry with built-in styling and accessibility features. [S61]

## Use / avoid
- Use as a text input for forms and user data entry [S61].
- Use `Field`, `FieldLabel`, and `FieldDescription` for label/helper text; use `FieldGroup` for multiple fields and `type="file"` for file input [S61].
- Use `InputGroup` when icons, text, or buttons need to sit inside the input [S61].
- Use `aria-invalid` to mark the input invalid and add `data-invalid` on `Field`; use `disabled` and `data-disabled` on `Field` for disabled styling [S61].

## Variants
- **types:** native input attributes (`type="file"`, etc.) [S61].
- **states:** disabled, invalid (`aria-invalid`), file-selected styling, placeholder [S61, S11].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-input` (source rule) | `h-8` → `2rem`; `rounded-lg` → `0.625rem`; `px-2.5` → `0.625rem`; `py-1` → `0.25rem`; `text-base` → `1rem`; `file:h-6` → `1.5rem`; `md:text-sm` → `0.875rem` [md (>= 48rem)]; `file:text-sm` → `0.875rem`; `file:font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`input.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S129, S17 |

## States
- `.cn-input` — `focus-visible:border-ring`; `focus-visible:ring-ring/50`; `aria-invalid:ring-destructive/20`; `dark:aria-invalid:ring-destructive/40`; `aria-invalid:border-destructive`; `dark:aria-invalid:border-destructive/50`; `disabled:bg-input/50`; `dark:disabled:bg-input/80`; `file:h-6`; `file:text-sm` [S11]
- Inline TSX state classes — `file:inline-flex`; `file:border-0`; `file:bg-transparent`; `file:text-foreground`; `placeholder:text-muted-foreground`; `disabled:pointer-events-none`; `disabled:cursor-not-allowed`; `disabled:opacity-50` [S129]

## Behavior
- Wraps Base UI Input (`@base-ui/react/input`); renders a native input element with `data-slot="input"` [S129].
- Focus-visible uses border `ring` and `ring-3`; invalid state uses destructive border/ring [S11].

## Platform notes
- Uses Base UI Input (`@base-ui/react/input`) [S129].

## Sources
- [S61] Input docs — https://ui.shadcn.com/docs/components/base/input (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/input.md`)
- [S129] Input registry source (`apps/v4/registry/bases/base/ui/input.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/input.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
