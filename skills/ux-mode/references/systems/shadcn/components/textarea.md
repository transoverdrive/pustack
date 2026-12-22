# Textarea

**Read first for usage:** [shadcn docs](../docs/shadcn/textarea.mdx). This file adds selection notes, values, and corrections.

Displays a form textarea or a component that looks like a textarea. [S90]

## Use / avoid
- Use as a multi-line text input [S90].
- Use `Field`, `FieldLabel`, and `FieldDescription` to create a textarea with a label and description [S90].
- Use `aria-invalid` to mark invalid and add `data-invalid` on `Field`; use `disabled` and add `data-disabled` on `Field` for disabled styling [S90].

## Variants
- **states:** disabled, invalid (`aria-invalid`), focus-visible [S90, S11].
- **sizing:** source defaults to content sizing (`field-sizing-content` → `field-sizing: content`), minimum height `min-h-16` (`4rem`), and full width `w-full` (`100%`); consumer can override with `rows`, `className`, etc. Content sizing relies on CSS `field-sizing: content`, which Tailwind documents as a bleeding-edge feature with limited browser support [S158, S228, S229].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-textarea` (source rule) | `rounded-lg` → `0.625rem`; `px-2.5` → `0.625rem`; `py-2` → `0.5rem`; `text-base` → `1rem`; `md:text-sm` → `0.875rem` [md (>= 48rem)] | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`textarea.tsx`) | `field-sizing-content` → `field-sizing: content`; `min-h-16` → `4rem`; `w-full` → `100%` | Tailwind class / CSS value | S158, S228, S17 |

## States
- `.cn-textarea` — `focus-visible:border-ring`; `focus-visible:ring-ring/50`; `aria-invalid:ring-destructive/20`; `dark:aria-invalid:ring-destructive/40`; `aria-invalid:border-destructive`; `dark:aria-invalid:border-destructive/50`; `disabled:bg-input/50`; `dark:disabled:bg-input/80`; `focus-visible:ring-3`; `aria-invalid:ring-3` [S11]
- Inline TSX state classes — `placeholder:text-muted-foreground`; `disabled:cursor-not-allowed`; `disabled:opacity-50` [S158]

## Behavior
- Native `<textarea>` with `data-slot="textarea"`; text base size on mobile (`text-base`) and `text-sm` at `md` (`48rem`) [S158, S11].

## Platform notes
- Plain React `<textarea>`; no Base UI primitive [S158].
- Content sizing uses CSS `field-sizing: content`; Tailwind docs list `field-sizing: content` among bleeding-edge features with limited browser support [S229].

## Sources
- [S90] Textarea docs — https://ui.shadcn.com/docs/components/base/textarea (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/textarea.md`)
- [S158] Textarea registry source (`apps/v4/registry/bases/base/ui/textarea.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/textarea.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S228] Tailwind CSS docs: field-sizing — https://tailwindcss.com/docs/field-sizing (checked 2026-12-22)
- [S229] Tailwind CSS docs: Compatibility — https://tailwindcss.com/docs/compatibility (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
