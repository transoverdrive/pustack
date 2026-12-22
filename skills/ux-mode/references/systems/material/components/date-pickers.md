# Date pickers

Date pickers let people select a date or a range of dates; M3 has docked, modal, and modal input variants. [S36]

## Use / avoid
- Date pickers can display past, present, or future dates; clearly indicate current and selected dates; follow calendar patterns. [S36]
- The docked date picker works best for medium and expanded breakpoints (input field with dropdown calendar); on compact breakpoints such as mobile, a full-screen modal date picker is recommended; modal date picker on compact, with modal input for manual entry. [S36]
- For dates that don't require a calendar view, the modal date input can be the default view (for example distant past/future, date of birth); you can switch between modal picker and modal input using the edit or calendar icon. [S36]
- On compact breakpoints such as mobile, a full-screen modal date picker is recommended to increase readability and touch target size. [S36]
- Docked and modal date picker components do not scale responsively to different breakpoints; don't use a modal calendar date picker for dates in the distant past or future — use a modal input picker or a docked date picker instead. [S36]

## Variants
- **Variants:** docked date picker, modal date picker, modal date input. [S36]
- **Selections:** single date, date range, year selection. [S36]
- **Docked:** date input field with dropdown calendar; month/year menus. [S36]
- **Modal:** calendar dialog with OK/Cancel; modal input: text field dialog. [S36]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Modal date picker container width / height (Compose token) | 360 / 568 | dp | S64 (Compose default) |
| Modal date input container width / height (Compose token) | 328 / 512 | dp | S64 (Compose default) |
| Header container width / height | 360 / 120 | dp | S64 (Compose default) |
| Header container width/height (modal input) | 328 / 120 | dp | S64 (Compose default) |
| Date container (cell) size | 40 × 40 | dp | S64 (Compose default) |
| Date state layer size | 40 × 40 | dp | S64 (Compose default) |
| Range selection active indicator height | 40 | dp | S64 (Compose default) |
| Range selection header height | 128 | dp | S64 (Compose default) |
| Year container size | 72 × 36 | dp | S64 (Compose default) |
| Today outline width | 1 | dp | S64 (Compose default) |
| Container corner radius | 28 (CornerExtraLarge) | dp | S64 (Compose default) |
| Container elevation | level 3 (6dp) | level | S64 (Compose default) |
| Modal container color / input container color | surface container high (M3 page); Compose DateInputModalTokens uses surface | — | S64, S36 |
| Docked date picker dimensions | [unverified] not given as a numeric table in page text; docked picker appears below input field; Android guide example uses picker width 360dp, shadowElevation 6dp, below a 64dp-tall text field (guide code) | dp | S36, S57 |
| Docked picker offset below text field (Android guide) | 8 below a 64dp field (offset 72dp) | dp | S57 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Date and year selection states: default (enabled), disabled, hovered, focused, pressed (ripple); colors: primary/on-primary selected, today outline primary, surface container high container, on-surface/on-surface-variant text. [S36]
- Selection indicated by color/fill; range start/end selected, in-between connected with subtle highlight. [S36]

## Behavior
- **Open/close:** modal date pickers use enter/exit transition; confirm with OK or cancel with Cancel; interacting outside also dismisses; modal retains focus until action. Mobile full-screen pickers add close (x) icon and Save confirmation. [S36]
- **Navigation:** modal pickers navigate months by horizontal swipe; years via year picker scrolling vertically; docked picker opens calendar below input field on tap. [S36]
- **Input:** modal input uses keyboard/numeric entry; docked text field accepts typed dates; keyboard Enter/Return closes calendar and saves selected date. [S36]
- **Accessibility:** edit icon toggles modal picker ↔ modal input; calendar icon is exclusive entry point in docked picker; each input is a separate tab stop; format date after entry, not while typing (avoid input masks). [S36]
- **Range:** tap start and end dates on calendar; dates between highlighted. [S36]

## Platform notes
- **Android/Compose:** `DatePicker.kt` / `DatePickerDialog.kt` / `DateInput.kt` / `DateRangePicker.kt` / `DateRangeInput.kt` / `DatePickerModalTokens.kt` / `DateInputModalTokens.kt`; `DatePickerDialog`; `rememberDatePickerState(initialDisplayMode = DisplayMode.Input)` for input modal. [S64] [S57]
- **M3 changes:** renamed desktop→docked, mobile→modal, date input→modal date input; M3 page specifies larger typography, no shadow (spec), and new color mappings; the Android docked-picker guide snippet uses `shadowElevation = 6.dp` (implementation example). [S36] [S57]

## Sources
- [S36] Date pickers — https://m3.material.io/components/date-pickers/overview (checked 2026-12-22; page updated 2026-10-22)
- [S57] Compose Date pickers guide — https://developer.android.com/develop/ui/compose/components/datepickers (checked 2026-12-22)
- [S64] Compose DatePicker.kt / DatePickerDialog.kt / DateInput.kt / DatePickerModalTokens.kt / DateInputModalTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
