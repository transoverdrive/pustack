# Progress

**Read first for usage:** [shadcn docs](../docs/shadcn/progress.mdx), [Base UI progress](../docs/base-ui/progress.mdx). This file adds selection notes, values, and corrections.

Displays an indicator showing the completion progress of a task, typically displayed as a progress bar. [S75]

## Use / avoid
- Use to show completion progress of a task, typically as a progress bar [S75].
- Use `ProgressLabel` and `ProgressValue` to add a label and value display. Name every bar with `ProgressLabel` or `aria-label` on `Progress`; the docs snippet `<Progress value={33} />` has neither [S75].
- No explicit avoid rules on the shadcn docs page [S75].

## Variants
- **parts:** `Progress`, `ProgressTrack`, `ProgressIndicator`, `ProgressLabel`, `ProgressValue` [S75].
- **value:** controlled numeric `value`; Base UI `max` default `100` [S143, S216].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-progress-track` (source rule, used by active Base UI `ProgressTrack`) | `h-1` → `0.25rem`; `rounded-full` → `calc(infinity * 1px)` | Tailwind class / CSS value | S11, S143, S17 |
| `.cn-progress-label` (source rule) | `text-sm` → `0.875rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-progress-value` (source rule) | `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`progress.tsx`, active `Progress` root) | `gap-3` → `0.75rem` | Tailwind class / CSS value | S143, S17 |
| Inline TSX classes (`progress.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S143, S17 |
| Inline TSX classes (`progress.tsx`) | `h-full` → `100%` | Tailwind class / CSS value | S143, S17 |

### Legacy / unapplied stylesheet rules

- `.cn-progress` (style-nova rule; **legacy/unapplied** — active Base UI `progress.tsx` `Progress` root uses `.cn-progress-root` with inline `flex flex-wrap gap-3` and does not reference `.cn-progress`): `h-1` → `0.25rem`; `rounded-full` → `calc(infinity * 1px)`. [S11, S143, S17]

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S143].

## Behavior
- Wraps Base UI Progress; root is `flex flex-wrap gap-3` (`0.75rem`), track is `h-1` (`0.25rem`) and `rounded-full`, indicator is `bg-primary` with `transition-all` [S143, S11].
- `Progress` renders children before the track, so label and value sit above the bar in docs usage [S143, S75].

## Platform notes
- Uses Base UI Progress (`@base-ui/react/progress`) [S143].

## Sources
- [S75] Progress docs — https://ui.shadcn.com/docs/components/base/progress (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/progress.md`)
- [S143] Progress registry source (`apps/v4/registry/bases/base/ui/progress.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/progress.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S216] Base UI Progress — https://base-ui.com/react/components/progress (checked 2026-12-22; fetched as `https://base-ui.com/react/components/progress.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
