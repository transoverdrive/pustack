# Native Select

**Read first for usage:** [shadcn docs](../docs/shadcn/native-select.mdx). This file adds selection notes, values, and corrections.

A styled native HTML select element with consistent design system integration. [S71]

## Use / avoid
- Use as a styled native HTML `<select>` element with consistent design-system integration [S71].
- Use `NativeSelectOptGroup` to organize options into categories; use `aria-invalid` for validation errors and `data-invalid` on `Field` for styling [S71].
- Give every `NativeSelect` a label: match `FieldLabel htmlFor` to its `id`, or use `aria-label` when there is no visible label. Name each `NativeSelectOptGroup` with its `label` prop [S71].
- For a placeholder, add a first `NativeSelectOption` with `value=""` [S71].
- Choose `NativeSelect` for native browser behavior, performance, or mobile; choose `Select` for custom styling, animation, or complex interaction [S71].
- No explicit avoid rules on the shadcn docs page [S71].

## Variants
- **size:** `default`, `sm` (default `default`) [S139, S71].
- **parts:** `NativeSelect`, `NativeSelectOption`, `NativeSelectOptGroup` [S71].
- **states:** disabled, invalid (`aria-invalid`) [S71].

Composition:
```text
NativeSelect
├── NativeSelectOption
├── NativeSelectOption
├── NativeSelectOption
└── NativeSelectOption
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-native-select` (source rule) | `h-8` → `2rem`; `w-full` → `100%`; `rounded-lg` → `0.625rem`; `py-1` → `0.25rem`; `text-sm` → `0.875rem`; `pr-8` → `2rem`; `pl-2.5` → `0.625rem`; `data-[size=sm]:h-7` → `1.75rem`; `data-[size=sm]:rounded-[min(var(--radius-md),10px)]` → `min(var(--radius-md),10px)`; `data-[size=sm]:py-0.5` → `0.125rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-native-select-icon` (source rule) | `size-4` → `1rem`; `top-1/2` → `50%`; `right-2.5` → `0.625rem`; `-translate-y-1/2` → `-50%` | Tailwind class / CSS value | S11, S17 |

## States
- `.cn-native-select` — `placeholder:text-muted-foreground`; `selection:bg-primary`; `selection:text-primary-foreground`; `dark:hover:bg-input/50`; `focus-visible:border-ring`; `focus-visible:ring-ring/50`; `aria-invalid:ring-destructive/20`; `dark:aria-invalid:ring-destructive/40`; `aria-invalid:border-destructive`; `dark:aria-invalid:border-destructive/50` [S11]
- Inline TSX state classes — `disabled:pointer-events-none`; `disabled:cursor-not-allowed` [S139]

## Behavior
- Renders a real native `<select>` wrapped in a `w-fit` relative wrapper with an absolutely positioned chevron icon; disabled select dims the wrapper to 50% [S139].
- Option/Optgroup use native canvas colors (`bg-[Canvas] text-[CanvasText]`) [S139].

## Platform notes
- Native HTML form control; no Base UI runtime import [S139].

## Sources
- [S71] Native Select docs — https://ui.shadcn.com/docs/components/base/native-select (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/native-select.md`)
- [S139] Native Select registry source (`apps/v4/registry/bases/base/ui/native-select.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/native-select.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
