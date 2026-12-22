# Select

**Read first for usage:** [shadcn docs](../docs/shadcn/select.mdx), [Base UI select](../docs/base-ui/select.mdx). This file adds selection notes, values, and corrections.

Displays a list of options for the user to pick from—triggered by a button. [S80]

## Use / avoid
- Use to display a list of options for the user to pick from, triggered by a button [S80].
- Base UI: `SelectValue` renders the raw value; pass the `items` prop to `Select` so the trigger shows the matching label, and set the text shown before a value is chosen with the `placeholder` prop on `SelectValue` [S219].
- Use `SelectGroup`, `SelectLabel`, and `SelectSeparator` to organize items; use `alignItemWithTrigger` on `SelectContent` to control whether the selected item aligns over the trigger (default `true`, otherwise aligns to trigger edge) [S80].
- Base UI: Select is not filterable; use Combobox when the list is long enough to need filtering [S219].
- Give the trigger an accessible name: match `FieldLabel htmlFor` to the `id` on `SelectTrigger`, or put `aria-label` on `SelectTrigger`. A `FieldLabel` without `htmlFor` is not tied to it, and `SelectLabel` is a group heading, not the field label [S219, S148].
- Put `SelectLabel` inside a `SelectGroup`; Base UI throws an error outside one [S219].

## Variants
- **SelectTrigger size:** `default`, `sm` (default `default`) [S148].
- **SelectContent positioning defaults:** `side="bottom"`, `sideOffset={4}`, `align="center"`, `alignOffset={0}`, `alignItemWithTrigger={true}`; while it is `true`, `side` and `align` have no effect except in fallback mode [S148, S219].
- **states:** open/closed, disabled items, invalid (`aria-invalid` on `SelectTrigger` + `data-invalid` on `Field`), placeholder value [S80, S11].
- **content:** grouped items, scrollable list with scroll up/down buttons [S80].

Composition:
```text
Select
├── SelectTrigger
│   └── SelectValue
└── SelectContent
    ├── SelectGroup
    │   ├── SelectLabel
    │   ├── SelectItem
    │   └── SelectItem
    ├── SelectSeparator
    └── SelectGroup
        ├── SelectLabel
        ├── SelectItem
        └── SelectItem
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-select-trigger` (source rule) | `gap-1.5` → `0.375rem`; `rounded-lg` → `0.625rem`; `py-2` → `0.5rem`; `text-sm` → `0.875rem`; `pr-2` → `0.5rem`; `pl-2.5` → `0.625rem`; `data-[size=default]:h-8` → `2rem`; `data-[size=sm]:h-7` → `1.75rem`; `data-[size=sm]:rounded-[min(var(--radius-md),10px)]` → `min(var(--radius-md),10px)` | Tailwind class / CSS value | S11, S17 |
| `.cn-select-trigger-icon` (source rule) | `size-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-select-content` (source rule) | `min-w-36` → `9rem`; `rounded-lg` → `0.625rem`; `shadow-md` (Tailwind --shadow-md); `duration-100` → `100ms` | Tailwind class / CSS value | S11, S17 |
| `.cn-select-label` (source rule) | `px-1.5` → `0.375rem`; `py-1` → `0.25rem`; `text-xs` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-select-item` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `pr-8` → `2rem`; `pl-1.5` → `0.375rem`; `*:[span]:last:gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-select-item-indicator` (source rule) | `size-4` → `1rem`; `right-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-select-group` (source rule) | `p-1` → `0.25rem`; `scroll-my-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-select-item-text` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-select-separator` (source rule) | `h-px` → `1px`; `-mx-1` → `-0.25rem`; `my-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-select-scroll-up-button` (source rule) | `py-1` → `0.25rem`; `z-10` → `10` | Tailwind class / CSS value | S11, S17 |
| `.cn-select-scroll-down-button` (source rule) | `py-1` → `0.25rem`; `z-10` → `10` | Tailwind class / CSS value | S11, S17 |
| `.cn-menu-translucent` (source rule; only with a translucent `menuColor`) | `before:rounded-[inherit]` → `inherit`; `before:-z-1` → `-1` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`select.tsx`) | `z-50` → `50` | Tailwind class / CSS value | S148, S17 |
| Inline TSX classes (`select.tsx`) | `max-h-(--available-height)` → `var(--available-height)`; `w-(--anchor-width)` → `var(--anchor-width)`; `z-50` → `50` | Tailwind class / CSS value | S148, S17 |
| Inline TSX classes (`select.tsx`) | `w-full` → `100%` (items and scroll buttons; `SelectTrigger` is `w-fit`, so add `w-full` for a full-width field) | Tailwind class / CSS value | S148, S17 |

## States
- `.cn-select-trigger` — `dark:hover:bg-input/50`; `focus-visible:border-ring`; `focus-visible:ring-ring/50`; `aria-invalid:ring-destructive/20`; `dark:aria-invalid:ring-destructive/40`; `aria-invalid:border-destructive`; `dark:aria-invalid:border-destructive/50`; `focus-visible:ring-3`; `aria-invalid:ring-3` [S11]
- `.cn-select-content` — `data-open:animate-in`; `data-closed:animate-out`; `data-closed:fade-out-0`; `data-open:fade-in-0`; `data-closed:zoom-out-95`; `data-open:zoom-in-95` [S11]
- `.cn-select-item` — `focus:bg-accent`; `focus:text-accent-foreground`; `not-data-[variant=destructive]:focus:**:text-accent-foreground` [S11]
- `.cn-menu-translucent` (only with a translucent `menuColor`) — `animate-none!` turns off the enter/exit animation; `**:data-[slot$=-item]:focus:bg-foreground/10`; `**:data-[slot$=-item]:data-highlighted:bg-foreground/10`; `**:data-[slot$=-trigger]:focus:bg-foreground/10`; `**:data-[slot$=-trigger]:aria-expanded:bg-foreground/10!`; `**:data-[variant=destructive]:focus:bg-foreground/10!`; `**:data-[variant=destructive]:text-accent-foreground!`; `**:data-[variant=destructive]:**:text-accent-foreground!`; the default preset does not use it. [S11]
- Inline TSX state classes — `disabled:cursor-not-allowed`; `disabled:opacity-50`; `data-disabled:pointer-events-none`; `data-disabled:opacity-50` [S148]

## Behavior
- Base UI Select: popup by default overlaps the trigger so the selected item text aligns with the trigger value; this is disabled on touch input and falls back when viewport space is insufficient or the trigger is within 20px of the viewport top/bottom edges [S219].
- Base UI: opening the select from the keyboard highlights the selected item; when none is selected it highlights the first item (last with ArrowUp) [S219].
- Base UI: closing animation keeps the popup mounted until the animation finishes [S219].

## Platform notes
- Uses Base UI Select (`@base-ui/react/select`) [S148].

## Sources
- [S80] Select docs — https://ui.shadcn.com/docs/components/base/select (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/select.md`)
- [S148] Select registry source (`apps/v4/registry/bases/base/ui/select.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/select.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S219] Base UI Select — https://base-ui.com/react/components/select (checked 2026-12-22; fetched as `https://base-ui.com/react/components/select.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
