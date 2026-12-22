# Card

**Read first for usage:** [shadcn docs](../docs/shadcn/card.mdx). This file adds selection notes, values, and corrections.

Displays a card with header, content, and footer. [S43]

## Use / avoid
- Use to group related content in a card with header, content, and footer slots [S43].
- Use `size="sm"` for smaller spacing; in addition to the size prop, you can use the `--card-spacing` CSS variable to control the spacing between sections and the inset of card parts [S43].
- No explicit avoid rules on the shadcn docs page [S43].

## Variants
- **size:** `default`, `sm` (default `default`) [S43].
- **parts:** `Card`, `CardHeader`, `CardTitle`, `CardDescription`, `CardAction`, `CardContent`, `CardFooter` [S43].
- **spacing token:** `--card-spacing` defaults to `1rem` (`calc(var(--spacing) * 4)`) and `0.75rem` (`calc(var(--spacing) * 3)`) for `size="sm"` [S11, S17].

Composition:
```text
Card
├── CardHeader
│   ├── CardTitle
│   ├── CardDescription
│   └── CardAction
├── CardContent
└── CardFooter
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-card` (source rule) | `gap-(--card-spacing)` → `var(--card-spacing)`; `rounded-xl` → `0.875rem`; `py-(--card-spacing)` → `var(--card-spacing)`; `text-sm` → `0.875rem`; `--card-spacing` = `1rem` (`0.75rem` at `size="sm"`); `*:[img:first-child]:rounded-t-xl` → `0.875rem`; `*:[img:last-child]:rounded-b-xl` → `0.875rem`; `has-data-[slot=card-footer]:pb-0` → `0` when `CardFooter` is present; `has-[>img:first-child]:pt-0` → `0` when an `img` is the first child | Tailwind class / CSS value | S11, S17 |
| `.cn-card-header` (source rule) | `gap-1` → `0.25rem`; `rounded-t-xl` → `0.875rem`; `px-(--card-spacing)` → `var(--card-spacing)`; `[.border-b]:pb-(--card-spacing)` → `var(--card-spacing)` | Tailwind class / CSS value | S11, S17 |
| `.cn-card-title` (source rule) | `text-base` → `1rem`; `leading-snug` → `1.375`; `font-medium` → `500`; `group-data-[size=sm]/card:text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-card-description` (source rule) | `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-card-content` (source rule) | `px-(--card-spacing)` → `var(--card-spacing)` | Tailwind class / CSS value | S11, S17 |
| `.cn-card-footer` (source rule) | `rounded-b-xl` → `0.875rem`; `p-(--card-spacing)` → `var(--card-spacing)` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`card.tsx`) | `has-data-[slot=card-action]:grid-cols-[1fr_auto]` → `1fr auto` | Tailwind class / CSS value | S113, S17 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S113].

## Behavior
- Card is a `div` with `data-size`; `CardHeader` switches to a two-column grid when `CardAction` is present [S113].
- Card uses a `ring-1 ring-foreground/10` border instead of a drop shadow in Nova; footer uses `bg-muted/50` with a top border [S11].

## Platform notes
- Plain React composition; no Base UI primitive [S113].

## Sources
- [S43] Card docs — https://ui.shadcn.com/docs/components/base/card (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/card.md`)
- [S113] Card registry source (`apps/v4/registry/bases/base/ui/card.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/card.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
