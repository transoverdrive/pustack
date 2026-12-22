# Alert

**Read first for usage:** [shadcn docs](../docs/shadcn/alert.mdx). This file adds selection notes, values, and corrections.

Displays a callout for user attention. [S32]

## Use / avoid
- Use as a callout to draw attention to a message [S32].
- Use `variant="destructive"` for an error callout; use `AlertAction` to add a button or action in the top-right corner [S32].
- No explicit avoid rules on the shadcn docs page [S32].

## Variants
- **variant:** `default`, `destructive` (default `default`) [S32].
- **parts:** `Alert`, `AlertTitle`, `AlertDescription`, `AlertAction` [S32].

Composition:
```text
Alert
├── Icon
├── AlertTitle
├── AlertDescription
└── AlertAction
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-alert` (source rule) | `gap-0.5` → `0.125rem`; `rounded-lg` → `0.625rem`; `px-2.5` → `0.625rem`; `py-2` → `0.5rem`; `text-sm` → `0.875rem`; `*:[svg:not([class*='size-'])]:size-4` → `1rem`; `*:[svg]:translate-y-0.5` → `0.125rem`; with icon: `has-[>svg]:grid-cols-[auto_1fr]` → `auto 1fr`; `has-[>svg]:gap-x-2` → `0.5rem` icon-text gap | Tailwind class / CSS value | S11, S17 |
| `.cn-alert-title` (source rule) | `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-alert-description` (source rule) | `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-alert-action` (source rule) | `top-2` → `0.5rem`; `right-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`alert.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S102, S17 |

## States
- `.cn-alert-title` — `group-has-[>svg]/alert:col-start-2` [S11]
- Inline TSX state classes — `[&_a]:hover:text-foreground` [S102]

## Behavior
- Renders with `role="alert"`; it is a non-interactive callout and the action is a separate `AlertAction` slot [S102].
- `AlertAction` is positioned absolutely at the top-right (`top-2 right-2`) and reserves trailing padding on the alert (`pr-18`) [S11].

## Platform notes
- Plain React `div` composition (no Base UI primitive); supports custom colors via utility classes as shown in docs [S32, S102].

## Sources
- [S32] Alert docs — https://ui.shadcn.com/docs/components/base/alert (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/alert.md`)
- [S102] Alert registry source (`apps/v4/registry/bases/base/ui/alert.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/alert.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
