# Calendar

**Read first for usage:** [shadcn docs](../docs/shadcn/calendar.mdx). This file adds selection notes, values, and corrections.

A calendar component that allows users to select a date or a range of dates. [S42]

## Use / avoid
- Use to select a single date or a range of dates; compose it inside Popover for a date picker [S42].
- Use `mode="range"` for range selection, `captionLayout="dropdown"` for month/year dropdowns, and `showWeekNumber` for week numbers [S42].
- Calendar docs say you can use `<Calendar>` to build a date picker (see Date Picker docs) [S42].

## Variants
- **selection mode:** passed through to `react-day-picker` (docs show single and range; `mode="range"` enables range) [S42].
- **captionLayout:** `label` (default) or `dropdown` [S42, S112].
- **showOutsideDays:** `true` by default [S112].
- **buttonVariant:** `Button` variant used for nav buttons; default `ghost` [S112].
- **showWeekNumber:** optional week-number column [S42].
- **locale / calendar system:** `locale` prop; docs note Persian calendar requires editing the component to import `react-day-picker/persian`; set `timeZone` to the user's zone (detect it in a `useEffect` when server rendering), or the highlighted date can be off by a day [S42].

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Calendar padding / cell variables (`.cn-calendar`) | `p-2` → `0.5rem`; `--cell-radius` = `var(--radius-md)` (`0.5rem`); `--cell-size` = `calc(var(--spacing) * 7)` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| Nav buttons | `size-(--cell-size)` → `1.75rem`; `p-0` → `0` | Tailwind class / CSS value | S112, S17 |
| Month grid layout | `gap-4` → `1rem`; `md:flex-row` (≥ `48rem`); week `mt-2` → `0.5rem` | Tailwind class / CSS value | S112, S17 |
| Weekday / week number text | `text-[0.8rem]` → `0.8rem`; caption label `h-6` → `1.5rem` | Tailwind class / CSS value | S112, S11, S17 |
| Day button focus | `ring-[3px]` → `3px`; range start/end `rounded-l/r-(--cell-radius)`; selected single `bg-primary text-primary-foreground` | Tailwind class / CSS value | S112, S17 |
| Range highlight extension | `after:w-4` → `1rem` | Tailwind class / CSS value | S112, S17 |
| `.cn-calendar` (source rule) | `p-2` → `0.5rem`; `--cell-radius` = `var(--radius-md)` (`0.5rem`); `--cell-size` = `calc(var(--spacing) * 7)` → `1.75rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-calendar-caption-label` (source rule) | `h-6` → `1.5rem`; `pr-1` → `0.25rem`; `pl-1.5` → `0.375rem` | Tailwind class / CSS value | S11, S17 |

## States
- Inline TSX state classes — `aria-disabled:opacity-50`; `aria-selected:text-muted-foreground`; `dark:hover:text-foreground` [S112]

## Behavior
- Wraps `react-day-picker` `DayPicker`; day buttons are `Button` variant `ghost` size `icon` with day states via data attributes (`data-selected-single`, `data-range-start`, `data-range-middle`, `data-range-end`) [S112].
- Focus moves to the focused day button via an effect (`modifiers.focused`) [S112].

## Platform notes
- Depends on `react-day-picker` and `date-fns` (docs install: `npm install react-day-picker date-fns`) [S42, S112].

## Sources
- [S42] Calendar docs — https://ui.shadcn.com/docs/components/base/calendar (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/calendar.md`)
- [S112] Calendar registry source (`apps/v4/registry/bases/base/ui/calendar.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/calendar.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
