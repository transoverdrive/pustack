# Combobox

**Read first for usage:** [shadcn docs](../docs/shadcn/combobox.mdx), [Base UI combobox](../docs/base-ui/combobox.mdx). This file adds selection notes, values, and corrections.

Autocomplete input with a list of suggestions. [S49]

## Use / avoid
- Use as an autocomplete input with a list of suggestions [S49].
- Use `showClear` for a clear button and `autoHighlight` to highlight the first item on filter [S49].
- Multi-select: set `multiple`; put a `ComboboxValue` with one `ComboboxChip` per selected value and a `ComboboxChipsInput` (instead of `ComboboxInput`) inside `ComboboxChips`. Pass the ref from `useComboboxAnchor()` to `ComboboxChips` and as `anchor` to `ComboboxContent` so the popup aligns to the chips box [S49, S119].
- Grouped data: pass groups that each hold an `items` array, and per group render `<ComboboxGroup items={group.items}>` with a `ComboboxLabel` and a `ComboboxCollection`; without `items` on the group, the collection does not get that group's items. Put `ComboboxSeparator` between groups [S49, S206].
- Object items shaped `{ value, label }` need no converter. For other shapes, set `itemToStringLabel` for the text shown in the input and `itemToStringValue` for the submitted form value [S206].
- Use `aria-invalid` for errors and `disabled` to disable [S49].
- Base UI: Combobox does not allow free-form text input; for simple search widgets consider Autocomplete [S206].
- Pass the options with the `items` prop on `Combobox` and render each one with a function child of `ComboboxList` (of `ComboboxCollection` when grouped) [S49].
- For a button-triggered popup with an input inside, render a `Button` through the `render` prop of `ComboboxTrigger`, show the choice with `ComboboxValue`, and move `ComboboxInput` (with `showTrigger={false}`) inside `ComboboxContent` [S49].
- Name the visible control: match `FieldLabel htmlFor` to its `id`, or use `aria-label` when there is no visible label. The control is `ComboboxInput` (`ComboboxChipsInput` for chips); in the button-triggered pattern it is `ComboboxTrigger`, and the input inside the popup needs its own `aria-label` [S206].
- The chevron button that `ComboboxInput` shows by default, the clear button, and the chip-remove buttons are icon-only with no accessible name in the source; add an `aria-label` to each in the installed component (for example `Show options`, `Clear selection`, `Remove {item}`) [S119, S206].

## Variants
- **selection:** single or `multiple` with chips (`ComboboxChips`, `ComboboxChip`) [S49].
- **affordances:** `showTrigger` (default `true`) and `showClear` (default `false`) on `ComboboxInput` [S119].
- **states:** invalid (`aria-invalid`), disabled, empty, grouped items [S49].

