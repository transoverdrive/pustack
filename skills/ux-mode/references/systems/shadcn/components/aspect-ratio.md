# Aspect Ratio

**Read first for usage:** [shadcn docs](../docs/shadcn/aspect-ratio.mdx). This file adds selection notes, values, and corrections.

Displays content within a desired ratio. [S34]

## Use / avoid
- Use to display content within a desired ratio, such as images or media frames [S34].
- Docs examples use `ratio={16 / 9}`, `ratio={1 / 1}`, and `ratio={9 / 16}` [S34].
- No explicit avoid rules on the shadcn docs page [S34].

## Variants
- **ratio:** required number; controls the CSS `--ratio` custom property [S34, S104].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Base class | `relative` `aspect-(--ratio)` → `aspect-ratio: var(--ratio)` | Tailwind class / CSS value | S104, S17 |
| Inline TSX classes (`aspect-ratio.tsx`) | `aspect-(--ratio)` → `var(--ratio)` | Tailwind class / CSS value | S104, S17 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S104].

## Behavior
- Sets `--ratio` inline and applies `aspect-(--ratio)` on a `relative` container; sizing is otherwise consumer-controlled [S104].

## Platform notes
- Plain React `div` wrapper; no Base UI runtime import [S104].

## Sources
- [S34] Aspect Ratio docs — https://ui.shadcn.com/docs/components/base/aspect-ratio (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/aspect-ratio.md`)
- [S104] Aspect Ratio registry source (`apps/v4/registry/bases/base/ui/aspect-ratio.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/aspect-ratio.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
