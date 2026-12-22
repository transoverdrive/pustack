# Menubar

**Read first for usage:** [shadcn docs](../docs/shadcn/menubar.mdx), [Base UI menubar](../docs/base-ui/menubar.mdx), [Base UI menu](../docs/base-ui/menu.mdx). This file adds selection notes, values, and corrections.

A visually persistent menu common in desktop applications that provides quick access to a consistent set of commands. [S68]

## Use / avoid
- Use for a visually persistent menu common in desktop applications that provides quick access to a consistent set of commands [S68].
- Use `MenubarCheckboxItem` for toggleable options, `MenubarRadioGroup` / `MenubarRadioItem` for single-select options, and `MenubarSub`, `MenubarSubTrigger`, `MenubarSubContent` for nested menus [S68].
- Put `MenubarLabel` inside a `MenubarGroup` or `MenubarRadioGroup`; Base UI throws an error outside one [S213, S211].
- No explicit avoid rules on the shadcn docs page [S68].

## Variants
- **item variants:** default or `destructive` (`variant="destructive"` on items) [S136].
- **item types:** default, checkbox, radio, submenu trigger, label, separator, shortcut [S68].

Composition:
```text
Menubar
├── MenubarMenu
│   ├── MenubarTrigger
│   └── MenubarContent
│       ├── MenubarGroup
│       │   ├── MenubarLabel
│       │   ├── MenubarItem
│       │   └── MenubarItem
│       ├── MenubarSeparator
│       ├── MenubarGroup
│       │   ├── MenubarLabel
│       │   ├── MenubarCheckboxItem
│       │   └── MenubarCheckboxItem
│       ├── MenubarSeparator
│       ├── MenubarGroup
│       │   ├── MenubarLabel
│       │   └── MenubarRadioGroup
│       │       ├── MenubarRadioItem
│       │       └── MenubarRadioItem
│       └── MenubarSub
│           ├── MenubarSubTrigger
│           └── MenubarSubContent
│               └── MenubarGroup
│                   ├── MenubarLabel
│                   ├── MenubarItem
│                   └── MenubarItem
└── MenubarMenu
    ├── MenubarTrigger
    └── MenubarContent
        └── MenubarGroup
            ├── MenubarLabel
            ├── MenubarItem
            └── MenubarItem
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-menubar` (source rule) | `h-8` → `2rem`; `gap-0.5` → `0.125rem`; `rounded-lg` → `0.625rem`; `p-[3px]` → `3px` | Tailwind class / CSS value | S11, S17 |
| `.cn-menubar-trigger` (source rule) | `rounded-sm` → `0.375rem`; `px-1.5` → `0.375rem`; `py-[2px]` → `2px`; `text-sm` → `0.875rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-menubar-content` (source rule) | `min-w-36` → `9rem`; `rounded-lg` → `0.625rem`; `p-1` → `0.25rem`; `shadow-md` (Tailwind --shadow-md); `duration-100` → `100ms` | Tailwind class / CSS value | S11, S17 |
| `.cn-menubar-item` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `px-1.5` → `0.375rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-menubar-checkbox-item` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `pr-1.5` → `0.375rem`; `pl-7` → `1.75rem`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-menubar-checkbox-item-indicator` (source rule) | `size-4` → `1rem`; `left-1.5` → `0.375rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-menubar-radio-item` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `pr-1.5` → `0.375rem`; `pl-7` → `1.75rem`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-menubar-radio-item-indicator` (source rule) | `size-4` → `1rem`; `left-1.5` → `0.375rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-menubar-label` (source rule) | `px-1.5` → `0.375rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `font-medium` → `500`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-menubar-shortcut` (source rule) | `text-xs` → `0.75rem`; `tracking-widest` → `0.1em` | Tailwind class / CSS value | S11, S17 |
| `.cn-menubar-sub-trigger` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `px-1.5` → `0.375rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `data-inset:pl-7` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-menubar-sub-content` (source rule) | `min-w-32` → `8rem`; `rounded-lg` → `0.625rem`; `p-1` → `0.25rem`; `shadow-lg` (Tailwind --shadow-lg); `duration-100` → `100ms` | Tailwind class / CSS value | S11, S17 |
| `.cn-menu-translucent` (source rule; only with a translucent `menuColor`) | `before:rounded-[inherit]` → `inherit`; `before:-z-1` → `-1` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`menubar.tsx`) | `h-px` → `1px`; `-mx-1` → `-0.25rem`; `my-1` → `0.25rem` | Tailwind class / CSS value | S136, S17 |

## States
- `.cn-menubar-trigger` — `hover:bg-muted`; `aria-expanded:bg-muted` [S11]
- `.cn-menubar-content` — `data-open:animate-in`; `data-open:fade-in-0`; `data-open:zoom-in-95` [S11]
- `.cn-menubar-item` — `focus:bg-accent`; `focus:text-accent-foreground`; `data-[variant=destructive]:text-destructive`; `data-[variant=destructive]:focus:bg-destructive/10`; `dark:data-[variant=destructive]:focus:bg-destructive/20`; `data-[variant=destructive]:focus:text-destructive`; `data-[variant=destructive]:*:[svg]:text-destructive!`; `not-data-[variant=destructive]:focus:**:text-accent-foreground`; `data-disabled:opacity-50`; `data-inset:pl-7` [S11]
- `.cn-menubar-checkbox-item` — `focus:bg-accent`; `focus:text-accent-foreground`; `focus:**:text-accent-foreground`; `data-inset:pl-7` [S11]
- `.cn-menubar-radio-item` — `focus:bg-accent`; `focus:text-accent-foreground`; `focus:**:text-accent-foreground`; `data-disabled:opacity-50`; `data-inset:pl-7` [S11]
- `.cn-menubar-label` — `data-inset:pl-7` [S11]
- Inline TSX state classes — `data-disabled:pointer-events-none`; `data-disabled:opacity-50` [S136]
- `.cn-menu-translucent` (only with a translucent `menuColor`) — `animate-none!` turns off the enter/exit animation; item highlights use `bg-foreground/10`; destructive text uses `text-accent-foreground`; the default preset does not use it. [S11]

## Behavior
- Base UI Menubar hosts Base UI Menu instances; triggers open menus and content defaults to `align="start"`, `alignOffset={-4}`, `sideOffset={8}` [S136].
- Clicking an item closes the menu; checkbox and radio items keep it open by default (`closeOnClick` changes this) [S211].
- Menubar bar itself is `h-8` (`2rem`), `gap-0.5` (`0.125rem`), `rounded-lg`, bordered, with `p-[3px]` (`3px`) [S11].

## Platform notes
- Uses Base UI Menubar + Menu (`@base-ui/react/menubar`, `@base-ui/react/menu`) [S136].

## Sources
- [S68] Menubar docs — https://ui.shadcn.com/docs/components/base/menubar (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/menubar.md`)
- [S136] Menubar registry source (`apps/v4/registry/bases/base/ui/menubar.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/menubar.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S211] Base UI Menu — https://base-ui.com/react/components/menu (checked 2026-12-22; fetched as `https://base-ui.com/react/components/menu.md`)
- [S213] Base UI Menubar — https://base-ui.com/react/components/menubar (checked 2026-12-22; fetched as `https://base-ui.com/react/components/menubar.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
