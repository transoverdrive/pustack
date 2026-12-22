# Sheet

**Read first for usage:** [shadcn docs](../docs/shadcn/sheet.mdx), [Base UI dialog](../docs/base-ui/dialog.mdx). This file adds selection notes, values, and corrections.

Extends the Dialog component to display content that complements the main content of the screen. [S82]

## Use / avoid
- Use as a Dialog extension that displays content complementing the main content of the screen, sliding in from a screen edge [S82].
- Use `side` on `SheetContent` (`top`, `right`, `bottom`, `left`; default `right`); set `showCloseButton={false}` to hide the close button [S82, S150].
- Base UI: use Drawer when gesture support or snap points are needed; a panel that slides in from the edge without gestures is a positioned Dialog (Sheet uses Base UI Dialog) [S208].

## Variants
- **side:** `top`, `right` (default), `bottom`, `left` [S82, S150].
- **showCloseButton:** `true` by default; `false` hides the close button [S82, S150].

Composition:
```text
Sheet
├── SheetTrigger
└── SheetContent
    ├── SheetHeader
    │   ├── SheetTitle
    │   └── SheetDescription
    └── SheetFooter
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-sheet-content` (source rule) | `gap-4` → `1rem`; `text-sm` → `0.875rem`; `shadow-lg` (Tailwind --shadow-lg); `duration-200` → `200ms`; `ease-in-out` → `cubic-bezier(0.4, 0, 0.2, 1)`; `z-50` → `50`; `data-[side=left]:sm:max-w-sm` → `24rem` [sm (>= 40rem)]; `data-[side=right]:sm:max-w-sm` → `24rem` [sm (>= 40rem)]; `data-[side=bottom]:h-auto` → `auto`; `data-[side=left]:h-full` → `100%`; `data-[side=left]:w-3/4` → `75%`; `data-[side=right]:h-full` → `100%` | Tailwind class / CSS value | S11, S17 |
| `.cn-sheet-close` (source rule) | `top-3` → `0.75rem`; `right-3` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sheet-header` (source rule) | `gap-0.5` → `0.125rem`; `p-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sheet-footer` (source rule) | `gap-2` → `0.5rem`; `p-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-sheet-title` (source rule) | `text-base` → `1rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-sheet-description` (source rule) | `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`sheet.tsx`) | `duration-150` → `150ms`; `z-50` → `50` | Tailwind class / CSS value | S150, S17 |
| Inline TSX classes (`sheet.tsx`) | `data-[side=bottom]:data-ending-style:translate-y-[2.5rem]` → `2.5rem`; `data-[side=bottom]:data-starting-style:translate-y-[2.5rem]` → `2.5rem`; `data-[side=left]:data-ending-style:translate-x-[-2.5rem]` → `-2.5rem`; `data-[side=left]:data-starting-style:translate-x-[-2.5rem]` → `-2.5rem`; `data-[side=right]:data-ending-style:translate-x-[2.5rem]` → `2.5rem`; `data-[side=right]:data-starting-style:translate-x-[2.5rem]` → `2.5rem`; `data-[side=top]:data-ending-style:translate-y-[-2.5rem]` → `-2.5rem`; `data-[side=top]:data-starting-style:translate-y-[-2.5rem]` → `-2.5rem` | Tailwind class / CSS value | S150, S17 |

## States
- Inline TSX state classes — `data-ending-style:opacity-0`; `data-starting-style:opacity-0`; `data-[side=bottom]:data-ending-style:translate-y-[2.5rem]`; `data-[side=bottom]:data-starting-style:translate-y-[2.5rem]`; `data-[side=left]:data-ending-style:translate-x-[-2.5rem]`; `data-[side=left]:data-starting-style:translate-x-[-2.5rem]`; `data-[side=right]:data-ending-style:translate-x-[2.5rem]`; `data-[side=right]:data-starting-style:translate-x-[2.5rem]`; `data-[side=top]:data-ending-style:translate-y-[-2.5rem]`; `data-[side=top]:data-starting-style:translate-y-[-2.5rem]` [S150]

## Behavior
- Built on Base UI Dialog (`@base-ui/react/dialog`): focus moves inside on open, Tab/Shift+Tab loop, Esc requests close, focus returns to the trigger; background content is inert [S150, S208].
- Left/right sheets are `w-3/4` (`75%`) and `sm:max-w-sm` (`24rem`); top/bottom sheets are `h-auto` and span the inline axis; open/close translates by `2.5rem` and fades opacity over `duration-200 ease-in-out` [S11].

## Platform notes
- Uses Base UI Dialog under the `Sheet` name (`@base-ui/react/dialog`) [S150, S208].

## Sources
- [S82] Sheet docs — https://ui.shadcn.com/docs/components/base/sheet (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/sheet.md`)
- [S150] Sheet registry source (`apps/v4/registry/bases/base/ui/sheet.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/sheet.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S208] Base UI Dialog — https://base-ui.com/react/components/dialog (checked 2026-12-22; fetched as `https://base-ui.com/react/components/dialog.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
