# Collapsible

**Read first for usage:** [shadcn docs](../docs/shadcn/collapsible.mdx), [Base UI collapsible](../docs/base-ui/collapsible.mdx). This file adds selection notes, values, and corrections.

An interactive component which expands/collapses a panel. [S48]

## Use / avoid
- Use for an interactive component that expands/collapses a panel [S48].
- Use `open` and `onOpenChange` for controlled state; use a trigger button to reveal additional settings, and nested collapsibles for a file tree [S48].
- No explicit avoid rules on the shadcn docs page [S48].

## Variants
- **parts:** `Collapsible`, `CollapsibleTrigger`, `CollapsibleContent` [S48].
- **state:** open / closed (controlled via `open` / `onOpenChange`) [S48].

Composition:
```text
Collapsible
├── CollapsibleTrigger
└── CollapsibleContent
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Size and layout | No component-specific sizing classes in registry source; layout comes from consumer classes | — | S118 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S118].

## Behavior
- Base UI Collapsible primitive manages open state and button semantics; trigger toggles the panel [S118, S205].

## Platform notes
- Uses Base UI Collapsible (`@base-ui/react/collapsible`); no component-specific CSS classes in style-nova.css [S118, S205].

## Sources
- [S48] Collapsible docs — https://ui.shadcn.com/docs/components/base/collapsible (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/collapsible.md`)
- [S118] Collapsible registry source (`apps/v4/registry/bases/base/ui/collapsible.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/collapsible.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S205] Base UI Collapsible — https://base-ui.com/react/components/collapsible (checked 2026-12-22; fetched as `https://base-ui.com/react/components/collapsible.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
