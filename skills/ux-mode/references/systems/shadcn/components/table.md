# Table

**Read first for usage:** [shadcn docs](../docs/shadcn/table.mdx). This file adds selection notes, values, and corrections.

A responsive table component. [S88]

## Use / avoid
- Use as a responsive table component [S88].
- Use `TableFooter` for a footer; combine with `@tanstack/react-table` for complex data tables with sorting, filtering, and pagination (see `data-table`) [S88].
- No explicit avoid rules on the shadcn docs page [S88].

## Variants
- **parts:** `Table`, `TableHeader`, `TableBody`, `TableFooter`, `TableHead`, `TableRow`, `TableCell`, `TableCaption` [S88].

Composition:
```text
Table
├── TableCaption
├── TableHeader
│   └── TableRow
│       ├── TableHead
│       ├── TableHead
│       ├── TableHead
│       └── TableHead
├── TableBody
│   ├── TableRow
│   │   ├── TableCell
│   │   ├── TableCell
│   │   ├── TableCell
│   │   └── TableCell
│   └── TableRow
│       ├── TableCell
│       ├── TableCell
│       ├── TableCell
│       └── TableCell
└── TableFooter
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-table-container` (source rule) | `w-full` → `100%` | Tailwind class / CSS value | S11, S17 |
| `.cn-table` (source rule) | `w-full` → `100%`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-table-footer` (source rule) | `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-table-head` (source rule) | `h-10` → `2.5rem`; `px-2` → `0.5rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-table-cell` (source rule) | `p-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-table-caption` (source rule) | `text-sm` → `0.875rem`; `mt-4` → `1rem` | Tailwind class / CSS value | S11, S17 |

## States
- `.cn-table-row` — `hover:bg-muted/50` [S11]

## Behavior
- Wraps the table in an overflow-x-auto container (`relative w-full overflow-x-auto`); table is `w-full caption-bottom text-sm` [S156, S11].
- Rows highlight on hover (`hover:bg-muted/50`) and show selected state via `data-[state=selected]:bg-muted`; the `.cn-table-head` and `.cn-table-cell` rules include `[&:has([role=checkbox])]:pr-0`, which removes right padding (`pr-0`) from a header or cell that contains an element with `role=checkbox` [S11].

## Platform notes
- Plain React table primitives with `data-slot` attributes; no Base UI primitive [S156].

## Sources
- [S88] Table docs — https://ui.shadcn.com/docs/components/base/table (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/table.md`)
- [S156] Table registry source (`apps/v4/registry/bases/base/ui/table.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/table.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
