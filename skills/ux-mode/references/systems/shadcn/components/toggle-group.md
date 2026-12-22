# Toggle Group

**Read first for usage:** [shadcn docs](../docs/shadcn/toggle-group.mdx), [Base UI toggle](../docs/base-ui/toggle.mdx), [Base UI toggle-group](../docs/base-ui/toggle-group.mdx). This file adds selection notes, values, and corrections.

A set of two-state buttons that can be toggled on or off. [S93]

## Use / avoid
- Use as a group of two-state buttons that can be toggled on or off [S93].
- Use `variant="outline"`, `size` prop, `spacing` for gaps between items, and `orientation="vertical"` for vertical groups [S93].
- The installed `ToggleGroup` uses `orientation` only for styling and does not pass it to Base UI, so vertical groups keep horizontal arrow keys. Pass `orientation={orientation}` to `ToggleGroupPrimitive` in `toggle-group.tsx` [S161].
- No explicit avoid rules on the shadcn docs page [S93].

## Variants
- **variant / size:** inherited from `Toggle` (`default`, `outline`; `default`, `sm`, `lg`) [S93, S161].
- **orientation:** `horizontal` (default), `vertical` [S93, S161].
- **spacing:** number, default `2` (sets `--gap` and gap spacing); `data-[spacing=0]` joins items into a segmented bar [S93, S161, S11].
- **selection:** Base UI ToggleGroup is single by default and `multiple` for multi-select; it has no `type` prop, so drop `type="single"` from the docs usage snippet; docs examples use `multiple` (default and vertical demos) and `defaultValue={["all"]}` (outline demo) [S93, S161].

Composition:
```text
ToggleGroup
├── ToggleGroupItem
└── ToggleGroupItem
```

## Default appearance and interaction

- **Default appearance:** `ToggleGroup` defaults to `orientation="horizontal"` with `spacing=2` (sets `--gap: 2` → gap `calc(var(--spacing) * 2)` = `0.5rem`), `variant="default"` and `size="default"` inherited from `Toggle`; at `spacing=0`, items join with outer rounding and collapsed outline borders. [S93, S161, S11]
- **Item dimensions (inherited from Toggle):** `ToggleGroupItem` uses `toggleVariants` with context `variant` / `size`. `Toggle` default `size="default"` = `h-8` (`2rem`) / `min-w-8` (`2rem`) / `px-2.5` (`0.625rem`); `sm` = `h-7` (`1.75rem`) / `min-w-7` (`1.75rem`) (sm overrides: text `0.8rem`, radius `min(var(--radius-md),12px)`, icon `0.875rem`); `lg` = `h-9` (`2.25rem`) / `min-w-9` (`2.25rem`); shared `.cn-toggle` = `gap-1` (`0.25rem`), `rounded-lg` (`0.625rem`), `text-sm` (`0.875rem`), `font-medium` (`500`). See [Toggle — Size and layout](toggle.md#size-and-layout) for the inherited dimension rows. [S11, S160, S161, S17]
- **Keyboard / activation defaults (Base UI Toggle Group):** `loopFocus` defaults to `true` (arrow-key focus loops back to the first item at the end of the list); `orientation` defaults to `'horizontal'`; `multiple` defaults to `false` (pressing one item unpresses the others). Each `ToggleGroupItem` uses Base UI `Toggle` (renders a `<button>` element; pressed state exposed via `data-pressed`); the fetched Base UI Toggle Group page has no separate Space/Enter activation table — individual key activation details are `[unverified]`. [S226, S225, S161]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-toggle-group` (source rule) | `rounded-lg` → `0.625rem`; `data-[size=sm]:rounded-[min(var(--radius-md),10px)]` → `min(var(--radius-md),10px)` | Tailwind class / CSS value | S11, S17 |
| `.cn-toggle-group-item` (source rule) | `group-data-[spacing=0]/toggle-group:px-2` → `0.5rem`; `group-data-horizontal/toggle-group:data-[spacing=0]:first:rounded-l-lg` → `0.625rem`; `group-data-vertical/toggle-group:data-[spacing=0]:first:rounded-t-lg` → `0.625rem`; `group-data-horizontal/toggle-group:data-[spacing=0]:last:rounded-r-lg` → `0.625rem`; `group-data-vertical/toggle-group:data-[spacing=0]:last:rounded-b-lg` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`toggle-group.tsx`) | `gap-[--spacing(var(--gap))]` → `calc(var(--spacing) * var(--gap))` (default `--gap: 2` → `0.5rem`) | Tailwind class / CSS value | S161, S17 |
| Inline TSX classes (`toggle-group.tsx`) | `focus:z-10` → `10`; `focus-visible:z-10` → `10` | Tailwind class / CSS value | S161, S17 |

## States
- Inline TSX state classes — `focus:z-10`; `focus-visible:z-10`; `group-data-horizontal/toggle-group:data-[spacing=0]:data-[variant=outline]:border-l-0`; `group-data-vertical/toggle-group:data-[spacing=0]:data-[variant=outline]:border-t-0`; `group-data-horizontal/toggle-group:data-[spacing=0]:data-[variant=outline]:first:border-l`; `group-data-vertical/toggle-group:data-[spacing=0]:data-[variant=outline]:first:border-t` [S161]

## Behavior
- Base UI ToggleGroup + Toggle primitives manage selection; at `spacing=0`, first/last items get outer rounding and adjacent borders collapse for outline variant [S161, S11].

## Platform notes
- Uses Base UI ToggleGroup and Toggle (`@base-ui/react/toggle-group`, `@base-ui/react/toggle`) [S161].

## Sources
- [S93] Toggle Group docs — https://ui.shadcn.com/docs/components/base/toggle-group (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/toggle-group.md`)
- [S161] Toggle Group registry source (`apps/v4/registry/bases/base/ui/toggle-group.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/toggle-group.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S226] Base UI Toggle Group — https://base-ui.com/react/components/toggle-group (checked 2026-12-22; fetched as `https://base-ui.com/react/components/toggle-group.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
