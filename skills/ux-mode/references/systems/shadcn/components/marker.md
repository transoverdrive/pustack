# Marker

**Read first for usage:** [shadcn docs](../docs/shadcn/marker.mdx). This file adds selection notes, values, and corrections.

Displays an inline status, system note, bordered row, or labeled separator in a conversation. [S67]

## Use / avoid
- Use for an inline status, system note, bordered row, or labeled separator in a conversation [S67].
- Use `variant="separator"` for labeled dividers such as dates or section breaks; use `variant="border"` for status rows that separate the next row [S67].
- Use `MarkerIcon` to render an icon alongside content; use `flex-col` to stack the icon above content [S67].
- Marker is presentational by default; choose semantics based on intent rather than relying on a single default. `MarkerIcon` is decorative (`aria-hidden`); provide an `aria-label` or visible text for icon-only markers. Set `role="status"` on streaming/progress markers; never add `role="separator"` to a labeled divider (its text would not be announced) [S67, S135].
- When a marker links or triggers an action, render it as a real `<button>` or `<a>` with `render` [S67].

## Variants
- **variant:** `default`, `border`, `separator` (default `default`) [S67].
- **parts:** `Marker`, `MarkerIcon`, `MarkerContent` [S67].

Composition:
```text
Marker
├── MarkerIcon
└── MarkerContent
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-marker` (source rule) | `min-h-4` → `1rem`; `gap-2` → `0.5rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-marker-variant-separator` (source rule) | `before:h-px` → `1px`; `after:h-px` → `1px`; `before:mr-1` → `0.25rem`; `after:ml-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-marker-variant-border` (source rule) | `pb-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-marker-icon` (source rule) | `size-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`marker.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S135, S17 |

## States
- `.cn-marker` — `[a]:hover:text-foreground` [S11]
- `.cn-marker-content` — `*:[a]:hover:text-foreground` [S11]

## Behavior
- `Marker` supports `render` for links/buttons via Base UI `useRender`; `MarkerIcon` is `aria-hidden="true"` and fixed at `size-4` (`1rem`) [S135, S11].
- Separator variant draws `h-px` lines before and after the content with flex growth; border variant adds `border-b` and `pb-2` (`0.5rem`) [S11].

## Platform notes
- Plain React component built with Base UI `useRender`; no stateful primitive [S135].

## Sources
- [S67] Marker docs — https://ui.shadcn.com/docs/components/base/marker (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/marker.md`)
- [S135] Marker registry source (`apps/v4/registry/bases/base/ui/marker.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/marker.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
