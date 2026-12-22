# Accordion

**Read first for usage:** [shadcn docs](../docs/shadcn/accordion.mdx), [Base UI accordion](../docs/base-ui/accordion.mdx). This file adds selection notes, values, and corrections.

A vertically stacked set of interactive headings that each reveal a section of content. [S31]

## Use / avoid
- Use for a vertically stacked set of interactive headings that each reveal a section of content [S31].
- Use `multiple` when more than one item may be open at a time; use `disabled` on `AccordionItem` to disable an item [S31].
- Wrap the accordion in `Card` for a card treatment [S31].
- No explicit avoid rules on the shadcn docs page; follow the Base UI Accordion guidance that applies [S31, S201].

## Variants
- Single vs multiple open items: default closes others; `multiple` keeps several open [S31].
- Item state: enabled / disabled (`disabled` on `AccordionItem`) [S31].
- Items have dividers by default (`not-last:border-b`); docs extras: an outer border on Accordion, or wrap in Card [S31].

Composition:
```text
Accordion
├── AccordionItem
│   ├── AccordionTrigger
│   └── AccordionContent
└── AccordionItem
    ├── AccordionTrigger
    └── AccordionContent
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-accordion-trigger` (source rule) | `rounded-lg` → `0.625rem`; `py-2.5` → `0.625rem`; `text-sm` → `0.875rem`; `font-medium` → `500`; chevron: `**:data-[slot=accordion-trigger-icon]:size-4` → `1rem`, `**:data-[slot=accordion-trigger-icon]:text-muted-foreground`, `**:data-[slot=accordion-trigger-icon]:ml-auto` (pushed to the right) | Tailwind class / CSS value | S11, S17 |
| `.cn-accordion-content` (source rule) | `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-accordion-content-inner` (source rule) | `pb-2.5` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`accordion.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S101, S17 |
| Inline TSX classes (`accordion.tsx`) | `h-(--accordion-panel-height)` → `var(--accordion-panel-height)`; `[&_p:not(:last-child)]:mb-4` → `1rem` | Tailwind class / CSS value | S101, S17 |

## States
- `.cn-accordion-trigger` — `focus-visible:ring-ring/50`; `focus-visible:border-ring`; `focus-visible:after:border-ring`; `hover:underline`; `focus-visible:ring-3` [S11]
- `.cn-accordion-content` — `data-open:animate-accordion-down`; `data-closed:animate-accordion-up` [S11]
- Inline TSX state classes — `aria-disabled:pointer-events-none`; `aria-disabled:opacity-50`; `data-ending-style:h-0`; `data-starting-style:h-0`; `[&_a]:hover:text-foreground` [S101]

## Behavior
- Trigger toggles its panel and exposes the expanded state; the chevron swaps between down (collapsed) and up (expanded) using `group-aria-expanded` [S101].
- Panels animate height between `0` and `--accordion-panel-height` via `data-starting-style` / `data-ending-style`; keyframes `accordion-down` / `accordion-up` come from `shadcn/tailwind.css` [S11, S12].

## Platform notes
- Uses Base UI Accordion (`@base-ui/react/accordion`); keyboard focus/activation is delegated to the primitive [S101].

## Sources
- [S31] Accordion docs — https://ui.shadcn.com/docs/components/base/accordion (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/accordion.md`)
- [S101] Accordion registry source (`apps/v4/registry/bases/base/ui/accordion.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/accordion.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- [S201] Base UI Accordion — https://base-ui.com/react/components/accordion (checked 2026-12-22; fetched as `https://base-ui.com/react/components/accordion.md`)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
- [S12] shadcn tailwind.css (custom variants, utilities, keyframes) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/packages/shadcn/src/tailwind.css (checked 2026-12-22)
