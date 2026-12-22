# Tabs

**Read first for usage:** [shadcn docs](../docs/shadcn/tabs.mdx), [Base UI tabs](../docs/base-ui/tabs.mdx). This file adds selection notes, values, and corrections.

A set of layered sections of content—known as tab panels—that are displayed one at a time. [S89]

## Use / avoid
- Use for layered sections of content (tab panels) displayed one at a time [S89].
- Use `variant="line"` on `TabsList` for a line style and `orientation="vertical"` for vertical tabs [S89].
- The installed `Tabs` uses `orientation` only for styling and does not pass it to Base UI, so vertical tabs keep horizontal arrow keys. Pass `orientation={orientation}` to `TabsPrimitive.Root` in `tabs.tsx` [S157].
- No explicit avoid rules on the shadcn docs page [S89].

## Variants
- **TabsList variant:** `default`, `line` (default `default`) [S89, S157].
- **orientation:** `horizontal` (default), `vertical` [S89, S157].
- **states:** active (`data-active`), disabled/aria-disabled, hover, focus-visible [S11].

Composition:
```text
Tabs
├── TabsList
│   ├── TabsTrigger
│   └── TabsTrigger
├── TabsContent
└── TabsContent
```

## Default appearance and interaction

- **Default appearance:** `Tabs` defaults to `orientation="horizontal"`; `TabsList` defaults to `variant="default"` (`bg-muted`) vs `line` (`gap-1` → `0.25rem`, `bg-transparent`, underline indicator). `.cn-tabs` has `gap-2` → `0.5rem`; `.cn-tabs-list` has `rounded-lg` → `0.625rem`, `p-[3px]` → `3px`, horizontal height `h-8` → `2rem`; `.cn-tabs-trigger` has `gap-1.5` → `0.375rem`, `rounded-md` → `0.5rem`, `px-1.5` → `0.375rem`, `py-0.5` → `0.125rem`, `text-sm` → `0.875rem`, `font-medium` → `500`; active tab uses `data-active:bg-background data-active:text-foreground`; line indicator is `after:h-0.5` → `0.125rem`. Detailed class rows are below. [S11, S157, S17]
- **Keyboard / activation defaults (Base UI Tabs):** Root `orientation` default `'horizontal'`; List `activateOnFocus` default `false` (arrow-key focus does not automatically change the active tab; tabs are activated with Enter or Space); List `loopFocus` default `true` (arrow-key focus loops back to the first item at the end of the list). [S223]
- **Trigger sizing:** Tabs defines its own trigger dimensions (no inherited component size; see class rows below).

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-tabs` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-tabs-list` (source rule) | `rounded-lg` → `0.625rem`; `p-[3px]` → `3px`; `group-data-horizontal/tabs:h-8` → `2rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-tabs-trigger` (source rule) | `gap-1.5` → `0.375rem`; `rounded-md` → `0.5rem`; `px-1.5` → `0.375rem`; `py-0.5` → `0.125rem`; `text-sm` → `0.875rem`; `font-medium` → `500`; `has-data-[icon=inline-end]:pr-1` → `0.25rem`; `has-data-[icon=inline-start]:pl-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-tabs-content` (source rule) | `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`tabs.tsx`) | `gap-1` → `0.25rem` | Tailwind class / CSS value | S157, S17 |
| Inline TSX classes (`tabs.tsx`) | `h-[calc(100%-1px)]` → `calc(100%-1px)`; `group-data-vertical/tabs:w-full` → `100%`; `group-data-vertical/tabs:justify-start` (vertical triggers start-aligned) | Tailwind class / CSS value | S157, S17 |
| Inline TSX classes (`tabs.tsx`) | `group-data-horizontal/tabs:after:h-0.5` → `0.125rem`; `group-data-vertical/tabs:after:w-0.5` → `0.125rem`; `group-data-horizontal/tabs:after:bottom-[-5px]` → `-5px`; `group-data-vertical/tabs:after:-right-1` → `-0.25rem` | Tailwind class / CSS value | S157, S17 |

## States
- `.cn-tabs-list` — `data-[variant=line]:rounded-none` [S11]
- `.cn-tabs-trigger` — `group-data-[variant=default]/tabs-list:data-active:shadow-sm`; `group-data-[variant=line]/tabs-list:data-active:shadow-none` [S11]
- Inline TSX state classes — `hover:text-foreground`; `focus-visible:border-ring`; `focus-visible:ring-[3px]`; `focus-visible:ring-ring/50`; `focus-visible:outline-1`; `focus-visible:outline-ring`; `disabled:pointer-events-none`; `disabled:opacity-50`; `aria-disabled:pointer-events-none`; `aria-disabled:opacity-50`; `dark:hover:text-foreground`; `group-data-[variant=line]/tabs-list:data-active:bg-transparent` [S157]

## Behavior
- Base UI Tabs provides tablist/tab/panel semantics and keyboard navigation; active tab is styled via `data-active` with `bg-background` in default variant and an underline indicator in `line` variant [S157, S11].
- Line indicator is `h-0.5` (`0.125rem`) horizontal / `w-0.5` vertical, placed at bottom/right of the trigger [S157].

## Platform notes
- Uses Base UI Tabs (`@base-ui/react/tabs`) [S157].

## Sources
- [S89] Tabs docs — https://ui.shadcn.com/docs/components/base/tabs (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/tabs.md`)
- [S157] Tabs registry source (`apps/v4/registry/bases/base/ui/tabs.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/tabs.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S223] Base UI Tabs — https://base-ui.com/react/components/tabs (checked 2026-12-22; fetched as `https://base-ui.com/react/components/tabs.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
