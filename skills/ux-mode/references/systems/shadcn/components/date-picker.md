# Date Picker

**Read first for usage:** [shadcn docs](../docs/shadcn/date-picker.mdx). This file adds selection notes, values, and corrections.

A date picker component with range and presets. [S53]

## Use / avoid
- Use for a date picker with range and presets; it is a composition of `Popover` and `Calendar` [S53].
- Use `Calendar mode="single"` inside `PopoverContent`; docs examples use a Button trigger showing the formatted date or placeholder [S53].
- There is no `DatePicker` root component; compose `Popover` + `Calendar` [S53].

## Variants
- **patterns shown in docs:** basic single date, range, and preset dates; trigger is a `Button` (`variant="outline"`), usually with a calendar icon [S53].

Composition:
```text
Popover
├── PopoverTrigger
└── PopoverContent
    └── Calendar
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Docs demo trigger width | `w-[212px]` → `212px`; `justify-between`, `text-left`, `font-normal` | Tailwind class / CSS value | S53, S17 |
| Popover content in demo | `w-auto` (`auto`); `p-0` (`0`); `align="start"` | Tailwind class / source | S53 |

## States
- No state-specific classes in the registry source; state behavior is delegated to the primitive / consumer props [S53].

## Behavior
- `Calendar` handles date selection inside `PopoverContent`; `align="start"` is shown in docs examples [S53].

## Platform notes
- Built from `Popover` and `Calendar` (which depends on `react-day-picker` and `date-fns`; Calendar install lists both) [S53, S42].

## Sources
- [S53] Date Picker docs — https://ui.shadcn.com/docs/components/base/date-picker (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/date-picker.md`)
- [S42] Calendar docs — https://ui.shadcn.com/docs/components/base/calendar (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/calendar.md`)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
