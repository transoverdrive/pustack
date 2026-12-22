# Typography

**Read first for usage:** [shadcn docs](../docs/shadcn/typography.mdx). This file adds selection notes, values, and corrections.

Styles for headings, paragraphs, lists, etc. [S96]

## Use / avoid
- Use the docs page as a reference for styling headings, paragraphs, lists, tables, and inline code with utility classes [S96].
- Docs explicitly state: "We do not ship any typography styles by default." [S96].
- Do not assume a built-in typography scale or `Typography` component; choose utility classes per use [S96].

## Variants
- **example styles:** h1–h4, p, blockquote, table, list, inline code, Lead, Large, Small, Muted [S96].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| h1 example | `scroll-m-20`; `text-4xl` → `2.25rem`; `font-extrabold` → `800`; `tracking-tight` → `-0.025em` | Tailwind class / CSS value | S96, S17 |
| h2 example | `scroll-m-20`; `text-3xl` → `1.875rem`; `font-semibold` → `600`; `tracking-tight` → `-0.025em`; `border-b`; `pb-2` → `0.5rem` | Tailwind class / CSS value | S96, S17 |
| h3 example | `text-2xl` → `1.5rem`; `font-semibold` → `600`; `tracking-tight` → `-0.025em` | Tailwind class / CSS value | S96, S17 |
| h4 example | `text-xl` → `1.25rem`; `font-semibold` → `600`; `tracking-tight` → `-0.025em` | Tailwind class / CSS value | S96, S17 |
| paragraph example | `leading-7` → `1.75rem`; `[&:not(:first-child)]:mt-6` → `1.5rem` | Tailwind class / CSS value | S96, S17 |
| blockquote example | `mt-6` → `1.5rem`; `border-l-2` → `2px`; `pl-6` → `1.5rem`; `italic` | Tailwind class / CSS value | S96, S17 |
| list example | `my-6` → `1.5rem`; `ml-6` → `1.5rem`; `[&>li]:mt-2` → `0.5rem` | Tailwind class / CSS value | S96, S17 |
| inline code example | `rounded` → `0.25rem`; `px-[0.3rem]` → `0.3rem`; `py-[0.2rem]` → `0.2rem`; `text-sm` → `0.875rem`; `font-semibold` → `600` | Tailwind class / CSS value | S96, S17 |
| Lead / Large / Small / Muted | `Lead`: `text-xl` → `1.25rem`, `text-muted-foreground`; `Large`: `text-lg` → `1.125rem`, `font-semibold` → `600`; `Small`: `text-sm` → `0.875rem`, `leading-none` → `1`, `font-medium` → `500`; `Muted`: `text-sm` → `0.875rem`, `text-muted-foreground` | Tailwind class / CSS value | S96, S17 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S96].

## Behavior
- Typography is a documentation page, not a registry component; no `typography.tsx` source exists [S96].

## Platform notes
- Pure Tailwind utility examples; no runtime code [S96].

## Sources
- [S96] Typography docs — https://ui.shadcn.com/docs/components/base/typography (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/typography.md`)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
