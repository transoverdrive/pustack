# Empty

**Read first for usage:** [shadcn docs](../docs/shadcn/empty.mdx). This file adds selection notes, values, and corrections.

Use the Empty component to display an empty state. [S58]

## Use / avoid
- Use to display an empty state [S58].
- Use `EmptyMedia` with `variant="icon"` (or default) to show an icon, avatar, or avatar group; add `border` (renders dashed) or `bg-*` utility classes for extra framing [S58].
- No explicit avoid rules on the shadcn docs page [S58].

## Variants
- **EmptyMedia variant:** `default`, `icon` (default `default`) [S58].
- **parts:** `Empty`, `EmptyHeader`, `EmptyMedia`, `EmptyTitle`, `EmptyDescription`, `EmptyContent` [S58].

Composition:
```text
Empty
├── EmptyHeader
│   ├── EmptyMedia
│   ├── EmptyTitle
│   └── EmptyDescription
└── EmptyContent
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-empty` (source rule) | `gap-4` → `1rem`; `rounded-xl` → `0.875rem`; `p-6` → `1.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-empty-header` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-empty-media` (source rule) | `mb-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-empty-media-icon` (source rule) | `size-8` → `2rem`; `rounded-lg` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-empty-title` (source rule) | `text-sm` → `0.875rem`; `font-medium` → `500`; `tracking-tight` → `-0.025em` | Tailwind class / CSS value | S11, S17 |
| `.cn-empty-content` (source rule) | `gap-2.5` → `0.625rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`empty.tsx`, `Empty`) | `w-full` → `100%` | Tailwind class / CSS value | S126, S17 |
| Inline TSX classes (`empty.tsx`, `EmptyHeader`) | `max-w-sm` → `24rem` | Tailwind class / CSS value | S126, S17 |
| Inline TSX classes (`empty.tsx`, `EmptyContent`) | `w-full` → `100%`; `max-w-sm` → `24rem` | Tailwind class / CSS value | S126, S17 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S126].

## Behavior
- Presentational flex layout centered horizontally and vertically; `EmptyHeader` and `EmptyContent` cap width at `max-w-sm` (`24rem`) [S11, S126].

## Platform notes
- Plain React composition; no Base UI primitive [S126].

## Sources
- [S58] Empty docs — https://ui.shadcn.com/docs/components/base/empty (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/empty.md`)
- [S126] Empty registry source (`apps/v4/registry/bases/base/ui/empty.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/empty.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
