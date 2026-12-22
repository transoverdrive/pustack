# Trace

**Read first for usage:** [shadcn docs](../docs/shadcn/trace.mdx). This file adds selection notes, values, and corrections.

The building block for reasoning, tool calls, sources and more. [S95]

## Use / avoid
- Use for the steps an agent takes (calling a tool, running a subagent, editing a file); use `Message` for its reply and `Marker` for notes/dividers between turns [S95].
- Use `TraceLine` for a single step; wrap it in an anchor for links (new tab: arrow-up-right icon + sr-only "(opens in a new tab)"), or in a Dialog/Sheet trigger for detail; use `TraceCollapsible` for expandable detail [S95].
- Rows start closed; use `defaultOpen` or `open`/`onOpenChange` to open them (`open ?? running` keeps a streaming row open) [S95].
- `TraceIcon` is decorative (`aria-hidden`); provide accessible text/labels for meaning [S163].

## Variants
- **TraceLine status:** `running`, `error`, `pending` (optional) [S95, S163].
- **row behavior:** plain `TraceLine` for no detail; `TraceCollapsible` supports `defaultOpen` (`false`), controlled `open` / `onOpenChange`, and `keepMounted` (`false`) [S95].

Composition:
```text
Trace
└── TraceLine
    ├── TraceIcon
    ├── TraceTitle
    ├── TraceDescription
    └── TraceIcon
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-trace` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-trace-collapsible-trigger` (source rule) | `gap-1` → `0.25rem`; `rounded-md` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-trace-line` (source rule) | `gap-2` → `0.5rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-trace-icon` (source rule) | `size-4` → `1rem`; `[[data-slot=trace-title]~&]:-ml-1` → `-0.25rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-trace-collapsible-content` (source rule) | `duration-200` → `200ms` | Tailwind class / CSS value | S11, S17 |
| `.cn-trace-collapsible-content-inner` (source rule) | `ml-[calc(--spacing(2)-1px)]` → `calc(calc(var(--spacing) * 2) - 1px)` = `calc(0.5rem - 1px)`; `leading-relaxed` → `1.625`; `mt-2` → `0.5rem`; `mb-1` → `0.25rem`; `pr-1` → `0.25rem`; `pl-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`trace.tsx`) | `w-full` → `100%`; `*:has-[>[data-slot=trace-line]]:max-w-full` → `100%` | Tailwind class / CSS value | S163, S17 |
| Inline TSX classes (`trace.tsx`) | `max-w-full` → `100%` | Tailwind class / CSS value | S163, S17 |
| Inline TSX classes (`trace.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S163, S17 |
| Inline TSX classes (`trace.tsx`) | `h-(--collapsible-panel-height)` → `var(--collapsible-panel-height)` | Tailwind class / CSS value | S163, S17 |

## States
- `.cn-trace` — `*:has-[>[data-slot=trace-line]]:focus-visible:ring-3`; `*:has-[>[data-slot=trace-line]]:focus-visible:ring-ring/50` [S11]
- `.cn-trace-collapsible-trigger` — `focus-visible:ring-3`; `focus-visible:ring-ring/50` [S11]
- Inline TSX state classes — `hover:text-foreground`; `data-ending-style:h-0`; `data-starting-style:h-0` [S163]

## Behavior
- `TraceLine` renders a `span` with `data-status`; running shimmers the title, error uses destructive color, pending is 60% opacity; title has `motion-reduce:shimmer-none` [S163].
- `TraceCollapsibleTrigger` wraps line content with a chevron that rotates 90° when expanded; content animates height and has `duration-200` [S163, S11].

## Platform notes
- Plain React component composed with `Collapsible`; no external primitive [S163].

## Sources
- [S95] Trace docs — https://ui.shadcn.com/docs/components/base/trace (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/trace.md`)
- [S163] Trace registry source (`apps/v4/registry/bases/base/ui/trace.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/trace.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
