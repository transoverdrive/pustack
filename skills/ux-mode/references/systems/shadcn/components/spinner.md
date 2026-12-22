# Spinner

**Read first for usage:** [shadcn docs](../docs/shadcn/spinner.mdx). This file adds selection notes, values, and corrections.

An indicator that can be used to show a loading state. [S86]

## Use / avoid
- Use as an indicator that shows a loading state [S86].
- Use the `size-*` utility class to change the size of the spinner [S86].
- No explicit avoid rules on the shadcn docs page [S86].

## Variants
- **size:** controlled by `size-*` utility classes (default `size-4`) [S86, S154].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Default size / animation | `size-4` → `1rem`; `animate-spin` → `spin 1s linear infinite` | Tailwind class / CSS value | S154, S17 |
| Inline TSX classes (`spinner.tsx`) | `size-4` → `1rem`; `animate-spin` → `spin 1s linear infinite` | Tailwind class / CSS value | S154, S17 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S154].

## Behavior
- Renders an SVG loader icon with `role="status"`, `aria-label="Loading"`, and `animate-spin` (`spin 1s linear infinite`) [S154, S17].

## Platform notes
- Plain React SVG wrapper (no Base UI primitive); icon is provided through the icon placeholder [S154].

## Sources
- [S86] Spinner docs — https://ui.shadcn.com/docs/components/base/spinner (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/spinner.md`)
- [S154] Spinner registry source (`apps/v4/registry/bases/base/ui/spinner.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/spinner.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
