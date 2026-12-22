# Questionnaire

**Read first for usage:** [shadcn docs](../docs/shadcn/questionnaire.mdx). This file adds selection notes, values, and corrections.

A multi-step questionnaire with single-choice, multiple-choice, freeform, and skippable questions. [S76]

## Use / avoid
- Use for a multi-step questionnaire with single-choice, multiple-choice, freeform, and skippable questions [S76].
- Define the item collection once and pass it to `Questionnaire`; use `multiple` for items accepting more than one fixed answer, compose `QuestionnaireInput` with fixed choices for another answer, and add `QuestionnaireSkip` for optional items [S76].
- Always give `QuestionnaireInput` an accessible name with a visible label, `aria-label`, or `aria-labelledby`; a placeholder is not a label [S76].

## Variants
- **question types:** single-choice, multiple-choice (`multiple`), freeform input (`QuestionnaireInput`), skippable (`QuestionnaireSkip`) [S76].
- **shortcuts:** assign a letter or number key to each answer with `shortcuts` (demo uses `"letters"`) [S76].
- **progress:** default progress text; custom indicator via Progress render state [S76].
- **parts:** `Questionnaire`, `QuestionnaireProgress`, `QuestionnaireItem`, `QuestionnaireTitle`, `QuestionnaireDescription`, `QuestionnaireChoices`, `QuestionnaireChoice`, `QuestionnaireChoiceDescription`, `QuestionnaireInput`, `QuestionnaireError`, `QuestionnaireActions`, `QuestionnairePrevious`, `QuestionnaireSkip`, `QuestionnaireNext`, `QuestionnaireSubmit` [S76].

