# Dropdown Menu

**Read first for usage:** [shadcn docs](../docs/shadcn/dropdown-menu.mdx), [Base UI menu](../docs/base-ui/menu.mdx). This file adds selection notes, values, and corrections.

Displays a menu to the user — such as a set of actions or functions — triggered by a button. [S57]

## Use / avoid
- Use to display a menu of actions or functions triggered by a button [S57].
- Use `DropdownMenuSub` for nested actions, `DropdownMenuShortcut` for keyboard hints, `DropdownMenuCheckboxItem` for toggles, `DropdownMenuRadioGroup` for exclusive choices, and `variant="destructive"` for irreversible actions [S57].
- Pass the button to `DropdownMenuTrigger` with the `render` prop; an icon-only trigger needs an `aria-label` [S57].
- Put `DropdownMenuLabel` inside a `DropdownMenuGroup` or `DropdownMenuRadioGroup`; Base UI throws an error outside one [S211].
- To open a dialog from an item, keep the `Dialog` outside the menu, control its `open` state, and set it in the item's `onClick` [S211].
- No explicit avoid rules on the shadcn docs page [S57].

## Variants
- **item variants:** default or `destructive` (`variant="destructive"`) [S57].
- **item types:** default, checkbox, radio, submenu trigger, label, separator, shortcut [S57].
- **positioning:** Base UI Menu supports placement sides; style-nova includes logical sides `inline-start` / `inline-end` [S11].

Composition:
```text
DropdownMenu
├── DropdownMenuTrigger
└── DropdownMenuContent
    ├── DropdownMenuGroup
    │   ├── DropdownMenuLabel
    │   ├── DropdownMenuItem
    │   └── DropdownMenuItem
    ├── DropdownMenuSeparator
    ├── DropdownMenuGroup
    │   ├── DropdownMenuLabel
    │   ├── DropdownMenuCheckboxItem
    │   └── DropdownMenuCheckboxItem
    ├── DropdownMenuSeparator
    ├── DropdownMenuGroup
    │   ├── DropdownMenuLabel
    │   └── DropdownMenuRadioGroup
    │       ├── DropdownMenuRadioItem
    │       └── DropdownMenuRadioItem
    └── DropdownMenuSub
        ├── DropdownMenuSubTrigger
        └── DropdownMenuSubContent
            └── DropdownMenuGroup
                ├── DropdownMenuLabel
                ├── DropdownMenuItem
                └── DropdownMenuItem
```

## Default appearance and interaction

- **Default appearance:** `DropdownMenuContent` uses `.cn-dropdown-menu-content` (`min-w-32` → `8rem`, `rounded-lg` → `0.625rem`, `p-1` → `0.25rem`, `shadow-md`, `ring-1`, `duration-100` → `100ms`); default items use `.cn-dropdown-menu-item` (`gap-1.5` → `0.375rem`, `rounded-md` → `0.5rem`, `px-1.5` → `0.375rem`, `py-1` → `0.25rem`, `text-sm` → `0.875rem`) with `focus:bg-accent` / `focus:text-accent-foreground` highlight states. Detailed class rows are below. [S11, S17]
- **Trigger sizing:** DropdownMenu does not define trigger dimensions; docs examples render `DropdownMenuTrigger` around a `Button` (`render={<Button variant="outline" />}`) — use Button dimensions in [button.md](button.md). [S57]
- **Keyboard / activation defaults (Base UI Menu):** `orientation` default `'vertical'` (roving focus uses up/down arrow keys); `loopFocus` default `true` (arrow-key focus loops from the end back to the first item); `modal` default `true`; item `closeOnClick` default `true` (checkbox and radio items default to `false`, so the menu stays open); `openOnHover` is opt-in, with hover `delay` default `100` ms and `closeDelay` default `0` ms when enabled. Items use text labels for keyboard text navigation (`label` prop overrides the rendered text). [S211]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-dropdown-menu-content` (source rule) | `min-w-32` → `8rem`; `rounded-lg` → `0.625rem`; `p-1` → `0.25rem`; `shadow-md` (Tailwind --shadow-md); `duration-100` → `100ms` | Tailwind class / CSS value | S11, S17 |
| `.cn-dropdown-menu-item` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `px-1.5` → `0.375rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-dropdown-menu-checkbox-item` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `pr-8` → `2rem`; `pl-1.5` → `0.375rem`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-dropdown-menu-radio-item` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `pr-8` → `2rem`; `pl-1.5` → `0.375rem`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-dropdown-menu-item-indicator` (source rule) | `right-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-dropdown-menu-label` (source rule) | `px-1.5` → `0.375rem`; `py-1` → `0.25rem`; `text-xs` → `0.75rem`; `font-medium` → `500`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-dropdown-menu-separator` (source rule) | `h-px` → `1px`; `-mx-1` → `-0.25rem`; `my-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-dropdown-menu-shortcut` (source rule) | `text-xs` → `0.75rem`; `tracking-widest` → `0.1em` | Tailwind class / CSS value | S11, S17 |
| `.cn-dropdown-menu-sub-trigger` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `px-1.5` → `0.375rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-dropdown-menu-sub-content` (source rule, used by active Base UI `DropdownMenuSubContent`) | `min-w-[96px]` → `96px`; `rounded-lg` → `0.625rem`; `p-1` → `0.25rem`; `shadow-lg` (Tailwind --shadow-lg); `duration-100` → `100ms` | Tailwind class / CSS value | S11, S125, S17 |
| `.cn-menu-translucent` (source rule; only with a translucent `menuColor`) | `before:rounded-[inherit]` → `inherit`; `before:-z-1` → `-1` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`dropdown-menu.tsx`) | `z-50` → `50` | Tailwind class / CSS value | S125, S17 |
| Inline TSX classes (`dropdown-menu.tsx`) | `max-h-(--available-height)` → `var(--available-height)`; `w-(--anchor-width)` → `var(--anchor-width)`; `z-50` → `50` | Tailwind class / CSS value | S125, S17 |
| Inline TSX classes (`dropdown-menu.tsx`) | `w-auto` → `auto` | Tailwind class / CSS value | S125, S17 |

