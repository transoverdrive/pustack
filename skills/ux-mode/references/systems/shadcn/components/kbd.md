# Kbd

**Read first for usage:** [shadcn docs](../docs/shadcn/kbd.mdx). This file adds selection notes, values, and corrections.

Used to display textual user input from keyboard. [S65]

## Use / avoid
- Use to display textual user input from a keyboard shortcut [S65].
- Use `KbdGroup` to group keys; `Kbd` can be placed inside `Button`, `Tooltip`, or `InputGroupAddon` [S65].
- No explicit avoid rules on the shadcn docs page [S65].

## Variants
- **parts:** `Kbd`, `KbdGroup` [S65].

Composition:
```text
Kbd
KbdGroup
├── Kbd
└── Kbd
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-kbd` (source rule) | `h-5` → `1.25rem`; `min-w-5` → `1.25rem`; `gap-1` → `0.25rem`; `rounded-sm` → `0.375rem`; `px-1` → `0.25rem`; `text-xs` → `0.75rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-kbd-group` (source rule) | `gap-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S133].

## Behavior
- Renders semantic `<kbd>` elements (and `KbdGroup` also renders `<kbd>`); non-interactive (`pointer-events-none`, `select-none`) [S133].

## Platform notes
- Plain React markup; no Base UI primitive [S133].

## Sources
- [S65] Kbd docs — https://ui.shadcn.com/docs/components/base/kbd (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/kbd.md`)
- [S133] Kbd registry source (`apps/v4/registry/bases/base/ui/kbd.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/kbd.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
