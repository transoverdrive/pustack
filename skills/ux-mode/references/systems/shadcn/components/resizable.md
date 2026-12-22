# Resizable

**Read first for usage:** [shadcn docs](../docs/shadcn/resizable.mdx). This file adds selection notes, values, and corrections.

Accessible resizable panel groups and layouts with keyboard support. [S78]

## Use / avoid
- Use for accessible resizable panel groups and layouts with keyboard support [S78].
- Use `orientation="vertical"` for vertical resizing and `withHandle` on `ResizableHandle` to show a visible handle [S78].
- No explicit avoid rules on the shadcn docs page [S78].

## Variants
- **orientation:** `horizontal` or `vertical` (passed to `ResizablePanelGroup`; vertical sets `aria-orientation` and flex column) [S78, S146].
- **handle:** optional visible handle via `withHandle` [S78].

Composition:
```text
ResizablePanelGroup
├── ResizablePanel
├── ResizableHandle
└── ResizablePanel
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-resizable-handle-icon` (source rule) | `h-6` → `1.5rem`; `w-1` → `0.25rem`; `rounded-lg` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`resizable.tsx`) | `h-full` → `100%`; `w-full` → `100%` | Tailwind class / CSS value | S146, S17 |
| Inline TSX classes (`resizable.tsx`) | `w-px` → `1px`; `after:w-1` → `0.25rem`; `aria-[orientation=horizontal]:h-px` → `1px`; `aria-[orientation=horizontal]:w-full` → `100%`; `aria-[orientation=horizontal]:after:h-1` → `0.25rem`; `aria-[orientation=horizontal]:after:w-full` → `100%`; `after:left-1/2` → `50%`; `after:-translate-x-1/2` → `-50%`; `aria-[orientation=horizontal]:after:-translate-y-1/2` → `-50%` | Tailwind class / CSS value | S146, S17 |
| Inline TSX classes (`resizable.tsx`) | `z-10` → `10` | Tailwind class / CSS value | S146, S17 |

## States
- Inline TSX state classes — `aria-[orientation=vertical]:flex-col`; `focus-visible:ring-1`; `focus-visible:ring-ring`; `focus-visible:outline-hidden`; `aria-[orientation=horizontal]:h-px`; `aria-[orientation=horizontal]:w-full`; `aria-[orientation=horizontal]:after:left-0`; `aria-[orientation=horizontal]:after:h-1`; `aria-[orientation=horizontal]:after:w-full`; `aria-[orientation=horizontal]:after:translate-x-0`; `aria-[orientation=horizontal]:after:-translate-y-1/2` [S146]

## Behavior
- Built on `react-resizable-panels`; the shadcn wrapper names stay `ResizablePanelGroup`, `ResizablePanel`, `ResizableHandle`, and source uses primitive `GroupProps` / `SeparatorProps` with `orientation` passed by docs examples [S78, S146].
- Handle is a 1px divider with an enlarged invisible drag region (`after:w-1` / horizontal `after:h-1`) and visible handle icon `h-6 w-1` (`1.5rem` × `0.25rem`) when enabled (rotated 90° on a horizontal handle, i.e. vertical groups: `[&[aria-orientation=horizontal]>div]:rotate-90`) [S146, S11].

## Platform notes
- Depends on `react-resizable-panels` (docs install) [S78, S146].

## Sources
- [S78] Resizable docs — https://ui.shadcn.com/docs/components/base/resizable (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/resizable.md`)
- [S146] Resizable registry source (`apps/v4/registry/bases/base/ui/resizable.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/resizable.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
