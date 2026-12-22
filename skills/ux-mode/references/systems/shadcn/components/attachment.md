# Attachment

**Read first for usage:** [shadcn docs](../docs/shadcn/attachment.mdx). This file adds selection notes, values, and corrections.

Displays a file or image attachment with media, metadata, upload state, and actions. [S35]

## Use / avoid
- Use for files and images in chat composers, message threads, and upload lists [S35].
- Use `AttachmentGroup` to lay out multiple attachments in a horizontally scrollable, snapping row with an edge fade [S35].
- Use `AttachmentTrigger` to make the whole card open a link or dialog while `AttachmentAction` buttons stay clickable [S35].
- `AttachmentAction` is usually icon-only, so give each one an `aria-label` describing the action and its target; give `AttachmentTrigger` an `aria-label` because it has no text of its own [S35].
- Do not convey the error state by color alone: keep the failure reason in `AttachmentDescription` [S35].

## Variants
- **state:** `idle`, `uploading`, `processing`, `error`, `done` (default `done`) [S35].
- **size:** `default`, `sm`, `xs` (default `default`) [S35].
- **orientation:** `horizontal`, `vertical` (default `horizontal`) [S35].
- **AttachmentMedia variant:** `icon`, `image` (default `icon`) [S35].
- **AttachmentAction:** renders a `Button`, default variant `ghost`, size `icon-xs`; `AttachmentTrigger` renders a real `<button>` or `render` element [S35, S105].

Composition:
```text
Attachment
├── AttachmentMedia
├── AttachmentContent
│   ├── AttachmentTitle
│   └── AttachmentDescription
├── AttachmentActions
│   └── AttachmentAction
└── AttachmentTrigger
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| AttachmentGroup | `gap-3` → `0.75rem`; `scroll-px-1` → `0.25rem`; `py-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-attachment` (source rule) | `rounded-xl` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-attachment-orientation-horizontal` (source rule) | `min-w-40` → `10rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-attachment-orientation-vertical` (source rule) | `w-24` → `6rem`; `has-data-[slot=attachment-content]:w-30` → `7.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-attachment-size-default` (source rule) | `gap-2` → `0.5rem`; `text-sm` → `0.875rem`; with content: `has-data-[slot=attachment-content]:px-2.5` → `0.625rem`, `has-data-[slot=attachment-content]:py-2` → `0.5rem`; with media: `has-data-[slot=attachment-media]:p-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-attachment-size-sm` (source rule) | `gap-2.5` → `0.625rem`; `text-xs` → `0.75rem`; with content: `has-data-[slot=attachment-content]:px-2` → `0.5rem`, `has-data-[slot=attachment-content]:py-1.5` → `0.375rem`; with media: `has-data-[slot=attachment-media]:p-1.5` → `0.375rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-attachment-size-xs` (source rule) | `gap-1.5` → `0.375rem`; `text-xs` → `0.75rem`; `rounded-lg` → `0.625rem`; with content: `has-data-[slot=attachment-content]:px-1.5` → `0.375rem`, `has-data-[slot=attachment-content]:py-1` → `0.25rem`; with media: `has-data-[slot=attachment-media]:p-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-attachment-media` (source rule) | `w-10` → `2.5rem`; `rounded-lg` → `0.625rem`; `group-data-[size=sm]/attachment:w-8` → `2rem`; `group-data-[size=xs]/attachment:w-7` → `1.75rem`; `group-data-[size=xs]/attachment:[&_svg:not([class*='size-'])]:size-3.5` → `0.875rem`; `group-data-[orientation=vertical]/attachment:w-full` → `100%`; `group-data-[orientation=vertical]/attachment:[&_svg:not([class*='size-'])]:size-6` → `1.5rem` (vertical media icon); `group-data-[size=xs]/attachment:rounded-md` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-attachment-content` (source rule) | `leading-tight` → `1.25`; `group-data-[orientation=vertical]/attachment:px-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-attachment-title` (source rule) | `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-attachment-description` (source rule) | `text-xs` → `0.75rem`; `mt-0.5` → `0.125rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-attachment-actions` (source rule) | `z-20` → `20`; `group-data-[orientation=vertical]/attachment:gap-1` → `0.25rem`; `group-data-[orientation=vertical]/attachment:top-3` → `0.75rem`; `group-data-[orientation=vertical]/attachment:right-3` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-attachment-group` (source rule) | `gap-3` → `0.75rem`; `py-1` → `0.25rem`; `scroll-px-1` → `0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-attachment-trigger` (source rule) | `z-10` → `10` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`attachment.tsx`) | `max-w-full` → `100%` | Tailwind class / CSS value | S105, S17 |
| Inline TSX classes (`attachment.tsx`) | `*:[img]:w-full` → `100%` | Tailwind class / CSS value | S105, S17 |
| Inline TSX classes (`attachment.tsx`) | `z-10` → `10` | Tailwind class / CSS value | S105, S17 |

## States
- `.cn-attachment` — `focus-within:ring-1`; `focus-within:ring-ring/50` [S11]
- Inline TSX state classes — `has-[>a,>button]:hover:bg-muted/50` [S105]

## Behavior
- Upload states drive styling: `uploading` and `processing` shimmer the title, `error` switches to a destructive treatment, `idle` uses a dashed border [S35, S11].
- `AttachmentGroup` scrolls horizontally and snaps; keyboard users reach interactive items by tabbing, or presentational groups take `tabIndex={0}`, `role="group"`, and an `aria-label` [S35].
- `AttachmentTrigger` fills the card behind the actions (`absolute inset-0 z-10`), so trigger and actions remain separately focusable and clickable [S35, S11].

## Platform notes
- Plain React component built from Base UI `use-render` / `merge-props`; no Base UI attachment primitive [S105].

## Sources
- [S35] Attachment docs — https://ui.shadcn.com/docs/components/base/attachment (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/attachment.md`)
- [S105] Attachment registry source (`apps/v4/registry/bases/base/ui/attachment.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/attachment.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