Composition:
```text
Questionnaire
├── QuestionnaireProgress
├── QuestionnaireItem
│   ├── QuestionnaireTitle
│   ├── QuestionnaireDescription
│   ├── QuestionnaireChoices
│   │   ├── QuestionnaireChoice
│   │   └── QuestionnaireInput
│   └── QuestionnaireError
└── QuestionnaireActions
    ├── QuestionnairePrevious
    ├── QuestionnaireSkip
    ├── QuestionnaireNext
    └── QuestionnaireSubmit
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-questionnaire` (source rule) | `gap-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-progress` (source rule) | `text-xs` → `0.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-item` (source rule) | `gap-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-title` (source rule) | `text-base` → `1rem`; `leading-snug` → `1.375`; `font-medium` → `500`; `[&:not(:has(~[data-slot=questionnaire-description]))]:mb-4` → `1rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-description` (source rule) | `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-choices` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-choice` (source rule) | `gap-2.5` → `0.625rem`; `rounded-lg` → `0.625rem`; `px-3` → `0.75rem`; `py-2.5` → `0.625rem`; `text-sm` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-choice-indicator` (source rule) | `size-4` → `1rem`; `rounded-[4px]` → `4px`; `translate-y-[--spacing(0.45)]` → `calc(var(--spacing) * 0.45)` = `0.1125rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-choice-indicator-dot` (source rule) | `size-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-choice-indicator-check` (source rule) | `size-3.5` → `0.875rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-choice-content` (source rule) | `gap-0.5` → `0.125rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-shortcut` (source rule) | `size-5` → `1.25rem`; `rounded-md` → `0.5rem`; `text-[0.625rem]` → `0.625rem`; `leading-none` → `1`; `translate-y-[--spacing(0.45)]` → `calc(var(--spacing) * 0.45)` = `0.1125rem`; `font-medium` → `500` | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-input-wrapper` (source rule) | `w-full` → `100%` | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-input` (source rule) | `h-8` → `2rem`; `rounded-lg` → `0.625rem`; `px-2.5` → `0.625rem`; `py-1` → `0.25rem`; `text-base` → `1rem`; `md:text-sm` → `0.875rem` [md (>= 48rem)] | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-error` (source rule) | `text-sm` → `0.875rem`; `mt-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-questionnaire-actions` (source rule) | `gap-2` → `0.5rem`; `sm:min-h-8` → `2rem` [sm (>= 40rem)] | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`questionnaire.tsx`) | `w-full` → `100%` | Tailwind class / CSS value | S144, S17 |
| Inline TSX classes (`questionnaire.tsx`) | `min-h-[1lh]` → `1lh`; `min-w-[14ch]` → `14ch`; `font-medium` → `500` | Tailwind class / CSS value | S144, S17 |
| Inline TSX classes (`questionnaire.tsx`) | `min-h-11` → `2.75rem` (choices keep `min-h-11`) | Tailwind class / CSS value | S144, S17 |
| Inline TSX classes (`questionnaire.tsx`) | `z-10` → `10` | Tailwind class / CSS value | S144, S17 |
| Inline TSX classes (`questionnaire.tsx`) | `group-data-[type=radio]/questionnaire-choice:rounded-full` → `calc(infinity * 1px)` | Tailwind class / CSS value | S144, S17 |
| Inline TSX classes (`questionnaire.tsx`) | `rounded-full` → `calc(infinity * 1px)` | Tailwind class / CSS value | S144, S17 |
| Inline TSX classes (`questionnaire.tsx`) | `leading-snug` → `1.375` | Tailwind class / CSS value | S144, S17 |
| Inline TSX classes (`questionnaire.tsx`) | `min-h-11` → `2.75rem` below `sm` only (`sm:min-h-0`); `w-full` → `100%` | Tailwind class / CSS value | S144, S17 |
| Inline TSX classes (`questionnaire.tsx`) | `min-h-11` → `2.75rem`; `w-full` → `100%`; `grid-cols-[minmax(0,1fr)_auto_auto]` → `minmax(0,1fr) auto auto`; Previous/Skip/Next/Submit: `min-h-11` below `sm` only (`sm:min-h-0`) | Tailwind class / CSS value | S144, S17 |

## States
- `.cn-questionnaire-choice` — `hover:bg-muted/50`; `data-checked:border-primary/40`; `data-checked:bg-muted`; `dark:data-checked:bg-muted`; `has-[>input:focus-visible]:border-ring`; `has-[>input:focus-visible]:ring-3`; `has-[>input:focus-visible]:ring-ring/50`; `data-invalid:border-destructive` [S11]
- `.cn-questionnaire-choice-indicator` — `group-has-data-[slot=questionnaire-choice-description]/questionnaire-choice:translate-y-0.5` [S11]
- `.cn-questionnaire-shortcut` — `group-has-data-[slot=questionnaire-choice-description]/questionnaire-choice:translate-y-0.5` [S11]
- `.cn-questionnaire-input` — `focus-visible:border-ring`; `focus-visible:ring-ring/50`; `aria-invalid:ring-destructive/20`; `dark:aria-invalid:ring-destructive/40`; `aria-invalid:border-destructive`; `dark:aria-invalid:border-destructive/50`; `disabled:bg-input/50`; `dark:disabled:bg-input/80`; `focus-visible:ring-3`; `aria-invalid:ring-3` [S11]
- Inline TSX state classes — `data-disabled:pointer-events-none`; `data-disabled:cursor-not-allowed`; `data-disabled:opacity-50`; `disabled:pointer-events-none`; `disabled:cursor-not-allowed`; `disabled:opacity-50`; `selection:bg-primary`; `selection:text-primary-foreground`; `placeholder:text-muted-foreground` [S144]

## Behavior
- Behavior comes from the `@shadcn/react` package: it owns ordered items, active item, answer state, validation, and shortcuts [S76, S144].
- Accessibility: `QuestionnaireItem` renders `fieldset`, `QuestionnaireTitle` renders its `legend`; invalid items/controls expose `aria-invalid`; progress is a named progressbar; successful navigation focuses the newly active item and failed validation focuses an available answer control; inactive items/actions are hidden and inert [S76].
- Choice rows render a native radio/checkbox input overlay (`absolute inset-0` hidden input) and show a custom indicator; choices have `min-h-11` (`2.75rem`) [S144].

## Platform notes
- Depends on `@shadcn/react` (docs install: `npm install @shadcn/react`) [S76, S144].

## Sources
- [S76] Questionnaire docs — https://ui.shadcn.com/docs/components/base/questionnaire (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/questionnaire.md`)
- [S144] Questionnaire registry source (`apps/v4/registry/bases/base/ui/questionnaire.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/questionnaire.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
