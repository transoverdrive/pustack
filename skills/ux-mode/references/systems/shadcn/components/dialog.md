# Dialog

**Read first for usage:** [shadcn docs](../docs/shadcn/dialog.mdx), [Base UI dialog](../docs/base-ui/dialog.mdx). This file adds selection notes, values, and corrections.

A window overlaid on either the primary window or another dialog window, rendering the content underneath inert. [S54]

## Use / avoid
- Use when a modal window should overlay the page and render content underneath inert, for a focused task or important content without navigating away [S54, S208].
- Use `DialogHeader`, `DialogTitle`, `DialogDescription`, and `DialogFooter` to compose the content; to replace the default close control, set `showCloseButton={false}` and add your own visible close button with `DialogClose` [S54].
- Pass a button to `DialogTrigger` / `DialogClose` with the `render` prop, not as a child; both already render a button [S122, S208].
- Always include `DialogTitle`; it is what names the dialog for assistive technology. Hide it with `sr-only` if it should not be visible [S208].
- Base UI: use a Popover or menu when the content is a small hint or a few quick actions; dialogs interrupt on purpose [S208].
- Base UI: Dialog does not support gestures; use Drawer when gesture support or snap points are needed [S208].
- Base UI: avoid full-screen modals unless the task truly needs a whole screen [S208].

## Variants
- **close control:** `showCloseButton` defaults to `true`; set `false` to hide the top-right close button [S54, S122].
- **size:** default content width is `max-w-[calc(100%-2rem)]` with `sm:max-w-sm`; docs examples override with classes such as `sm:max-w-md` [S11, S54].
- **content patterns in docs:** custom close button, no close button, sticky footer, scrollable content, RTL [S54].

Composition:
```text
Dialog
├── DialogTrigger
└── DialogContent
    ├── DialogHeader
    │   ├── DialogTitle
    │   └── DialogDescription
    └── DialogFooter
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-dialog-overlay` (source rule) | `duration-100` → `100ms` | Tailwind class / CSS value | S11, S17 |
| `.cn-dialog-content` (source rule) | `max-w-[calc(100%-2rem)]` → `calc(100%-2rem)`; `gap-4` → `1rem`; `rounded-xl` → `0.875rem`; `p-4` → `1rem`; `text-sm` → `0.875rem`; `duration-100` → `100ms`; `sm:max-w-sm` → `24rem` [sm (>= 40rem)] | Tailwind class / CSS value | S11, S17 |
| `.cn-dialog-close` (source rule) | `top-2` → `0.5rem`; `right-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-dialog-header` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-dialog-footer` (source rule) | `rounded-b-xl` → `0.875rem`; `p-4` → `1rem`; `-mx-4` → `-1rem`; `-mb-4` → `-1rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-dialog-title` (source rule) | `text-base` → `1rem`; `leading-none` → `1`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-dialog-description` (source rule) | `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`dialog.tsx`) | `z-50` → `50` | Tailwind class / CSS value | S122, S17 |
| Inline TSX classes (`dialog.tsx`) | `w-full` → `100%`; `z-50` → `50`; `top-1/2` → `50%`; `left-1/2` → `50%`; `-translate-x-1/2` → `-50%`; `-translate-y-1/2` → `-50%` | Tailwind class / CSS value | S122, S17 |
| Inline TSX classes (`dialog.tsx`) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S122, S17 |

## States
- Overlay/content open and close states use `data-open` / `data-closed` with `fade-in-0` / `fade-out-0` and `zoom-in-95` / `zoom-out-95` over `duration-100` [S11].
- `.cn-dialog-overlay` — `data-open:animate-in`; `data-closed:animate-out`; `data-closed:fade-out-0`; `data-open:fade-in-0` [S11]
- `.cn-dialog-content` — `data-open:animate-in`; `data-closed:animate-out`; `data-closed:fade-out-0`; `data-open:fade-in-0`; `data-closed:zoom-out-95`; `data-open:zoom-in-95` [S11]
- `.cn-dialog-description` — `*:[a]:hover:text-foreground` [S11]

## Behavior
- Focus moves inside the dialog when it opens; Tab and Shift+Tab loop within; Esc requests close [S208].
- Closing returns focus where it started; content renders in a portal above the page and background content is inert [S208].
- Base UI guidance: always offer a visible close button in the corner; do not rely only on Esc or the backdrop [S208].
- Controlled via `open` / `onOpenChange` or uncontrolled [S208].
- `DialogContent` sets no max height or scrolling. For long content, put the body in its own scroll region (docs example: `max-h-[50vh] overflow-y-auto`) so the header or footer stays in view [S54].

## Platform notes
- Uses Base UI Dialog (`@base-ui/react/dialog`); portal container must exist on the client (Base UI SSR note) [S122, S208].

## Sources
- [S54] Dialog docs — https://ui.shadcn.com/docs/components/base/dialog (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/dialog.md`)
- [S122] Dialog registry source (`apps/v4/registry/bases/base/ui/dialog.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/dialog.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S208] Base UI Dialog — https://base-ui.com/react/components/dialog (checked 2026-12-22; fetched as `https://base-ui.com/react/components/dialog.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
