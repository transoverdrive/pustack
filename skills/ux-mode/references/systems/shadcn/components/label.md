# Label

**Read first for usage:** [shadcn docs](../docs/shadcn/label.mdx). This file adds selection notes, values, and corrections.

Renders an accessible label associated with controls. [S66]

## Use / avoid
- Use to render an accessible label associated with a control [S66].
- For form fields, docs recommend the `Field` component (which composes `Label` with descriptions and errors) [S66].
- No explicit avoid rules on the shadcn docs page [S66].

## Variants
- **element:** native `<label>` with `data-slot="label"` [S134].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Label base | `text-sm` → `0.875rem`; `leading-none` → `1`; `font-medium` → `500`; `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-label` (source rule) | `gap-2` → `0.5rem`; `text-sm` → `0.875rem`; `leading-none` → `1`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |

## States
- `.cn-label` — `peer-disabled:opacity-50` [S11]
- Inline TSX state classes — `peer-disabled:cursor-not-allowed` [S134]

## Behavior
- Native label behavior; disabled styling is applied when inside a disabled `Field` group or when the peer control is disabled (`peer-disabled`, `group-data-[disabled=true]`) [S11, S134].

## Platform notes
- Plain React `<label>`; no Base UI primitive in source [S134].

## Sources
- [S66] Label docs — https://ui.shadcn.com/docs/components/base/label (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/label.md`)
- [S134] Label registry source (`apps/v4/registry/bases/base/ui/label.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/label.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
