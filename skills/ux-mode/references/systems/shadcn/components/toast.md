# Toast

**Read first for usage:** [shadcn docs](../docs/shadcn/toast.mdx), [Base UI toast](../docs/base-ui/toast.mdx). This file adds selection notes, values, and corrections.

A succinct message that is displayed temporarily. [S91]

## Use / avoid
- Use for a succinct message displayed temporarily [S91].
- Use `toast.add({ title, description, actionProps })` to show a toast, and `toast.promise` to update one toast as an async task progresses; docs show types, action, and promise examples [S91].
- Mount `Toaster` once to render the provider, portal, and viewport [S159].
- No explicit avoid rules on the shadcn docs page [S91].

## Variants
- **types:** `success`, `info`, `warning`, `error`, `loading` (set with the `type` option; each shows its status icon) [S159].
- **parts:** `Toaster`, `ToastProvider`, `ToastPortal`, `ToastViewport`, `Toast`, `ToastContent`, `ToastTitle`, `ToastDescription`, `ToastAction`, `ToastClose` [S159].
- **Action / Close:** action renders `Button` variant `outline` size `sm`; close renders `Button` variant `ghost` size `icon-sm` with `aria-label="Close toast"` [S159].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Viewport | `fixed inset-x-4 bottom-4` → `1rem` from inline and bottom edges; `z-50` → `50`; `max-w-sm` → `24rem`; `sm:right-4 sm:left-auto sm:w-full` at ≥ `40rem` | Tailwind class / CSS value | S159, S17 |
| Toast surface (`.cn-toast`) | `rounded-2xl` → `1.125rem`; border; `bg-popover`; `shadow-lg` | Tailwind class / CSS value | S11, S17 |
| Content layout | `p-4` → `1rem`; `gap-3` → `0.75rem`; title `text-sm` → `0.875rem`; description `text-sm` → `0.875rem`; icons `size-4` → `1rem` | Tailwind class / CSS value | S159, S17 |
| Stack + motion | `--gap: 0.75rem`; `--peek: 0.75rem`; scale step `0.1`; transition entries: transform `500ms cubic-bezier(0.22,1,0.36,1)`, opacity `500ms` (no easing specified), height `150ms`; content opacity `250ms cubic-bezier(0.22,1,0.36,1)` | source values | S159 |
| Base UI defaults | `limit` = `3`; `timeout` = `5000` ms | Base UI default | S224 |
| `.cn-toast` (source rule) | `rounded-2xl` → `1.125rem` | Tailwind class / CSS value | S11, S17 |

## States
- Inline TSX state classes — `focus-visible:border-ring`; `focus-visible:ring-[3px]`; `focus-visible:ring-ring/50`; `data-expanded:h-(--toast-height)`; `data-expanded:[transform:translateX(var(--toast-swipe-movement-x))_translateY(var(--offset-y))]`; `data-starting-style:[transform:translateY(150%)]`; `data-ending-style:data-[swipe-direction=down]:[transform:translateY(calc(var(--toast-swipe-movement-y)+150%))]`; `data-ending-style:data-[swipe-direction=left]:[transform:translateX(calc(var(--toast-swipe-movement-x)-150%))_translateY(var(--offset-y))]`; `data-ending-style:data-[swipe-direction=right]:[transform:translateX(calc(var(--toast-swipe-movement-x)+150%))_translateY(var(--offset-y))]`; `data-ending-style:data-[swipe-direction=up]:[transform:translateY(calc(var(--toast-swipe-movement-y)-150%))]`; `data-expanded:data-ending-style:data-[swipe-direction=down]:[transform:translateY(calc(var(--toast-swipe-movement-y)+150%))]`; `data-expanded:data-ending-style:data-[swipe-direction=left]:[transform:translateX(calc(var(--toast-swipe-movement-x)-150%))_translateY(var(--offset-y))]` [S159]

## Behavior
- Built on Base UI Toast; Base UI defaults: `limit` `3`, `timeout` `5000` ms (`0` prevents auto-dismiss; `loading` toasts do not auto-dismiss); `priority` `low` (default) is announced politely, `high` urgently [S224].
- Stacked toasts use `--gap: 0.75rem`, `--peek: 0.75rem`, scale step `0.1`, and z-index `calc(1000-var(--toast-index))`; the root transition shorthand lists transform `500ms cubic-bezier(0.22,1,0.36,1)`, opacity `500ms` (no easing specified), and height `150ms` separately; content opacity is `250ms cubic-bezier(0.22,1,0.36,1)` [S159].
- Base UI: `F6` jumps into the toast viewport landmark region to navigate toasts with keyboard focus; add `data-base-ui-swipe-ignore` to an element inside a toast to stop swipes on it from dismissing the toast (interactive elements are handled automatically) [S224].
- Viewport is fixed `inset-x-4 bottom-4` (`1rem`), centered, `max-w-sm` (`24rem`); at `sm` aligns right with `w-full`; toast surface is `rounded-2xl` (`1.125rem`) with `border bg-popover text-popover-foreground shadow-lg`; content is `p-4` (`1rem`), `gap-3` (`0.75rem`) [S159, S11].

## Platform notes
- Uses Base UI Toast (`@base-ui/react/toast`); the `sonner` component still exists in the base registry but is not in the current Components index; this set covers the documented `Toast` [S159, S9].

## Sources
- [S91] Toast docs — https://ui.shadcn.com/docs/components/base/toast (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/toast.md`)
- [S159] Toast registry source (`apps/v4/registry/bases/base/ui/toast.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/toast.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S224] Base UI Toast — https://base-ui.com/react/components/toast (checked 2026-12-22; fetched as `https://base-ui.com/react/components/toast.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
- [S9] Components index — https://ui.shadcn.com/docs/components (checked 2026-12-22)
