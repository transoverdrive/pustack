# Pagination

**Read first for usage:** [shadcn docs](../docs/shadcn/pagination.mdx). This file adds selection notes, values, and corrections.

Pagination with page navigation, next and previous links. [S73]

## Use / avoid
- Use for pagination with page navigation, next and previous links [S73].
- Docs show page numbers, previous/next-only navigation (useful with rows-per-page selectors), and Next.js `<Link>` integration [S73].
- No explicit avoid rules on the shadcn docs page [S73].

## Variants
- **active page:** `PaginationLink` with `isActive` renders variant `outline` and `aria-current="page"`; inactive links use variant `ghost` [S141].
- **sizes:** `PaginationLink` size default `icon`; previous/next use size `default` with text hidden below `sm` [S141].

Composition:
```text
Pagination
└── PaginationContent
    ├── PaginationItem
    │   └── PaginationPrevious
    ├── PaginationItem
    │   └── PaginationLink
    ├── PaginationItem
    │   └── PaginationEllipsis
    └── PaginationItem
        └── PaginationNext
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-pagination-content` (source rule) | `gap-0.5` → `0.125rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-pagination-ellipsis` (source rule) | `size-8` → `2rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-pagination-previous` (source rule) | `pl-1.5!` → `0.375rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-pagination-next` (source rule) | `pr-1.5!` → `0.375rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`pagination.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S141, S17 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S141].

## Behavior
- `Pagination` is a `<nav role="navigation" aria-label="pagination">`; previous/next links have explicit `aria-label`s; `PaginationEllipsis` is `aria-hidden` with an `sr-only` "More pages" label [S141].
- Previous/next text shows at `sm` and above (`hidden sm:block`), using RTL-flipped chevrons [S141].

## Platform notes
- Plain React composition. `PaginationLink` renders its `<a>` through the Base UI-based `Button` with `nativeButton={false}`, which adds `role="button"`, so page links are announced as buttons. In the installed `pagination.tsx`, render a plain `<a>` styled with `buttonVariants` instead [S141].

## Sources
- [S73] Pagination docs — https://ui.shadcn.com/docs/components/base/pagination (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/pagination.md`)
- [S141] Pagination registry source (`apps/v4/registry/bases/base/ui/pagination.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/pagination.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
