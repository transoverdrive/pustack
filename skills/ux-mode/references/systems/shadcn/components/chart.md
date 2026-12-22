# Chart

**Read first for usage:** [shadcn docs](../docs/shadcn/chart.mdx). This file adds selection notes, values, and corrections.

Beautiful charts. Built using Recharts. Copy and paste into your apps. [S45]

## Use / avoid
- Use to build charts with Recharts components plus shadcn `ChartContainer`, `ChartTooltip`, and `ChartLegend` helpers [S45].
- Define labels, icons, and colors in `chartConfig`; reference color tokens as `var(--chart-1)` or `var(--color-KEY)` [S45].
- Docs say to set a `min-h-[VALUE]` on `ChartContainer`; it is required for the chart to be responsive [S45].

## Variants
- **ChartTooltipContent:** `indicator` (`dot` default; also line/dashed shown in docs), `hideLabel`, `hideIndicator`, custom `labelKey` / `nameKey` [S45].
- **ChartLegendContent:** custom `nameKey`; legend indicator sizing via classes [S45].
- **ChartContainer:** `config`, `initialDimension` (source default width `320`, height `200`) [S115].
- **Accessibility:** `accessibilityLayer` prop on Recharts chart adds keyboard access and screen reader support [S45].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| ChartContainer base | `aspect-video` (Tailwind default aspect `16 / 9`); `text-xs` → `0.75rem`; initial dimension `320` × `200` | Tailwind class / source default | S115, S17 |
| Chart tooltip (`.cn-chart-tooltip`) | `rounded-lg` → `0.625rem`; `px-2.5` → `0.625rem`; `py-1.5` → `0.375rem`; `text-xs` → `0.75rem`; `shadow-xl` | Tailwind class / CSS value | S11, S17 |
| Legend / tooltip indicator | Legend swatch `h-2 w-2` → `0.5rem` (`rounded-[2px]` → `2px`); legend icon `[&>svg]:h-3` / `[&>svg]:w-3` → `0.75rem`; tooltip dot indicator `h-2.5 w-2.5` → `0.625rem` | Tailwind class / CSS value | S115, S17 |
| `.cn-chart-tooltip` (source rule) | `gap-1.5` → `0.375rem`; `rounded-lg` → `0.625rem`; `px-2.5` → `0.625rem`; `py-1.5` → `0.375rem`; `text-xs` → `0.75rem`; `shadow-xl` (Tailwind --shadow-xl) | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`chart.tsx`) | `text-xs` → `0.75rem` | Tailwind class / CSS value | S115, S17 |
| Inline TSX classes (`chart.tsx`) | `font-medium` → `500` | Tailwind class / CSS value | S115, S17 |
| Inline TSX classes (`chart.tsx`) | `min-w-32` → `8rem` | Tailwind class / CSS value | S115, S17 |
| Inline TSX classes (`chart.tsx`) | `gap-1.5` → `0.375rem` | Tailwind class / CSS value | S115, S17 |
| Inline TSX classes (`chart.tsx`) | `w-full` → `100%`; `gap-2` → `0.5rem`; `[&>svg]:h-2.5` → `0.625rem`; `[&>svg]:w-2.5` → `0.625rem` | Tailwind class / CSS value | S115, S17 |
| Inline TSX classes (`chart.tsx`) | `rounded-[2px]` → `2px` | Tailwind class / CSS value | S115, S17 |
| Inline TSX classes (`chart.tsx`) | `h-2.5` → `0.625rem`; `w-2.5` → `0.625rem` | Tailwind class / CSS value | S115, S17 |
| Inline TSX classes (`chart.tsx`) | `w-1` → `0.25rem` | Tailwind class / CSS value | S115, S17 |
| Inline TSX classes (`chart.tsx`) | `my-0.5` → `0.125rem` | Tailwind class / CSS value | S115, S17 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S115].

## Behavior
- Built on Recharts v3 (docs note the upgrade); `ChartContainer` renders a responsive Recharts container and injects CSS variables for light/dark theme colors from `config` [S45, S115].
- Tooltip/legend content are optional helper components; charts are composed from Recharts primitives [S45].

## Platform notes
- Depends on `recharts` (docs install); charts are client components (`"use client"`) [S45, S115].

## Sources
- [S45] Chart docs — https://ui.shadcn.com/docs/components/base/chart (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/chart.md`)
- [S115] Chart registry source (`apps/v4/registry/bases/base/ui/chart.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/chart.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