### Legacy / unapplied stylesheet rules

- `.cn-dropdown-menu-subcontent` (style-nova rule; **legacy/unapplied** — not referenced by active Base UI `dropdown-menu.tsx`, whose `DropdownMenuSubContent` uses `.cn-dropdown-menu-sub-content`): `shadow-lg` (Tailwind --shadow-lg). [S11, S125, S17]

## States
- `.cn-dropdown-menu-content` — `data-open:animate-in`; `data-closed:animate-out`; `data-closed:fade-out-0`; `data-open:fade-in-0`; `data-closed:zoom-out-95`; `data-open:zoom-in-95` [S11]
- `.cn-dropdown-menu-item` — `focus:bg-accent`; `focus:text-accent-foreground`; `data-[variant=destructive]:text-destructive`; `data-[variant=destructive]:focus:bg-destructive/10`; `dark:data-[variant=destructive]:focus:bg-destructive/20`; `data-[variant=destructive]:focus:text-destructive`; `data-[variant=destructive]:*:[svg]:text-destructive`; `not-data-[variant=destructive]:focus:**:text-accent-foreground`; `data-inset:pl-7` [S11]
- `.cn-dropdown-menu-checkbox-item` — `focus:bg-accent`; `focus:text-accent-foreground`; `focus:**:text-accent-foreground`; `data-inset:pl-7` [S11]
- `.cn-dropdown-menu-radio-item` — `focus:bg-accent`; `focus:text-accent-foreground`; `focus:**:text-accent-foreground`; `data-inset:pl-7` [S11]
- `.cn-dropdown-menu-label` — `data-inset:pl-7` [S11]
- `.cn-dropdown-menu-sub-trigger` — `focus:bg-accent`; `focus:text-accent-foreground`; `data-open:bg-accent`; `data-open:text-accent-foreground`; `not-data-[variant=destructive]:focus:**:text-accent-foreground`; `data-inset:pl-7` [S11]
- Inline TSX state classes — `data-closed:overflow-hidden`; `data-disabled:pointer-events-none`; `data-disabled:opacity-50` [S125]
- `.cn-menu-translucent` (only with a translucent `menuColor`) — `animate-none!` turns off the enter/exit animation; item highlights use `bg-foreground/10`; destructive text uses `text-accent-foreground`; the default preset does not use it. [S11]

## Behavior
- Base UI Menu provides keyboard navigation; opening on hover is configured with `openOnHover` on `Menu.Trigger` (with `delay`) [S211].
- Content opens/closes with `data-open` / `data-closed` animations over `duration-100`; items use `focus:bg-accent` and destructive item styling [S11].
- Docs shows using an Avatar as the trigger and a complex menu example [S57].

## Platform notes
- Uses Base UI Menu (`@base-ui/react/menu`) as the Dropdown Menu primitive [S125, S211].

## Sources
- [S57] Dropdown Menu docs — https://ui.shadcn.com/docs/components/base/dropdown-menu (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/dropdown-menu.md`)
- [S125] Dropdown Menu registry source (`apps/v4/registry/bases/base/ui/dropdown-menu.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/dropdown-menu.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S211] Base UI Menu — https://base-ui.com/react/components/menu (checked 2026-12-22; fetched as `https://base-ui.com/react/components/menu.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
