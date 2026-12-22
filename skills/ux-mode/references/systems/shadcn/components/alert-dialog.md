# Alert Dialog

**Read first for usage:** [shadcn docs](../docs/shadcn/alert-dialog.mdx), [Base UI alert-dialog](../docs/base-ui/alert-dialog.mdx). This file adds selection notes, values, and corrections.

A modal dialog that interrupts the user with important content and expects a response. [S33]

## Use / avoid
- Use for a modal dialog that interrupts the user with important content and expects a response [S33].
- Use `size="sm"` for the smaller layout, `AlertDialogMedia` for an icon/image, and `AlertDialogAction` for the confirming action [S33].
- `AlertDialogAction` renders a plain `Button` and does not close the dialog by itself; close it by controlling `open` (`open` / `onOpenChange`) in the action handler. `AlertDialogCancel` renders the primitive `Close` and closes it [S103].
- Use Dialog instead when the interaction is not a confirmation that interrupts the user [S202].

## Variants
- **size:** `default`, `sm` (default `default`) [S33].
- **media:** optional `AlertDialogMedia` slot (icon or image) [S33].
- **footer layout:** default `flex-col-reverse`; for `size="sm"` uses `group-data-[size=sm]/alert-dialog-content:grid` with `group-data-[size=sm]/alert-dialog-content:grid-cols-2`; `sm:flex-row sm:justify-end` at `sm` [S103].
- **cancel button:** `AlertDialogCancel` defaults to `Button` variant `outline`, size `default` [S103].

Composition:
```text
AlertDialog
├── AlertDialogTrigger
└── AlertDialogContent
    ├── AlertDialogHeader
    │   ├── AlertDialogMedia
    │   ├── AlertDialogTitle
    │   └── AlertDialogDescription
    └── AlertDialogFooter
        ├── AlertDialogCancel
        └── AlertDialogAction
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-alert-dialog-overlay` (source rule) | `duration-100` → `100ms` | Tailwind class / CSS value | S11, S17 |
| `.cn-alert-dialog-content` (source rule) | `gap-4` → `1rem`; `rounded-xl` → `0.875rem`; `p-4` → `1rem`; `duration-100` → `100ms`; `data-[size=default]:sm:max-w-sm` → `24rem` [sm (>= 40rem)]; `data-[size=default]:max-w-xs` → `20rem`; `data-[size=sm]:max-w-xs` → `20rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-alert-dialog-header` (source rule) | `gap-1.5` → `0.375rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-alert-dialog-media` (source rule) | `size-10` → `2.5rem`; `rounded-md` → `0.5rem`; `mb-2` → `0.5rem`; `*:[svg:not([class*='size-'])]:size-6` → `1.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-alert-dialog-title` (source rule) | `text-base` → `1rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-alert-dialog-description` (source rule) | `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-alert-dialog-footer` (source rule) | `rounded-b-xl` → `0.875rem`; `p-4` → `1rem`; `-mx-4` → `-1rem`; `-mb-4` → `-1rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`alert-dialog.tsx`) | `z-50` → `50` | Tailwind class / CSS value | S103, S17 |
| Inline TSX classes (`alert-dialog.tsx`) | `w-full` → `100%`; `z-50` → `50`; `top-1/2` → `50%`; `left-1/2` → `50%`; `-translate-x-1/2` → `-50%`; `-translate-y-1/2` → `-50%` | Tailwind class / CSS value | S103, S17 |
| Inline TSX classes (`alert-dialog.tsx`) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S103, S17 |

## States
- Overlay and content animate with `data-open:animate-in` / `data-closed:animate-out` (`fade-in-0`, `fade-out-0`, `zoom-in-95`, `zoom-out-95`) over `duration-100` [S11].
- `.cn-alert-dialog-overlay` — `data-open:animate-in`; `data-closed:animate-out`; `data-closed:fade-out-0`; `data-open:fade-in-0` [S11]
- `.cn-alert-dialog-content` — `data-open:animate-in`; `data-closed:animate-out`; `data-closed:fade-out-0`; `data-open:fade-in-0`; `data-closed:zoom-out-95`; `data-open:zoom-in-95` [S11]
- `.cn-alert-dialog-title` — `sm:group-data-[size=default]/alert-dialog-content:group-has-data-[slot=alert-dialog-media]/alert-dialog-content:col-start-2` [S11]
- `.cn-alert-dialog-description` — `*:[a]:hover:text-foreground` [S11]

## Behavior
- Modal alert dialog based on Base UI Alert Dialog; `AlertDialogTrigger` opens it and `AlertDialogCancel` (a Base UI Close) closes it [S202, S103].
- Base UI Alert Dialog requires a user response to proceed and uses alert-dialog semantics rather than a plain dialog [S202].

## Platform notes
- Uses Base UI Alert Dialog (`@base-ui/react/alert-dialog`) [S103].

## Sources
- [S33] Alert Dialog docs — https://ui.shadcn.com/docs/components/base/alert-dialog (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/alert-dialog.md`)
- [S103] Alert Dialog registry source (`apps/v4/registry/bases/base/ui/alert-dialog.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/alert-dialog.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S202] Base UI Alert Dialog — https://base-ui.com/react/components/alert-dialog (checked 2026-12-22; fetched as `https://base-ui.com/react/components/alert-dialog.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