Composition:
```text
Combobox
├── ComboboxInput
└── ComboboxContent
    ├── ComboboxEmpty
    └── ComboboxList
        ├── ComboboxItem
        └── ComboboxItem
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-combobox-content` (source rule) | `max-h-72` → `18rem`; `min-w-36` → `9rem`; `rounded-lg` → `0.625rem`; `shadow-md` (Tailwind --shadow-md); `duration-100` → `100ms` | Tailwind class / CSS value | S11, S17 |
| `.cn-combobox-label` (source rule) | `px-2` → `0.5rem`; `py-1.5` → `0.375rem`; `text-xs` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-combobox-item` (source rule) | `gap-2` → `0.5rem`; `rounded-md` → `0.5rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `pr-8` → `2rem`; `pl-1.5` → `0.375rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-combobox-item-indicator` (source rule) | `size-4` → `1rem`; `right-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-combobox-empty` (source rule) | `w-full` → `100%`; `py-2` → `0.5rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-combobox-list` (source rule) | `max-h-[min(calc(--spacing(72)---spacing(9)),calc(var(--available-height)---spacing(9)))]` → `min(15.75rem, calc(var(--available-height) - 2.25rem))`; `p-1` → `0.25rem`; `scroll-py-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-combobox-separator` (source rule) | `h-px` → `1px`; `-mx-1` → `-0.25rem`; `my-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-combobox-trigger-icon` (source rule) | `size-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-combobox-chips` (source rule) | `min-h-8` → `2rem`; `gap-1` → `0.25rem`; `rounded-lg` → `0.625rem`; `px-2.5` → `0.625rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-combobox-chip` (source rule) | `h-[calc(--spacing(5.25))]` → `1.3125rem` (`calc(var(--spacing) * 5.25)`); `gap-1` → `0.25rem`; `rounded-sm` → `0.375rem`; `px-1.5` → `0.375rem`; `text-xs` → `0.75rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-combobox-chip-remove` (source rule) | `-ml-1` → `-0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-menu-translucent` (source rule; only with a translucent `menuColor`) | `before:rounded-[inherit]` → `inherit`; `before:-z-1` → `-1` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`combobox.tsx`) | `w-auto` → `auto` | Tailwind class / CSS value | S119, S17 |
| Inline TSX classes (`combobox.tsx`) | `z-50` → `50` | Tailwind class / CSS value | S119, S17 |
| Inline TSX classes (`combobox.tsx`) | `min-w-[calc(var(--anchor-width)+--spacing(7))]` → `calc(var(--anchor-width) + 1.75rem)`; `max-h-(--available-height)` → `var(--available-height)`; `w-(--anchor-width)` → `var(--anchor-width)`; `max-w-(--available-width)` → `var(--available-width)`; `data-[chips=true]:min-w-(--anchor-width)` → `var(--anchor-width)` | Tailwind class / CSS value | S119, S17 |
| Inline TSX classes (`combobox.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S119, S17 |
| Inline TSX classes (`combobox.tsx`) | `min-w-16` → `4rem` | Tailwind class / CSS value | S119, S17 |

### Legacy / unapplied stylesheet rules

- `.cn-combobox-item-text` (style-nova rule): `gap-2` → `0.5rem`; **legacy/unapplied** — not referenced by the active Base UI `combobox.tsx` (`ComboboxItem` renders children directly; no item-text class). [S11, S119, S17]

## States
- `.cn-combobox-content` — `data-open:animate-in`; `data-closed:animate-out`; `data-closed:fade-out-0`; `data-open:fade-in-0`; `data-closed:zoom-out-95`; `data-open:zoom-in-95` [S11]
- `.cn-combobox-item` — `data-highlighted:bg-accent`; `data-highlighted:text-accent-foreground`; `not-data-[variant=destructive]:data-highlighted:**:text-accent-foreground` [S11]
- `.cn-combobox-chips` — `focus-within:border-ring`; `focus-within:ring-ring/50`; `focus-within:ring-3` [S11]
- `.cn-combobox-chip-remove` — `hover:opacity-100` [S11]
- `.cn-menu-translucent` (only with a translucent `menuColor`) — `animate-none!` turns off the enter/exit animation; `**:data-[slot$=-item]:focus:bg-foreground/10`; `**:data-[slot$=-item]:data-highlighted:bg-foreground/10`; `**:data-[slot$=-trigger]:focus:bg-foreground/10`; `**:data-[slot$=-trigger]:aria-expanded:bg-foreground/10!`; `**:data-[variant=destructive]:focus:bg-foreground/10!`; `**:data-[variant=destructive]:text-accent-foreground!`; `**:data-[variant=destructive]:**:text-accent-foreground!`; the default preset does not use it. [S11]
- Inline TSX state classes — `group-has-data-[slot=combobox-clear]/input-group:hidden`; `data-disabled:pointer-events-none`; `data-disabled:opacity-50` [S119]

## Behavior
- Base UI Combobox manages filtering, highlighting, and popup dismissal; the input is wrapped in `InputGroup` with trigger/clear addons [S119, S206].
- `ComboboxContent` defaults: `side="bottom"`, `sideOffset={6}`, `align="start"`, `alignOffset={0}`; popup animates with `data-open` / `data-closed` states [S119, S11].
- Popup height is capped at `max-h-72` (`18rem`) and its minimum width is `min-w-36` (`9rem`) in Nova [S11].

## Platform notes
- Uses Base UI Combobox from `@base-ui/react` [S119].

## Sources
- [S49] Combobox docs — https://ui.shadcn.com/docs/components/base/combobox (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/combobox.md`)
- [S119] Combobox registry source (`apps/v4/registry/bases/base/ui/combobox.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/combobox.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S206] Base UI Combobox — https://base-ui.com/react/components/combobox (checked 2026-12-22; fetched as `https://base-ui.com/react/components/combobox.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
