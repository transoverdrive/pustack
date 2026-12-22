# Message

**Read first for usage:** [shadcn docs](../docs/shadcn/message.mdx). This file adds selection notes, values, and corrections.

Displays a message in a conversation, with optional avatar, header, footer, and alignment. [S69]

## Use / avoid
- Use to lay out a single message in a conversation: avatar, alignment, header, and footer around the message surface [S69].
- Use `MessageGroup` for consecutive messages from the same sender, `MessageAvatar` for the avatar, `MessageHeader` for sender name, and `MessageFooter` for metadata/actions; give earlier messages an empty `MessageAvatar` so they align with the last one [S69].
- Place `Bubble` in `MessageContent`; for the scroll container, use `MessageScroller` [S69].
- Message is a presentational layout wrapper; accessibility comes from the content placed inside it. Action buttons in `MessageFooter` are usually icon-only, so give each one an `aria-label` [S69].
- For in-progress messages, use `Marker` with `role="status"` so assistive tech announces the update [S69].

## Variants
- **align:** `start` (default), `end` [S69].
- **parts:** `Message`, `MessageGroup`, `MessageAvatar`, `MessageContent`, `MessageHeader`, `MessageFooter` [S69].

Composition:
```text
Message
├── MessageAvatar
└── MessageContent
    ├── MessageHeader
    ├── Bubble
    └── MessageFooter
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-message` (source rule) | `text-sm` → `0.875rem`; `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-message-avatar` (source rule) | `min-w-8` → `2rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-message-content` (source rule) | `gap-2.5` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-message-header` (source rule) | `text-xs` → `0.75rem`; `px-3` → `0.75rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-message-footer` (source rule) | `text-xs` → `0.75rem`; `px-3` → `0.75rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-message-group` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`message.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S137, S17 |
| Inline TSX classes (`message.tsx`) | `rounded-full` → `calc(infinity * 1px)` | Tailwind class / CSS value | S137, S17 |
| Inline TSX classes (`message.tsx`) | `max-w-full` → `100%` | Tailwind class / CSS value | S137, S17 |

## States
- `.cn-message-avatar` — `group-has-data-[slot=message-footer]/message:-translate-y-8` [S11]
- `.cn-message-header` — `group-has-data-[variant=ghost]/message:px-0` [S11]
- `.cn-message-footer` — `group-has-data-[variant=ghost]/message:px-0` [S11]

## Behavior
- `align="end"` reverses the row direction (`flex-row-reverse`) and right-aligns footer content and nested bubble content [S137, S11].
- `MessageAvatar` is `min-w-8` (`2rem`); when a footer exists it shifts up by `2rem` (`-translate-y-8`) [S11].
- Header/footer use `text-xs` (`0.75rem`) with `px-3` (`0.75rem`) by default, dropping horizontal padding when the message has a ghost variant [S11].

## Platform notes
- Plain React layout component; no Base UI primitive [S137].

## Sources
- [S69] Message docs — https://ui.shadcn.com/docs/components/base/message (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/message.md`)
- [S137] Message registry source (`apps/v4/registry/bases/base/ui/message.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/message.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
