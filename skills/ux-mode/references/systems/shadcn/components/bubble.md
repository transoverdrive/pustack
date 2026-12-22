# Bubble

**Read first for usage:** [shadcn docs](../docs/shadcn/bubble.mdx). This file adds selection notes, values, and corrections.

Displays conversational content in a message bubble. Supports variants, alignment, grouping, reactions, and collapsible content. [S39]

## Use / avoid
- Use for chat text, short structured output, quoted replies, suggestions, and reactions [S39].
- Use `BubbleGroup` to group consecutive bubbles from the same sender; set `align` on `Bubble` itself; inside `Message`, set `align` on `Message` (S39).
- For full-featured chat rows (avatars, names, timestamps, actions), place `Bubble` inside `Message`; use `BubbleReactions` for reactions/quick actions [S39].
- Do not put avatar/name/timestamp/message-level actions in `Bubble`; use `Message` for those [S39].
- Emoji-only reactions: `role="img"` + `aria-label` on the row; interactive: buttons, icon-only ones with `aria-label`. Never signal tone by color alone [S39].

## Variants
- **variant:** `default`, `secondary`, `muted`, `tinted`, `outline`, `ghost`, `destructive` (default `default`) [S39].
- **align:** `start`, `end` (default `start`) [S39].
- **BubbleReactions:** `side` `top` / `bottom` (default `bottom`), `align` `start` / `end` (default `end`) [S39].

Composition:
```text
Bubble
├── BubbleContent
└── BubbleReactions
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Bubble max width | `max-w-[80%]` → `80%`; ghost variant: full width (`max-w-full` → `100%`), `*:data-[slot=bubble-content]:bg-transparent`, `*:data-[slot=bubble-content]:rounded-none`, `*:data-[slot=bubble-content]:p-0` → `0`, `border-none` | Tailwind class / CSS value | S11, S17 |
| `.cn-bubble` (source rule) | `max-w-[80%]` → `80%`; `gap-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-bubble-content` (source rule) | `rounded-xl` → `0.875rem`; `px-3` → `0.75rem`; `py-2` → `0.5rem`; `text-sm` → `0.875rem`; `leading-relaxed` → `1.625` | Tailwind class / CSS value | S11, S17 |
| `.cn-bubble-reactions` (source rule) | `rounded-full` → `calc(infinity * 1px)`; `gap-1` → `0.25rem`; `px-1.5` → `0.375rem`; `py-0.5` → `0.125rem`; `text-sm` → `0.875rem`; `has-[button]:p-0` → `0` | Tailwind class / CSS value | S11, S17 |
| `.cn-bubble-reactions-side-top` (source rule) | `-translate-y-3/4` → `-75%` | Tailwind class / CSS value | S11, S17 |
| `.cn-bubble-reactions-side-bottom` (source rule) | `translate-y-3/4` → `75%` | Tailwind class / CSS value | S11, S17 |
| `.cn-bubble-reactions-align-start` (source rule) | `left-3` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-bubble-reactions-align-end` (source rule) | `right-3` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-bubble-group` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`bubble.tsx`) | `max-w-full` → `100%` | Tailwind class / CSS value | S109, S17 |
| Inline TSX classes (`bubble.tsx`) | `z-10` → `10` | Tailwind class / CSS value | S109, S17 |

## States
- `.cn-bubble` — `data-[variant=ghost]:max-w-full`; `*:data-[slot=bubble-content]:rounded-none`; `*:data-[slot=bubble-content]:bg-transparent`; `*:data-[slot=bubble-content]:p-0`; `border-none` [S11]
- `.cn-bubble-content` — `[button,a]:focus-visible:border-ring`; `[button,a]:focus-visible:ring-3`; `[button,a]:focus-visible:ring-ring/50` [S11]

## Behavior
- `BubbleContent` can render as a button or link via `render`; focus-visible ring/border styling is applied to interactive content [S39, S11].
- `BubbleReactions` overlaps the bubble edge (`top-0 -translate-y-3/4` or `bottom-0 translate-y-3/4`) and does not reserve space: leave extra vertical space between rows [S39, S11].
- Long bubble content can be composed with `Collapsible` for show more / show less [S39].

## Platform notes
- Plain React component built with Base UI `useRender`; no Base UI bubble primitive [S109].

## Sources
- [S39] Bubble docs — https://ui.shadcn.com/docs/components/base/bubble (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/bubble.md`)
- [S109] Bubble registry source (`apps/v4/registry/bases/base/ui/bubble.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/bubble.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
