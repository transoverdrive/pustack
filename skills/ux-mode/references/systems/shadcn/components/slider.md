# Slider

**Read first for usage:** [shadcn docs](../docs/shadcn/slider.mdx), [Base UI slider](../docs/base-ui/slider.mdx). This file adds selection notes, values, and corrections.

An input where the user selects a value from within a given range. [S85]

## Use / avoid
- Use as an input where the user selects a value from within a given range [S85].
- Use an array with two values for a range slider or multiple values for multiple thumbs; use `orientation="vertical"` for a vertical slider and `disabled` to disable [S85].
- Every thumb needs an accessible name [S221]. The shadcn `Slider` renders its thumbs itself, and `aria-label` on `Slider` does not reach them: set `aria-labelledby` on `Slider` to the `id` of a visible label (a visually hidden one if the design shows none). For a range, where both thumbs would get the same name, edit `slider.tsx` to pass `getAriaLabel` to each `Thumb` [S153, S221].
- Pass the value as an array even for one thumb (`defaultValue={[33]}`); for a plain number the shadcn `Slider` renders two thumbs [S85, S153].

## Variants
- **range:** array with one value, two values (range), or more (multiple thumbs) [S85].
- **orientation:** horizontal (default), vertical (`orientation="vertical"`, `data-vertical:min-h-40`) [S85, S11].
- **source defaults:** `min = 0`, `max = 100`, `thumbAlignment="edge"` [S153].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-slider` (source rule) | `data-vertical:min-h-40` → `10rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-slider-track` (source rule) | `rounded-full` → `calc(infinity * 1px)`; `data-horizontal:h-1` → `0.25rem`; `data-horizontal:w-full` → `100%`; `data-vertical:h-full` → `100%`; `data-vertical:w-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-slider-thumb` (source rule) | `size-3` → `0.75rem`; `rounded-full` → `calc(infinity * 1px)` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`slider.tsx`) | `data-horizontal:w-full` → `100%`; `data-vertical:h-full` → `100%` | Tailwind class / CSS value | S153, S17 |
| Inline TSX classes (`slider.tsx`) | `w-full` → `100%`; `data-vertical:h-full` → `100%`; `data-vertical:w-auto` → `auto` | Tailwind class / CSS value | S153, S17 |
| Inline TSX classes (`slider.tsx`) | `data-horizontal:h-full` → `100%`; `data-vertical:w-full` → `100%` | Tailwind class / CSS value | S153, S17 |

## States
- `.cn-slider-thumb` — `hover:ring-3`; `focus-visible:ring-3`; `focus-visible:outline-hidden`; `active:ring-3` [S11]
- Inline TSX state classes — `data-disabled:opacity-50`; `disabled:pointer-events-none`; `disabled:opacity-50` [S153]

## Behavior
- Base UI Slider primitive handles drag and keyboard; track is `h-1` (`0.25rem`) horizontal / `w-1` vertical, `rounded-full`; thumb is `size-3` (`0.75rem`) with a larger invisible hit area (`after:-inset-2`) [S11, S153].
- Thumb shows `ring-3` on hover, focus-visible, and active; vertical slider has `min-h-40` (`10rem`) [S11].

## Platform notes
- Uses Base UI Slider (`@base-ui/react/slider`) [S153].

## Sources
- [S85] Slider docs — https://ui.shadcn.com/docs/components/base/slider (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/slider.md`)
- [S153] Slider registry source (`apps/v4/registry/bases/base/ui/slider.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/slider.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S221] Base UI Slider — https://base-ui.com/react/components/slider (checked 2026-12-22; fetched as `https://base-ui.com/react/components/slider.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
