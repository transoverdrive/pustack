# Message Scroller

**Read first for usage:** [shadcn docs](../docs/shadcn/message-scroller.mdx). This file adds selection notes, values, and corrections.

A chat scroll container that anchors turns, opens saved transcripts, follows streamed responses, loads history without jumping, and jumps to any message. [S70]

## Use / avoid
- Use as a chat transcript scroll container that anchors turns, opens saved transcripts, follows streamed responses, loads history without jumping, and jumps to any message [S70].
- Place `MessageScroller` inside a height-constrained parent; it fills its parent. Wrap every direct row in `MessageScrollerItem` (message, marker, typing indicator, separator); add `MessageScrollerButton` for jump-to-start/end [S70].
- Auto-scroll should never be the default; move only when the reader asked to move, follow only while they are at the live edge, and stop moving on any interaction signal (scroll, selection, keyboard, link, search) [S70].

## Variants
- **parts:** `MessageScrollerProvider`, `MessageScroller`, `MessageScrollerViewport`, `MessageScrollerContent`, `MessageScrollerItem`, `MessageScrollerButton`; hooks `useMessageScroller`, `useMessageScrollerScrollable`, `useMessageScrollerVisibility` [S70, S138].
- **defaultScrollPosition:** `"start"`, `"end"`, `"last-anchor"`; `"last-anchor"` falls back to `"end"` when no anchor exists or the last anchored turn already fits [S70].
- **MessageScrollerButton:** `direction` `end` (default) / `start`; renders `Button` defaults `variant="secondary"`, `size="icon-sm"`; its classes override the colors: `bg-background`, `border-border`, `text-foreground`, `hover:bg-muted` [S138].
- **Item:** `messageId` for addressable rows; `scrollAnchor` default `false` [S70, S138].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Content gap (`.cn-message-scroller-content`) | `gap-6` → `1.5rem` | Tailwind class / CSS value | S11, S17 |
| Item containment | `[contain-intrinsic-size:auto_10rem]` → `auto 10rem` | Tailwind arbitrary value | S138 |
| Jump button position | `bottom-4` → `1rem`; `top-4` → `1rem`; `inset-s-1/2` → `50%` | Tailwind class / CSS value | S138, S17 |
| Jump button transitions | `duration-200` → `200ms`; hidden `duration-400` → `400ms`; `ease-[cubic-bezier(0.7,0,0.84,0)]`; shown `ease-[cubic-bezier(0.23,1,0.32,1)]` | Tailwind class / CSS value | S138, S17 |
| `.cn-message-scroller-content` (source rule) | `gap-6` → `1.5rem` | Tailwind class / CSS value | S11, S17 |

## States
- Inline TSX state classes — `hover:bg-muted`; `hover:text-foreground` [S138]

## Behavior
- `MessageScrollerProvider` owns scroll state and behavior props (`autoScroll`, `defaultScrollPosition`, `scrollPreviousItemPeek`, `preserveScrollOnPrepend`, scroll commands, visibility tracking) [S70].
- When older rows are prepended, `preserveScrollOnPrepend` (enabled by default) preserves the visible row [S70].
- Accessibility defaults: viewport is `role="region"`, `aria-label="Messages"`, `tabIndex={0}`; content is `role="log"` with `aria-relevant="additions"`; scroll button is inert with `tabIndex={-1}` and `data-active="false"` when inactive [S70].
- Viewport stays hidden while `data-pending-scroll` is present for `"end"` / `"last-anchor"` to avoid a reload flash [S70].

## Platform notes
- Behavior comes from the `@shadcn/react` package (headless primitives + hooks); styled wrappers live in the shadcn registry [S70, S138].

## Sources
- [S70] Message Scroller docs — https://ui.shadcn.com/docs/components/base/message-scroller (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/message-scroller.md`)
- [S138] Message Scroller registry source (`apps/v4/registry/bases/base/ui/message-scroller.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/message-scroller.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
