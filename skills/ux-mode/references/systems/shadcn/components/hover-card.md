# Hover Card

**Read first for usage:** [shadcn docs](../docs/shadcn/hover-card.mdx), [Base UI preview-card](../docs/base-ui/preview-card.mdx). This file adds selection notes, values, and corrections.

For sighted users to preview content available behind a link. [S60]

**Timing defaults (Base UI Preview Card 1.6.0, used via `@base-ui/react` 1.6.0):** `delay` `600` ms before the preview card opens; `closeDelay` `300` ms before closing. Set `delay` / `closeDelay` on the trigger to override [S60, S212].

## Use / avoid
- Use for sighted users to preview content available behind a link [S60].
- Use `delay` and `closeDelay` on the trigger to control when the card opens and closes; use `side` and `align` on `HoverCardContent` for placement [S60].
- Keep the link as the only accessible interface: include all previewed information at its destination. Preview card content is supplementary, not touch, keyboard or screen reader navigable, and acts as a visual progressive enhancement for sighted mouse and keyboard users only [S212].
- Avoid placing unique or essential information in the popup unless it is also available on the linked page [S212].
- No explicit avoid rules on the shadcn docs page [S60]; Base UI Preview Card usage guidelines add the restrictions above [S212].

## Variants
- **placement:** `side` default `bottom`, `align` default `center`, `sideOffset` default `4`, `alignOffset` default `4` [S128].
- **timing:** `delay` default `600` ms, `closeDelay` default `300` ms on the trigger (Base UI 1.6.0 defaults) [S60, S212].

Composition:
```text
HoverCard
├── HoverCardTrigger
└── HoverCardContent
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-hover-card-content` (source rule) | `w-64` → `16rem`; `rounded-lg` → `0.625rem`; `p-2.5` → `0.625rem`; `text-sm` → `0.875rem`; `shadow-md` (Tailwind --shadow-md); `duration-100` → `100ms` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`hover-card.tsx`) | `z-50` → `50` | Tailwind class / CSS value | S128, S17 |

## States
- `.cn-hover-card-content` — `data-open:animate-in`; `data-closed:animate-out`; `data-closed:fade-out-0`; `data-open:fade-in-0`; `data-closed:zoom-out-95`; `data-open:zoom-in-95` [S11]

## Behavior
- Uses Base UI Preview Card (`@base-ui/react/preview-card`); opens on hover/focus of the trigger and renders in a portal positioned with `side`/`align` [S128, S212].

## Platform notes
- Uses Base UI Preview Card even though the shadcn component is named Hover Card [S128, S212].

## Sources
- [S60] Hover Card docs — https://ui.shadcn.com/docs/components/base/hover-card (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/hover-card.md`)
- [S128] Hover Card registry source (`apps/v4/registry/bases/base/ui/hover-card.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/hover-card.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S212] Base UI Preview Card — https://base-ui.com/react/components/preview-card (checked 2026-12-22; fetched as `https://base-ui.com/react/components/preview-card.md`; API reference fetched 2026-12-22)
- Version in use: `@base-ui/react` `1.6.0` in `apps/v4/package.json` at commit `b37b8de86abf8da35698ac8a0249118959330ed6` — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/package.json
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
