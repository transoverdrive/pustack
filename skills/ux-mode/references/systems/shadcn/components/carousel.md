# Carousel

**Read first for usage:** [shadcn docs](../docs/shadcn/carousel.mdx). This file adds selection notes, values, and corrections.

A carousel with motion and swipe built using Embla. [S44]

## Use / avoid
- Use for a carousel with motion and swipe built using Embla Carousel [S44].
- Use `basis` on `CarouselItem` to size items; use `pl-[VALUE]` on items and negative `-ml-[VALUE]` on content for spacing [S44].
- Use `orientation` for vertical/horizontal, `opts` for Embla options, `plugins` for plugins, and `setApi` to access the Embla API/events [S44].
- For RTL, set `direction: "rtl"` in `opts` to match `dir`; docs suggest rotating nav buttons with `rtl:rotate-180` [S44].

## Variants
- **orientation:** `horizontal` (default), `vertical` [S44, S114].
- **parts:** `Carousel`, `CarouselContent`, `CarouselItem`, `CarouselPrevious`, `CarouselNext` [S44].
- **navigation-button defaults:** `CarouselPrevious` and `CarouselNext` return a `Button` with `variant="outline"` and `size="icon-sm"` (source defaults); `size-7` → `1.75rem` square, `rounded-full` (overrides Button `icon-sm` radius); see `components/button.md` for Button's resolved `icon-sm` dimensions [S114, S11, S17].

Composition:
```text
Carousel
├── CarouselContent
│   ├── CarouselItem
│   └── CarouselItem
├── CarouselPrevious
└── CarouselNext
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-carousel-previous` (source rule) | `rounded-full` → `calc(infinity * 1px)` | Tailwind class / CSS value | S11, S17 |
| `.cn-carousel-next` (source rule) | `rounded-full` → `calc(infinity * 1px)` | Tailwind class / CSS value | S11, S17 |
| Navigation buttons (source defaults) | Button `variant="outline"`, `size="icon-sm"` → `size-7` → `1.75rem` square; `rounded-full` (overrides Button `icon-sm` radius); resolved in `components/button.md` | Tailwind class / source default | S114, S11, S17 |
| Inline TSX classes (`carousel.tsx`) | `-ml-4` → `-1rem` | Tailwind class / CSS value | S114, S17 |
| Inline TSX classes (`carousel.tsx`) | `-mt-4` → `-1rem` | Tailwind class / CSS value | S114, S17 |
| Inline TSX classes (`carousel.tsx`) | `pl-4` → `1rem` | Tailwind class / CSS value | S114, S17 |
| Inline TSX classes (`carousel.tsx`) | `pt-4` → `1rem` | Tailwind class / CSS value | S114, S17 |
| Inline TSX classes (`carousel.tsx`) | `-left-12` → `-3rem` | Tailwind class / CSS value | S114, S17 |
| Inline TSX classes (`carousel.tsx`) | `-top-12` → `-3rem`; `left-1/2` → `50%`; `-translate-x-1/2` → `-50%` | Tailwind class / CSS value | S114, S17 |
| Inline TSX classes (`carousel.tsx`) | `-right-12` → `-3rem` | Tailwind class / CSS value | S114, S17 |
| Inline TSX classes (`carousel.tsx`) | `-bottom-12` → `-3rem`; `left-1/2` → `50%`; `-translate-x-1/2` → `-50%` | Tailwind class / CSS value | S114, S17 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S114].

## Behavior
- Uses `embla-carousel-react`; `Carousel` handles `ArrowLeft` / `ArrowRight` keydown to scroll previous/next [S114].
- Previous/next buttons are disabled based on Embla `canScrollPrev` / `canScrollNext` [S114].
- Item defaults to `basis-full`; spacing uses `-ml-4`/`pl-4` horizontally and `-mt-4`/`pt-4` vertically; previous/next buttons default to Button `variant="outline"`, `size="icon-sm"` and use `rounded-full` [S114, S11].

## Platform notes
- Depends on `embla-carousel-react` (docs install) [S44, S114].

## Sources
- [S44] Carousel docs — https://ui.shadcn.com/docs/components/base/carousel (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/carousel.md`)
- [S114] Carousel registry source (`apps/v4/registry/bases/base/ui/carousel.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/carousel.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
