# Command

**Read first for usage:** [shadcn docs](../docs/shadcn/command.mdx). This file adds selection notes, values, and corrections.

Command menu for search and quick actions. [S50]

## Use / avoid
- Use as a command menu for search and quick actions [S50].
- Use `CommandDialog` to place the palette in a Dialog. It adds no `Command` root, so put `Command` inside it and compose `CommandInput`, `CommandList`, `CommandEmpty`, `CommandGroup`, `CommandItem`, `CommandSeparator`, and `CommandShortcut` in that `Command` [S50, S120].
- No explicit avoid rules on the shadcn docs page [S50].

## Variants
- **parts:** `Command`, `CommandDialog`, `CommandInput`, `CommandList`, `CommandEmpty`, `CommandGroup`, `CommandItem`, `CommandSeparator`, `CommandShortcut` [S50].
- **CommandDialog props:** `title` (default `Command Palette`), `description` (default `Search for a command to run...`), `showCloseButton` (default `false`) [S120].

Composition:
```text
Command
├── CommandInput
└── CommandList
    ├── CommandEmpty
    ├── CommandGroup
    │   ├── CommandItem
    │   └── CommandItem
    ├── CommandSeparator
    └── CommandGroup
        ├── CommandItem
        └── CommandItem
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-command` (source rule) | `rounded-xl!` → `0.875rem`; `p-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-command-dialog` (source rule) | `rounded-xl!` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-command-input-wrapper` (source rule) | `p-1` → `0.25rem`; `pb-0` → `0` | Tailwind class / CSS value | S11, S17 |
| `.cn-command-input-group` (source rule) | `h-8!` → `2rem`; `rounded-lg!` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-command-input-icon` (source rule) | `size-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-command-input` (source rule) | `w-full` → `100%`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-command-list` (source rule) | `max-h-72` → `18rem`; `scroll-py-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-command-empty` (source rule) | `py-6` → `1.5rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-command-group` (source rule) | `p-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-command-separator` (source rule) | `h-px` → `1px`; `-mx-1` → `-0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-command-item` (source rule) | `gap-2` → `0.5rem`; `rounded-sm` → `0.375rem`; `in-data-[slot=dialog-content]:rounded-lg!` → `0.625rem` (rounded-lg inside CommandDialog); `px-2` → `0.5rem`; `py-1.5` → `0.375rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-command-shortcut` (source rule) | `text-xs` → `0.75rem`; `tracking-widest` → `0.1em` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`command.tsx`) | `top-1/3` → `33.33%` | Tailwind class / CSS value | S120, S17 |

## States
- `.cn-command-item` — `data-selected:bg-muted`; `data-selected:text-foreground`; `data-selected:*:[svg]:text-foreground` [S11]
- Inline TSX state classes — `disabled:cursor-not-allowed`; `disabled:opacity-50`; `group-has-data-[slot=command-shortcut]/command-item:hidden` [S120]

## Behavior
- Built on `cmdk`; `CommandDialog` renders a Dialog with an `sr-only` header and a top-positioned content panel (`top-1/3`, `p-0`) [S120, S50].
- Filtering and keyboard navigation come from `cmdk`; items expose selected state via `data-selected` [S120, S11].

## Platform notes
- Depends on `cmdk` (docs install: `npm install cmdk`) [S50, S120].

## Sources
- [S50] Command docs — https://ui.shadcn.com/docs/components/base/command (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/command.md`)
- [S120] Command registry source (`apps/v4/registry/bases/base/ui/command.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/command.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
