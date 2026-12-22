# Breadcrumb

**Read first for usage:** [shadcn docs](../docs/shadcn/breadcrumb.mdx). This file adds selection notes, values, and corrections.

Displays the path to the current resource using a hierarchy of links. [S38]

## Use / avoid
- Use to display the path to the current resource as a hierarchy of links [S38].
- Use a custom component as `children` for `BreadcrumbSeparator` to create a custom separator; to use a custom link component from your routing library, you can use the `render` prop on `BreadcrumbLink` [S38].
- `BreadcrumbEllipsis` is `aria-hidden`, including its `More` text. When it is the only content of a menu trigger, give the trigger an `aria-label` [S108].
- No explicit avoid rules on the shadcn docs page [S38].

## Variants
- **parts:** `Breadcrumb`, `BreadcrumbList`, `BreadcrumbItem`, `BreadcrumbLink`, `BreadcrumbPage`, `BreadcrumbSeparator`, `BreadcrumbEllipsis` [S38].
- **states shown:** link hover (`hover:text-foreground`), current page (`text-foreground`), ellipsis collapsed item [S11, S38].

Composition:
```text
Breadcrumb
└── BreadcrumbList
    ├── BreadcrumbItem
    │   └── BreadcrumbLink
    ├── BreadcrumbSeparator
    ├── BreadcrumbItem
    │   └── BreadcrumbLink
    ├── BreadcrumbSeparator
    └── BreadcrumbItem
        └── BreadcrumbPage
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-breadcrumb-list` (source rule) | `gap-1.5` → `0.375rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-breadcrumb-item` (source rule) | `gap-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-breadcrumb-page` (source rule) | `font-normal` → `400` | Tailwind class / CSS value | S11, S17 |
| `.cn-breadcrumb-separator` (source rule) | `[&>svg]:size-3.5` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-breadcrumb-ellipsis` (source rule) | `size-5` → `1.25rem`; `[&>svg]:size-4` → `1rem` | Tailwind class / CSS value | S11, S17 |

## States
- `.cn-breadcrumb-link` — `hover:text-foreground` [S11]

## Behavior
- `BreadcrumbLink` renders an anchor-like link (Base UI `useRender`) and `BreadcrumbPage` marks the current page with `aria-current="page"` [S108].

## Platform notes
- Uses Base UI `useRender` / `merge-props`; no stateful primitive [S108].

## Sources
- [S38] Breadcrumb docs — https://ui.shadcn.com/docs/components/base/breadcrumb (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/breadcrumb.md`)
- [S108] Breadcrumb registry source (`apps/v4/registry/bases/base/ui/breadcrumb.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/breadcrumb.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
