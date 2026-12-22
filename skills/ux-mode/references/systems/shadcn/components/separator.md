# Separator

**Read first for usage:** [shadcn docs](../docs/shadcn/separator.mdx), [Base UI separator](../docs/base-ui/separator.mdx). This file adds selection notes, values, and corrections.

Visually or semantically separates content. [S81]

## Use / avoid
- Use to visually or semantically separate content [S81].
- Use `orientation="vertical"` for a vertical separator [S81].
- No explicit avoid rules on the shadcn docs page [S81].

## Variants
- **orientation:** `horizontal` (default), `vertical` [S81, S149].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Horizontal separator (inline TSX) | `h-px` → `1px`; `w-full` → `100%` | Tailwind class / CSS value | S149, S17 |
| Vertical separator (inline TSX) | `w-px` → `1px`; `self-stretch` | Tailwind class / CSS value | S149, S17 |
| Inline TSX classes (`separator.tsx`) | `data-horizontal:h-px` → `1px`; `data-horizontal:w-full` → `100%`; `data-vertical:w-px` → `1px` | Tailwind class / CSS value | S149, S17 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S149].

## Behavior
- Thin divider line: horizontal uses `data-horizontal:h-px data-horizontal:w-full`, vertical uses `data-vertical:w-px data-vertical:self-stretch` (1px lines) with `bg-border` [S149].

## Platform notes
- Uses Base UI Separator (`@base-ui/react/separator`) [S149].

## Sources
- [S81] Separator docs — https://ui.shadcn.com/docs/components/base/separator (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/separator.md`)
- [S149] Separator registry source (`apps/v4/registry/bases/base/ui/separator.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/separator.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S220] Base UI Separator — https://base-ui.com/react/components/separator (checked 2026-12-22; fetched as `https://base-ui.com/react/components/separator.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
