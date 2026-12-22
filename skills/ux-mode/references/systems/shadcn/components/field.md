# Field

**Read first for usage:** [shadcn docs](../docs/shadcn/field.mdx). This file adds selection notes, values, and corrections.

Combine labels, controls, and help text to compose accessible form fields and grouped inputs. [S59]

## Use / avoid
- Use to combine labels, controls, and help text to compose accessible form fields and grouped inputs [S59].
- Use `FieldGroup` for related fields, `FieldSet` + `FieldLegend` for groups, `FieldSeparator` between sections, and `Field` with orientation `vertical`, `horizontal`, or `responsive` [S59].
- `Field` does not tie the label to the control, although the docs say nested controls inherit labeling: match `htmlFor` on `FieldLabel` to the control's `id` [S127].
- `FieldError` renders a `role="alert"` error slot (or `errors` array) [S127].

## Variants
- **orientation:** `vertical` (default), `horizontal`, `responsive` [S59].
- **FieldLegend variant:** `legend` (default), `label` [S59].
- **invalid / disabled:** `data-invalid`/`data-disabled` on `Field` style it; also set `aria-invalid`/`disabled` on the control [S59].

Composition:
```text
Field
├── FieldLabel
├── Input / Textarea / Switch / Select
├── FieldDescription
└── FieldError
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Responsive orientation container query | `@md/field-group:flex-row` → row at `@container (width >= 28rem)` (`--container-md`) | Tailwind class / CSS value | S127, S17 |
| `.cn-field-set` (source rule) | `gap-4` → `1rem`; `has-[>[data-slot=checkbox-group]]:gap-3` → `0.75rem`; `has-[>[data-slot=radio-group]]:gap-3` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-field-legend` (source rule) | `mb-1.5` → `0.375rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-field-group` (source rule) | `gap-5` → `1.25rem`; `data-[slot=checkbox-group]:gap-3` → `0.75rem`; `*:data-[slot=field-group]:gap-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-field` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-field-content` (source rule) | `gap-0.5` → `0.125rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-field-label` (source rule) | `gap-2` → `0.5rem`; `leading-snug` → `1.375`; wrapping a `Field`: bordered card, `has-[>[data-slot=field]]:border`, `has-[>[data-slot=field]]:rounded-lg` → `0.625rem`, `*:data-[slot=field]:p-2.5` → `0.625rem`; checked: `has-data-checked:bg-primary/5`, `has-data-checked:border-primary/30` | Tailwind class / CSS value | S11, S17 |
| `.cn-field-title` (source rule) | `gap-2` → `0.5rem`; `leading-snug` → `1.375`; `text-sm` → `0.875rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-field-description` (source rule) | `text-sm` → `0.875rem`; `[[data-variant=legend]+&]:-mt-1.5` → `-0.375rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-field-separator` (source rule) | `h-5` → `1.25rem`; `text-sm` → `0.875rem`; `-my-2` → `-0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-field-separator-content` (source rule) | `px-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-field-error` (source rule) | `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`field.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S127, S17 |
| Inline TSX classes (`field.tsx`) | `*:w-full` → `100%`; `[&>.sr-only]:w-auto` → `auto` | Tailwind class / CSS value | S127, S17 |
| Inline TSX classes (`field.tsx`) | `*:w-full` → `100%`; `@md/field-group:*:w-auto` → `auto` [@md/field-group (@container >= 28rem)]; `[&>.sr-only]:w-auto` → `auto` | Tailwind class / CSS value | S127, S17 |
| Inline TSX classes (`field.tsx`) | `leading-snug` → `1.375` | Tailwind class / CSS value | S127, S17 |
| Inline TSX classes (`field.tsx`) | `has-[>[data-slot=field]]:w-full` → `100%` | Tailwind class / CSS value | S127, S17 |
| Inline TSX classes (`field.tsx`) | `leading-normal` → `1.5`; `font-normal` → `400` | Tailwind class / CSS value | S127, S17 |
| Inline TSX classes (`field.tsx`) | `nth-last-2:-mt-1` → `-0.25rem` | Tailwind class / CSS value | S127, S17 |
| Inline TSX classes (`field.tsx`) | `top-1/2` → `50%` | Tailwind class / CSS value | S127, S17 |
| Inline TSX classes (`field.tsx`) | `gap-1` → `0.25rem`; `ml-4` → `1rem` | Tailwind class / CSS value | S127, S17 |

## States
- `.cn-field-legend` — `data-[variant=label]:text-sm`; `data-[variant=legend]:text-base` [S11]
- `.cn-field-label` — `has-[>[data-slot=field]]:not-has-[:disabled,[data-disabled]]:hover:bg-muted/50` [S11]
- Inline TSX state classes — `group-has-data-horizontal/field:text-balance` [S127]

## Behavior
- `Field` renders `role="group"`; `responsive` orientation switches to row at `@md/field-group` (container query, Tailwind `--container-md: 28rem`); needs a `FieldGroup` ancestor (the query container), else it stays vertical [S127, S17].
- `FieldDescription` uses `leading-normal`; `FieldError` returns null when no content, dedupes errors, and renders a bullet list when multiple [S127].

## Platform notes
- Plain React composition using `Label` and `Separator`; no Base UI field primitive [S127].

## Sources
- [S59] Field docs — https://ui.shadcn.com/docs/components/base/field (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/field.md`)
- [S127] Field registry source (`apps/v4/registry/bases/base/ui/field.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/field.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
