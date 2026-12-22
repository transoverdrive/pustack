# Input Group

**Read first for usage:** [shadcn docs](../docs/shadcn/input-group.mdx). This file adds selection notes, values, and corrections.

Add addons, buttons, and helper content to inputs. [S62]

## Use / avoid
- Use to add addons, buttons, and helper content to inputs [S62].
- Use `InputGroupAddon` with `align` `inline-start` (default), `inline-end`, `block-start`, or `block-end` to position addons; use `InputGroupButton` for buttons [S62].
- For proper focus management, place `InputGroupAddon` after `InputGroupInput` or `InputGroupTextarea` in the DOM; for custom inputs add `data-slot="input-group-control"` for automatic focus styling [S62].

## Variants
- **align:** `inline-start`, `inline-end`, `block-start`, `block-end` (default `inline-start`) [S62].
- **InputGroupButton size:** `xs`, `icon-xs`, `sm`, `icon-sm` (default `xs`) [S62].
- **InputGroupButton variant:** `default`, `destructive`, `outline`, `secondary`, `ghost` (default `ghost`), `link` [S62].

Composition:
```text
InputGroup
├── InputGroupInput or InputGroupTextarea
├── InputGroupAddon
├── InputGroupButton
└── InputGroupText
```

## Size and layout

**Quick summary (effective defaults; raw rules below).**

| Item | Effective default | Variants | States | Behavior | Source IDs |
|---|---|---|---|---|---|
| Input Group | container `h-8` (`2rem`), `rounded-lg` (`0.625rem`); addon `align="inline-start"`; button `variant="ghost"`, `size="xs"` | addon align `inline-start`/`inline-end`/`block-start`/`block-end`; button variant `default`/`destructive`/`outline`/`secondary`/`ghost`/`link`; button size `xs`/`sm`/`icon-xs`/`icon-sm` | group focus ring via `:focus-visible` on `[data-slot=input-group-control]`; disabled opacity/bg; invalid ring; combobox-content focus overrides | place addon after input/textarea in DOM; custom input needs `data-slot="input-group-control"`; textarea groups become `h-auto`; block addons stack via `flex-col` | S62, S130, S11, S17 |

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-input-group` (source rule) | `h-8` → `2rem`; `rounded-lg` → `0.625rem`; input padding beside an inline addon: `has-[>[data-align=inline-end]]:[&>input]:pr-1.5` → `0.375rem`; `has-[>[data-align=inline-start]]:[&>input]:pl-1.5` → `0.375rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-input-group-addon` (source rule) | `h-auto` → `auto`; `gap-2` → `0.5rem`; `py-1.5` → `0.375rem`; `text-sm` → `0.875rem`; `font-medium` → `500`; `[&>svg:not([class*='size-'])]:size-4` → `1rem`; `[&>kbd]:rounded-[calc(var(--radius)-5px)]` → `calc(var(--radius)-5px)` | Tailwind class / CSS value | S11, S17 |
| `.cn-input-group-addon-align-inline-start` (source rule) | `pl-2` → `0.5rem`; `has-[>button]:ml-[-0.3rem]` → `-0.3rem`; `has-[>kbd]:ml-[-0.15rem]` → `-0.15rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-input-group-addon-align-inline-end` (source rule) | `pr-2` → `0.5rem`; `has-[>button]:mr-[-0.3rem]` → `-0.3rem`; `has-[>kbd]:mr-[-0.15rem]` → `-0.15rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-input-group-addon-align-block-start` (source rule) | `px-2.5` → `0.625rem`; `pt-2` → `0.5rem`; `[.border-b]:pb-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-input-group-addon-align-block-end` (source rule) | `px-2.5` → `0.625rem`; `pb-2` → `0.5rem`; `[.border-t]:pt-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-input-group-button` (source rule) | `gap-2` → `0.5rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-input-group-button-size-xs` (source rule) | `h-6` → `1.5rem`; `gap-1` → `0.25rem`; `rounded-[calc(var(--radius)-3px)]` → `calc(var(--radius)-3px)`; `px-1.5` → `0.375rem`; `[&>svg:not([class*='size-'])]:size-3.5` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-input-group-button-size-icon-xs` (source rule) | `size-6` → `1.5rem`; `rounded-[calc(var(--radius)-3px)]` → `calc(var(--radius)-3px)` | Tailwind class / CSS value | S11, S17 |
| `.cn-input-group-button-size-icon-sm` (source rule) | `size-8` → `2rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-input-group-text` (source rule) | `gap-2` → `0.5rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-input-group-textarea` (source rule) | `py-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`input-group.tsx`) | `w-full` → `100%`; `has-[>textarea]:h-auto` → `auto` | Tailwind class / CSS value | S130, S17 |
| Inline TSX classes (`input-group.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S130, S17 |

## States
- `.cn-input-group` — `in-data-[slot=combobox-content]:focus-within:border-inherit`; `in-data-[slot=combobox-content]:focus-within:ring-0` [S11]
- `.cn-input-group-addon-align-block-start` — `group-has-[>input]/input-group:pt-2` [S11]
- `.cn-input-group-addon-align-block-end` — `group-has-[>input]/input-group:pb-2` [S11]
- `.cn-input-group-input` — `focus-visible:ring-0`; `disabled:bg-transparent`; `aria-invalid:ring-0`; `dark:disabled:bg-transparent` [S11]
- `.cn-input-group-textarea` — `focus-visible:ring-0`; `disabled:bg-transparent`; `aria-invalid:ring-0`; `dark:disabled:bg-transparent` [S11]

## Behavior
- Container uses `has-[[data-slot=input-group-control]:focus-visible]` to show the focus ring around the whole group; textarea groups become `h-auto` [S11, S130].

## Platform notes
- Plain React composition around `Input` / `Textarea` / `Button`; no Base UI primitive [S130].

## Sources
- [S62] Input Group docs — https://ui.shadcn.com/docs/components/base/input-group (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/input-group.md`)
- [S130] Input Group registry source (`apps/v4/registry/bases/base/ui/input-group.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/input-group.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
