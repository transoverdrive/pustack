# Code Block

**Read first for usage:** [shadcn docs](../docs/shadcn/code-block.mdx). This file adds selection notes, values, and corrections.

Displays code, terminal output and diffs with an optional header, line numbers and a copy button. [S47]

## Use / avoid
- Use to display code, terminal output, logs, and diffs with an optional header, line numbers, wrapping, and a copy button [S47].
- Use `size="sm"` for tool and Trace output (tighter padding and `text-xs`); use `variant="destructive"` for errors and failed output [S47].
- Use `CodeBlockLine` with variants `added`, `removed`, or `highlighted` for diff/highlight rows [S47].
- Code always reads left to right; only the header follows page direction [S47].
- Syntax highlighting is optional and lives in a separate hook (`use-highlighted-code`), so plain output stays small [S47].

## Variants
- **variant:** `default`, `destructive` (default `default`) [S47].
- **size:** `default`, `sm` (default `default`) [S47].
- **CodeBlockLine variant:** `default`, `added`, `removed`, `highlighted` (default `default`) [S47].
- **CodeBlockContent props:** `wrap` (default `false`), `lineNumbers` (default `false`), `startLine` (default `1`), `tabIndex` (default `0`) [S47].
- **CodeBlockCopyButton:** requires `value`; renders a copy button [S47].

Composition:
```text
CodeBlock
├── CodeBlockHeader
│   ├── CodeBlockTitle
│   └── CodeBlockActions
│       └── CodeBlockCopyButton
├── CodeBlockActions (floating, no header; hidden until hover/focus, always shown on touch)
├── CodeBlockContent
│   └── CodeBlockLine
└── CodeBlockFooter
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-code-block` (source rule) | `rounded-lg` → `0.625rem`; `text-sm` → `0.875rem`; `data-[size=sm]:text-xs` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-code-block-header` (source rule) | `gap-2` → `0.5rem`; `px-3` → `0.75rem`; `pt-3` → `0.75rem`; `group-data-[size=sm]/code-block:px-2.5` → `0.625rem`; `group-data-[size=sm]/code-block:pt-2.5` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-code-block-footer` (source rule) | `gap-2` → `0.5rem`; `px-3` → `0.75rem`; `pb-3` → `0.75rem`; `group-data-[size=sm]/code-block:px-2.5` → `0.625rem`; `group-data-[size=sm]/code-block:pb-2.5` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-code-block-title` (source rule) | `text-sm` → `0.875rem`; `font-medium` → `500`; `group-data-[size=sm]/code-block:text-xs` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-code-block-actions` (source rule) | `gap-1` → `0.25rem`; `-my-1` → `-0.25rem`; `[[data-slot=code-block]>&]:top-2` → `0.5rem`; `group-data-[size=sm]/code-block:[[data-slot=code-block]>&]:top-1.5` → `0.375rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-code-block-content` (source rule) | `px-3` → `0.75rem`; `py-3` → `0.75rem`; `leading-relaxed` → `1.625`; `group-data-[size=sm]/code-block:px-2.5` → `0.625rem`; `group-data-[size=sm]/code-block:py-2.5` → `0.625rem`; `group-data-[size=sm]/code-block:group-has-data-[slot=code-block-header]/code-block:pt-1.5` → `0.375rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-code-block-line` (source rule) | `px-3` → `0.75rem`; `-mx-3` → `-0.75rem`; `before:min-w-6` → `1.5rem`; `group-data-[size=sm]/code-block:px-2.5` → `0.625rem`; `group-data-[size=sm]/code-block:-mx-2.5` → `-0.625rem`; `in-data-numbered:gap-x-3` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`code-block.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S117, S17 |
| Inline TSX classes (`code-block.tsx`) | `[[data-slot=code-block]>&]:z-10` → `10` | Tailwind class / CSS value | S117, S17 |
| Inline TSX classes (`code-block.tsx`) | `in-data-numbered:grid-cols-[auto_1fr]` → `auto 1fr` | Tailwind class / CSS value | S117, S17 |

## States
- `.cn-code-block-content` — `group-has-data-[slot=code-block-header]/code-block:pt-2`; `group-has-data-[slot=code-block-footer]/code-block:pb-2`; `group-data-[size=sm]/code-block:group-has-data-[slot=code-block-header]/code-block:pt-1.5` [S11]
- `.cn-code-block` — when content is `focus-visible`: 3px ring on the block (`has-[>[data-slot=code-block-content]:focus-visible]:ring-3`; `ring-ring/50`; default variant `border-ring`) [S11]

## Behavior
- `CodeBlockContent` takes a string or a list of `CodeBlockLine`; use lines when line variants or highlighted tokens are needed [S47].
- Blocks have no height cap by default; add `max-h-*` on `CodeBlockContent` to cap and scroll (add `scroll-fade-y` for a vertical fade when lines do not wrap); `lineNumbers` numbers lines from `startLine` [S47].
- Streaming tokenization lives in the separate `use-highlighted-code` hook [S47].

## Platform notes
- Syntax highlighting depends on `shiki` (docs installation); plain blocks render without it [S47].

## Sources
- [S47] Code Block docs — https://ui.shadcn.com/docs/components/base/code-block (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/code-block.md`)
- [S117] Code Block registry source (`apps/v4/registry/bases/base/ui/code-block.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/code-block.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
