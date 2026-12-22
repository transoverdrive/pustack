# Checkbox

**Read first for usage:** [shadcn docs](../docs/shadcn/checkbox.mdx), [Base UI checkbox](../docs/base-ui/checkbox.mdx). This file adds selection notes, values, and corrections.

A control that allows the user to toggle between checked and not checked. [S46]

## Use / avoid
- Use to let the user toggle between checked and not checked [S46].
- Use `defaultChecked` for uncontrolled, or `checked` with `onCheckedChange` for controlled; use `FieldContent` / `FieldDescription` for helper text. Use multiple fields for a checkbox list. Use `disabled` to prevent interaction [S46].
- Base UI: the checkbox must have an accessible name; it can be created using a `<label>` element or the `Field` component [S204].

## Variants
- **state:** checked / unchecked / indeterminate (Base UI `checked`/`defaultChecked` are boolean; separate `indeterminate` boolean prop sets `data-indeterminate`) [S204, S116].
- **disabled:** `disabled` prop; field-level disabled styling via `data-disabled` [S46].
- **invalid:** `aria-invalid` on the checkbox; `data-invalid` on `Field` [S46].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-checkbox` (source rule) | `size-4` → `1rem`; `rounded-[4px]` → `4px` | Tailwind class / CSS value | S11, S17 |
| `.cn-checkbox-indicator` (source rule) | `[&>svg]:size-3.5` → `0.875rem` | Tailwind class / CSS value | S11, S17 |

## States
- `.cn-checkbox` — `data-checked:bg-primary`; `data-checked:text-primary-foreground`; `dark:data-checked:bg-primary`; `data-checked:border-primary`; `aria-invalid:aria-checked:border-primary`; `aria-invalid:border-destructive`; `dark:aria-invalid:border-destructive/50`; `focus-visible:border-ring`; `focus-visible:ring-ring/50`; `aria-invalid:ring-destructive/20` [S11]
- Inline TSX state classes — `disabled:cursor-not-allowed`; `disabled:opacity-50` [S116]

## Behavior
- Base UI Checkbox primitive manages checked state; the check icon indicator is shown when checked [S116].
- Source adds an invisible larger hit area via pseudo-element (`after:-inset-x-3 after:-inset-y-2`); use the primitive/Field for labels [S116].

## Platform notes
- Uses Base UI Checkbox (`@base-ui/react/checkbox`) [S116].

## Sources
- [S46] Checkbox docs — https://ui.shadcn.com/docs/components/base/checkbox (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/checkbox.md`)
- [S116] Checkbox registry source (`apps/v4/registry/bases/base/ui/checkbox.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/checkbox.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S204] Base UI Checkbox — https://base-ui.com/react/components/checkbox (checked 2026-12-22; fetched as `https://base-ui.com/react/components/checkbox.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
