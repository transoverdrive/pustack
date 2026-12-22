# Avatar

**Read first for usage:** [shadcn docs](../docs/shadcn/avatar.mdx), [Base UI avatar](../docs/base-ui/avatar.mdx). This file adds selection notes, values, and corrections.

An image element with a fallback for representing the user. [S36]

## Use / avoid
- Use as an image element with a fallback for representing the user [S36].
- Use `AvatarBadge` for a bottom-right status badge, `AvatarGroup` for a group of avatars, and `AvatarGroupCount` for a count [S36].
- Use the `size` prop to change avatar size; an Avatar can also be a Dropdown Menu trigger [S36].
- No explicit avoid rules on the shadcn docs page [S36].

## Variants
- **size:** `default`, `sm`, `lg` (default `default`) [S36].
- **parts:** `Avatar`, `AvatarImage`, `AvatarFallback`, `AvatarBadge`, `AvatarGroup`, `AvatarGroupCount` [S36].

Composition:
```text
Avatar
├── AvatarImage
├── AvatarFallback
└── AvatarBadge
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Avatar sizes — default / sm / lg | `size-8` → `2rem`; `size-6` → `1.5rem`; `size-10` → `2.5rem` | Tailwind class / CSS value | S11, S17 |
| AvatarBadge sizes — sm / default / lg | `size-2` → `0.5rem`; `size-2.5` → `0.625rem`; `size-3` → `0.75rem` | Tailwind class / CSS value | S106, S17 |
| AvatarFallback text | `text-sm` → `0.875rem`; sm avatar `text-xs` → `0.75rem` | Tailwind class / CSS value | S106, S17 |
| `.cn-avatar` (source rule) | `size-8` → `2rem`; `rounded-full` → `calc(infinity * 1px)`; `data-[size=lg]:size-10` → `2.5rem`; `data-[size=sm]:size-6` → `1.5rem`; `after:rounded-full` → `calc(infinity * 1px)` | Tailwind class / CSS value | S11, S17 |
| `.cn-avatar-fallback` (source rule) | `rounded-full` → `calc(infinity * 1px)` | Tailwind class / CSS value | S11, S17 |
| `.cn-avatar-image` (source rule) | `rounded-full` → `calc(infinity * 1px)` | Tailwind class / CSS value | S11, S17 |
| `.cn-avatar-group-count` (source rule) | `size-8` → `2rem`; `rounded-full` → `calc(infinity * 1px)`; `text-sm` → `0.875rem`; `[&>svg]:size-4` → `1rem`; `group-has-data-[size=lg]/avatar-group:size-10` → `2.5rem`; `group-has-data-[size=sm]/avatar-group:size-6` → `1.5rem`; `group-has-data-[size=lg]/avatar-group:[&>svg]:size-5` → `1.25rem`; `group-has-data-[size=sm]/avatar-group:[&>svg]:size-3` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`avatar.tsx`) | `text-sm` → `0.875rem`; `group-data-[size=sm]/avatar:text-xs` → `0.75rem` | Tailwind class / CSS value | S106, S17 |
| Inline TSX classes (`avatar.tsx`) | `rounded-full` → `calc(infinity * 1px)`; `z-10` → `10` | Tailwind class / CSS value | S106, S17 |
| Inline TSX classes (`avatar.tsx`) | `group-data-[size=sm]/avatar:size-2` → `0.5rem`; `group-data-[size=sm]/avatar:[&>svg]:hidden` (icon hidden) | Tailwind class / CSS value | S106, S17 |
| Inline TSX classes (`avatar.tsx`) | `group-data-[size=default]/avatar:size-2.5` → `0.625rem`; `group-data-[size=default]/avatar:[&>svg]:size-2` → `0.5rem` | Tailwind class / CSS value | S106, S17 |
| Inline TSX classes (`avatar.tsx`) | `group-data-[size=lg]/avatar:size-3` → `0.75rem`; `group-data-[size=lg]/avatar:[&>svg]:size-2` → `0.5rem` | Tailwind class / CSS value | S106, S17 |
| Inline TSX classes (`avatar.tsx`) | `-space-x-2` → `-0.5rem` | Tailwind class / CSS value | S106, S17 |

## States
- `.cn-avatar-group-count` — `group-has-data-[size=lg]/avatar-group:size-10`; `group-has-data-[size=sm]/avatar-group:size-6`; `group-has-data-[size=lg]/avatar-group:[&>svg]:size-5`; `group-has-data-[size=sm]/avatar-group:[&>svg]:size-3` [S11]

## Behavior
- Base UI Avatar primitive handles image loading and fallback; the fallback renders when no image is available [S106, S203].
- `AvatarGroup` overlaps avatars with `-space-x-2` and adds a `ring-2 ring-background` separation ring to each avatar [S106].
- `AvatarBadge` is positioned bottom-right and `AvatarGroupCount` shares the avatar size tokens [S11, S106].

## Platform notes
- Uses Base UI Avatar (`@base-ui/react/avatar`) [S106].

## Sources
- [S36] Avatar docs — https://ui.shadcn.com/docs/components/base/avatar (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/avatar.md`)
- [S106] Avatar registry source (`apps/v4/registry/bases/base/ui/avatar.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/avatar.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S203] Base UI Avatar — https://base-ui.com/react/components/avatar (checked 2026-12-22; fetched as `https://base-ui.com/react/components/avatar.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
