# Item

**Read first for usage:** [shadcn docs](../docs/shadcn/item.mdx). This file adds selection notes, values, and corrections.

A versatile component for displaying content with media, title, description, and actions. [S64]

## Use / avoid
- Use as a flexible flex container for a title, description, media, and actions; group related items with `ItemGroup` [S64].
- `ItemGroup` sets `role="list"` but `Item` sets no role, so give each item `role="listitem"`. For a link item, put that role on a wrapper around it so the item stays a link [S132].
- Use `variant` (`default`, `outline`, `muted`) and `size` (`default`, `sm`, `xs`) to change the visual style and density; use `ItemMedia` with `variant="icon"` or `variant="image"` [S64].
- Use `render` to render the item as a link; use `Field` instead if the row contains a form input (checkbox, input, radio, select) [S64].
- Docs prose mentions `ItemMedia variant="avatar"`, but the current source defines only `default`, `icon`, `image`; treat `avatar` as `[unverified]` for this source version [S64, S132].

## Variants
- **variant:** `default`, `outline`, `muted` (default `default`) [S64].
- **size:** `default`, `sm`, `xs` (default `default`) [S64].
- **ItemMedia variant:** `default`, `icon`, `image` (default `default`) [S132].

Composition:
```text
ItemGroup
└── Item
    ├── ItemHeader
    ├── ItemMedia
    ├── ItemContent
    │   ├── ItemTitle
    │   └── ItemDescription
    ├── ItemActions
    └── ItemFooter
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-item` (source rule) | `rounded-lg` → `0.625rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-item-size-default` (source rule) | `gap-2.5` → `0.625rem`; `px-3` → `0.75rem`; `py-2.5` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-item-size-sm` (source rule) | `gap-2.5` → `0.625rem`; `px-3` → `0.75rem`; `py-2.5` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-item-size-xs` (source rule) | `gap-2` → `0.5rem`; `px-2.5` → `0.625rem`; `py-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-item-media` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-item-media-variant-image` (source rule) | `size-10` → `2.5rem`; `rounded-sm` → `0.375rem`; `group-data-[size=sm]/item:size-8` → `2rem`; `group-data-[size=xs]/item:size-6` → `1.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-item-content` (source rule) | `gap-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-item-title` (source rule) | `gap-2` → `0.5rem`; `text-sm` → `0.875rem`; `leading-snug` → `1.375`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-item-description` (source rule) | `text-sm` → `0.875rem`; `leading-normal` → `1.5`; `group-data-[size=xs]/item:text-xs` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-item-actions` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-item-header` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-item-footer` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-item-group` (source rule) | `gap-4` → `1rem`; `has-data-[size=sm]:gap-2.5` → `0.625rem`; `has-data-[size=xs]:gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-item-separator` (source rule) | `my-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`item.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S132, S17 |
| Inline TSX classes (`item.tsx`) | `w-full` → `100%`; `duration-100` → `100ms` | Tailwind class / CSS value | S132, S17 |
| Inline TSX classes (`item.tsx`) | `font-normal` → `400` | Tailwind class / CSS value | S132, S17 |

## States
- `.cn-item` — `[a]:hover:bg-muted` [S11]
- `.cn-item-media` — `group-has-data-[slot=item-description]/item:translate-y-0.5`; `group-has-data-[slot=item-description]/item:self-start` [S11]
- Inline TSX state classes — `focus-visible:border-ring`; `focus-visible:ring-[3px]`; `focus-visible:ring-ring/50` [S132]

## Behavior
- Item is a flex row/container; hover styling applies when rendered as a link (`[a]:hover:bg-muted`) [S132, S11].
- `ItemMedia` with `variant="image"` is `size-10` (`2.5rem`) and shrinks to `size-8` / `size-6` for `sm` / `xs` items [S11].
- `ItemTitle` truncates at 1 line and `ItemDescription` at 2 (`line-clamp`); keep essential text within that or override it [S132].

## Platform notes
- Plain React composition using Base UI `useRender` for `render` support; no stateful primitive [S132].

## Sources
- [S64] Item docs — https://ui.shadcn.com/docs/components/base/item (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/item.md`)
- [S132] Item registry source (`apps/v4/registry/bases/base/ui/item.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/item.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
