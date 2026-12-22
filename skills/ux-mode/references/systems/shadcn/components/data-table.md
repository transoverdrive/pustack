# Data Table

**Read first for usage:** [shadcn docs](../docs/shadcn/data-table.mdx). This file adds selection notes, values, and corrections.

Powerful table and datagrids built using TanStack Table. [S52]

## Use / avoid
- Use when a table needs sorting, filtering, pagination, row selection, or column visibility beyond the basic `Table` component [S52].
- Build it from the `Table` component and TanStack Table; declare only the features you use with `tableFeatures()` (TanStack Table v9) [S52].
- There is no `data-table` component to install; the docs provide a guide for building your own with TanStack Table and `<Table />` [S52].

## Variants
- **recipe, not a registry UI component:** no `data-table.tsx` exists in `registry/bases/base/ui/`; use `Table` + `@tanstack/react-table` [S52].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Component source | No dedicated component/CSS; sizes come from `Table` (`table.md`) and the docs guide | — | S52 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S52].

## Behavior
- Docs example uses TanStack Table v9 feature flags (`columnFilteringFeature`, `columnVisibilityFeature`, `rowPaginationFeature`, `rowSelectionFeature`, `rowSortingFeature`) and renders row actions with `DropdownMenu` [S52].

## Platform notes
- Depends on `@tanstack/react-table` (v9 in current docs example) [S52].

## Sources
- [S52] Data Table docs — https://ui.shadcn.com/docs/components/base/data-table (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/data-table.md`)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
