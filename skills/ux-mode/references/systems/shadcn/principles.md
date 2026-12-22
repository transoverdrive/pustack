# shadcn/ui principles

shadcn/ui has **no design guideline of its own** (no visual style guide, type scale, spacing system, or brand palette beyond its default neutral theme). Its docs state a small set of product/architecture principles and a theming stance; this file records only those statements and what changes design decisions when shadcn/ui is the base system. [S1, S2]

## Core principles (stated in the docs) [S1]

- **Open Code.** shadcn/ui hands you the actual component code; you can edit a component directly instead of overriding styles or wrapping it. The top layer of component code is open for modification, while headless dependencies (for example `@base-ui/react` or `input-otp`) remain updatable dependencies. [S1]
- **Composition.** Every component shares a common, composable interface so components are predictable; if a component does not exist, docs bring it in, make it composable, and adjust its style to fit the system. [S1]
- **Distribution.** A flat-file schema and CLI distribute components across frameworks; the registry schema lets projects publish or generate components. [S1]
- **Beautiful Defaults.** Components ship with carefully chosen default styles meant to look good on their own, fit together consistently, and be easy to customize or extend. [S1]
- **AI-Ready.** Open code and a consistent API are designed for AI tools to read, understand, and generate or improve components. [S1]

**Design consequence:** when a product adopts shadcn/ui, the default path is to own and edit the copied component source and shared `cn-*` classes (style-nova) / Tailwind classes (or theme tokens) rather than treat the components as an immutable package. [S1, S11]

## Theming stance [S2, S3]

- **CSS variables are the recommended theming mechanism.** Components use semantic tokens such as `background`, `foreground`, and `primary`; overriding tokens in CSS changes the look without rewriting component classes (example: `bg-background text-foreground`). [S2]
- **Semantic background/foreground pairs.** The base token controls the surface and the `-foreground` token controls text/icons on it; the `background` suffix is omitted on the surface token (`primary` pairs with `primary-foreground`). [S2]
- **`tailwind.cssVariables` defaults to `true`.** `--no-css-variables` is an installation-time alternative that emits inline Tailwind color utilities instead; it cannot be switched later without deleting and reinstalling components. [S2, S3]
- **Dark mode overrides the same tokens** inside a `.dark` selector; the default theme scaffold includes `@custom-variant dark (&:is(.dark *));`. [S2]
- **Base colors** (`tailwind.baseColor`) select the default token palette generated at init; docs list Neutral, Stone, Zinc, Mauve, Olive, Mist, Taupe. [S2, S3]
- **One radius source.** `--radius` is the base corner radius; smaller and larger radius tokens are derived from it (`radius-sm` = `calc(var(--radius) * 0.6)`, ..., `radius-4xl` = `calc(var(--radius) * 2.6)`), so changing `--radius` updates the scale. [S2]
- **Adding tokens:** define the variable under `:root` and `.dark`, then expose it to Tailwind with `@theme inline` (for example `--color-warning: var(--warning)`). [S2]
- **Without variables:** the CLI can generate inline color utilities (`bg-zinc-950 text-zinc-50 dark:bg-white dark:text-zinc-950`); this is an installation-time choice. [S2]

## Implementation and platform stances [S6, S8, S15]

- **Stack:** shadcn/ui components are React components styled with Tailwind CSS v4; docs state Tailwind v4 support uses `@theme` / `@theme inline`, components are updated for Tailwind v4 and React 19, and every primitive has a `data-slot` attribute for styling. [S6]
- **Default base and style:** current default init uses the Base UI base (`base`) and Nova preset (`base-nova`); Base UI registry dependencies are `class-variance-authority`, `cn`, `lucide-react`, `@base-ui/react` (plus devDependencies `tw-animate-css`, `shadcn`). [S14, S15]
- **RTL:** components have first-class RTL support; text alignment, positioning, and directional styles adapt for Arabic, Hebrew, and Persian. [S8]
- **Accessibility is delegated to primitives and semantics.** The headless dependency receives fixes; the copied layer is where to adjust markup/style. [S1] Accessibility criteria and touch targets are owned by `skills/ux-accessibility/references/a11y.md`, not by this file.

## What the docs do not claim [S96]

- **No default typography styles.** The Typography page states: "We do not ship any typography styles by default. This page is an example of how you can use utility classes to style your text." [S96]
- **No separate spacing, breakpoint, motion, or elevation scale of its own.** Components compose Tailwind v4 default scales plus a small set of CSS variables (`--radius`, theme colors); see `foundations.md`. [S2, S17]
- **No native design guidance.** This set is web-only; for iOS/Android system defaults use the HIG/Material sets in sibling folders. [S1]
