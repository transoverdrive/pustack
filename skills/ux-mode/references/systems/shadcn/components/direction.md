# Direction

**Read first for usage:** [shadcn docs](../docs/shadcn/direction.mdx), [Base UI direction-provider](../docs/base-ui/direction-provider.mdx). This file adds selection notes, values, and corrections.

A provider component that sets the text direction for your application. [S55]

## Use / avoid
- Use as a provider that sets the text direction for the application (for example Arabic, Hebrew, Persian) [S55].
- Docs shows a language selector toggling direction with translated login UI [S55].
- No explicit avoid rules on the shadcn docs page [S55].

## Variants
- **API re-export:** `DirectionProvider` and `useDirection` from `@base-ui/react/direction-provider` [S123, S55].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Size and layout | No visual styles in registry source (`direction.tsx` only re-exports provider/useDirection) | — | S123 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S123].

## Behavior
- Provider from Base UI sets direction for descendants and exposes `useDirection` [S123, S209].

## Platform notes
- Uses Base UI Direction Provider (`@base-ui/react/direction-provider`); no styles in style-nova.css [S123, S209].

## Sources
- [S55] Direction docs — https://ui.shadcn.com/docs/components/base/direction (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/direction.md`)
- [S123] Direction registry source (`apps/v4/registry/bases/base/ui/direction.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/direction.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S209] Base UI Direction Provider — https://base-ui.com/react/components/direction (checked 2026-12-22; fetched as `https://base-ui.com/react/components/direction.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
