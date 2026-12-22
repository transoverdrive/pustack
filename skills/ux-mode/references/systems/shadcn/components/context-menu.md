# Context Menu

**Read first for usage:** [shadcn docs](../docs/shadcn/context-menu.mdx), [Base UI context-menu](../docs/base-ui/context-menu.mdx), [Base UI menu](../docs/base-ui/menu.mdx). This file adds selection notes, values, and corrections.

Displays a menu of actions triggered by a right click. [S51]

## Use / avoid
- Use to display a menu of actions triggered by a right click [S51].
- Use `ContextMenuSub` for nested actions, `ContextMenuShortcut` for keyboard hints, `ContextMenuCheckboxItem` for toggles, `ContextMenuRadioItem` for exclusive choices, and `variant="destructive"` for destructive items [S51].
- Put `ContextMenuLabel` inside a `ContextMenuGroup` or `ContextMenuRadioGroup`; Base UI throws an error outside one [S207, S211].
- Wrap `ContextMenuRadioItem`s in a `ContextMenuRadioGroup` [S51].
- Base UI: use context menus as an enhancement; do not make a context menu the only way to perform actions, especially on touch or with assistive technology—always provide visible controls [S207].

## Variants
- **item variants:** default or `destructive` (`variant="destructive"`) [S51].
- **item types:** default, checkbox, radio, submenu trigger, label, separator, shortcut [S51].
- **placement:** `side` supports `inline-start` / `inline-end` in addition to physical sides [S51].

Composition:
```text
ContextMenu
├── ContextMenuTrigger
└── ContextMenuContent
    ├── ContextMenuGroup
    │   ├── ContextMenuLabel
    │   ├── ContextMenuItem
    │   └── ContextMenuItem
    ├── ContextMenuSeparator
    ├── ContextMenuGroup
    │   ├── ContextMenuLabel
    │   ├── ContextMenuCheckboxItem
    │   └── ContextMenuCheckboxItem
    ├── ContextMenuSeparator
    ├── ContextMenuGroup
    │   ├── ContextMenuLabel
    │   └── ContextMenuRadioGroup
    │       ├── ContextMenuRadioItem
    │       └── ContextMenuRadioItem
    └── ContextMenuSub
        ├── ContextMenuSubTrigger
        └── ContextMenuSubContent
            └── ContextMenuGroup
                ├── ContextMenuItem
                └── ContextMenuItem
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-context-menu-content` (source rule) | `min-w-36` → `9rem`; `rounded-lg` → `0.625rem`; `p-1` → `0.25rem`; `shadow-md` (Tailwind --shadow-md); `duration-100` → `100ms` | Tailwind class / CSS value | S11, S17 |
| `.cn-context-menu-item` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `px-1.5` → `0.375rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-context-menu-checkbox-item` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `pr-8` → `2rem`; `pl-1.5` → `0.375rem`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-context-menu-radio-item` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `pr-8` → `2rem`; `pl-1.5` → `0.375rem`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-context-menu-item-indicator` (source rule) | `right-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-context-menu-label` (source rule) | `px-1.5` → `0.375rem`; `py-1` → `0.25rem`; `text-xs` → `0.75rem`; `font-medium` → `500`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-context-menu-separator` (source rule) | `h-px` → `1px`; `-mx-1` → `-0.25rem`; `my-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-context-menu-shortcut` (source rule) | `text-xs` → `0.75rem`; `tracking-widest` → `0.1em` | Tailwind class / CSS value | S11, S17 |
| `.cn-context-menu-sub-trigger` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `px-1.5` → `0.375rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-context-menu-subcontent` (source rule, used by active Base UI `ContextMenuSubContent`) | `shadow-lg` (Tailwind --shadow-lg) | Tailwind class / CSS value | S11, S121, S17 |
| `.cn-menu-translucent` (source rule; only with a translucent `menuColor`) | `before:rounded-[inherit]` → `inherit`; `before:-z-1` → `-1` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`context-menu.tsx`) | `z-50` → `50` | Tailwind class / CSS value | S121, S17 |
| Inline TSX classes (`context-menu.tsx`) | `max-h-(--available-height)` → `var(--available-height)`; `z-50` → `50` | Tailwind class / CSS value | S121, S17 |

### Legacy / unapplied stylesheet rules

- `.cn-context-menu-sub-content` (style-nova rule; **legacy/unapplied** — not referenced by active Base UI `context-menu.tsx`, whose `ContextMenuSubContent` uses `.cn-context-menu-subcontent` instead): `min-w-32` → `8rem`; `rounded-lg` → `0.625rem`; `p-1` → `0.25rem`; `shadow-lg` (Tailwind --shadow-lg); `duration-100` → `100ms`. [S11, S121, S17]

## States
- `.cn-context-menu-content` — `data-open:animate-in`; `data-closed:animate-out`; `data-closed:fade-out-0`; `data-open:fade-in-0`; `data-closed:zoom-out-95`; `data-open:zoom-in-95` [S11]
- `.cn-context-menu-item` — `focus:bg-accent`; `focus:text-accent-foreground`; `data-[variant=destructive]:text-destructive`; `data-[variant=destructive]:focus:bg-destructive/10`; `dark:data-[variant=destructive]:focus:bg-destructive/20`; `data-[variant=destructive]:focus:text-destructive`; `data-[variant=destructive]:*:[svg]:text-destructive`; `focus:*:[svg]:text-accent-foreground`; `data-inset:pl-7` [S11]
- `.cn-context-menu-checkbox-item` — `focus:bg-accent`; `focus:text-accent-foreground`; `data-inset:pl-7` [S11]
- `.cn-context-menu-radio-item` — `focus:bg-accent`; `focus:text-accent-foreground`; `data-inset:pl-7` [S11]
- `.cn-context-menu-label` — `data-inset:pl-7` [S11]
- `.cn-context-menu-sub-trigger` — `focus:bg-accent`; `focus:text-accent-foreground`; `data-open:bg-accent`; `data-open:text-accent-foreground`; `data-inset:pl-7` [S11]
- Inline TSX state classes — `data-disabled:pointer-events-none`; `data-disabled:opacity-50` [S121]
- `.cn-menu-translucent` (only with a translucent `menuColor`) — `animate-none!` turns off the enter/exit animation; item highlights use `bg-foreground/10`; destructive text uses `text-accent-foreground`; the default preset does not use it. [S11]

## Behavior
- Base UI Context Menu primitive opens on right click or long press and provides keyboard navigation; items show focus state via `focus:bg-accent` [S121, S207, S11].
- Clicking an item closes the menu; checkbox and radio items keep it open by default (`closeOnClick` changes this) [S211].
- Content animates in/out using `data-open` / `data-closed` states over `duration-100` and supports submenus [S11].

## Platform notes
- Uses Base UI Context Menu (`@base-ui/react/context-menu`) [S121].

## Sources
- [S51] Context Menu docs — https://ui.shadcn.com/docs/components/base/context-menu (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/context-menu.md`)
- [S121] Context Menu registry source (`apps/v4/registry/bases/base/ui/context-menu.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/context-menu.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S211] Base UI Menu — https://base-ui.com/react/components/menu (checked 2026-12-22; fetched as `https://base-ui.com/react/components/menu.md`)
- [S207] Base UI Context Menu — https://base-ui.com/react/components/context-menu (checked 2026-12-22; fetched as `https://base-ui.com/react/components/context-menu.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
