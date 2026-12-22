# Time pickers

Time pickers help people select and set a specific time; M3 has scroll, input, and dial variants, can be inline or modal, 12-hour or 24-hour, and horizontal or vertical dials. [S37]

## Use / avoid
- **Use** scroll time pickers inline; dial pickers in a modal; input pickers (text input) inline or modal (baseline input pickers: modal only). [S37]
- **Use** only for selecting hours and minutes; make time easy to select on mobile. [S37]
- **Use** a built-in toggle to switch between dial/scroll and text input; provide text input for keyboard/assistive users. [S37] [S24]
- **Use** button groups/menus when only limited time options are available. [S37]
- **Avoid** removing the built-in input toggle without providing another way to switch; avoid cutting off a dial (switch to horizontal or another picker). [S37]
- **Use** horizontal layout or another variant if vertical dial doesn't fit. [S37]

## Variants
- **Variants:** scroll time picker (Expressive new), input time picker, dial time picker. [S37]
- **Behavior:** inline or modal. [S37]
- **Time length:** 12-hour or 24-hour (24-hour hides AM/PM; dial uses outer ring 0–11, inner 12–23). [S37]
- **Dial orientation:** vertical (default on mobile) or horizontal. [S37]
- **Anatomy:** fields/inputs, AM/PM selector, clock dial/selector, text buttons (OK/Cancel), icon button (input toggle). [S37]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Time picker outer padding | 24 | dp | S37 |
| Time input field container (W×H) | 96 × 72 | dp | S37, S64 |
| Period selector container for input (W×H) | 52 × 72 | dp | S37, S64 |
| Dial time selector container (W×H) | 96 × 80 | dp | S37, S64 |
| Dial time selector width (24h vertical) | 114 | dp | S37, S64 |
| Period selector (vertical layout) W×H | 52 × 80 | dp | S37, S64 |
| Period selector (horizontal layout) W×H | 216 × 38 | dp | S37, S64 |
| Clock dial container size | 256 | dp | S37, S64 |
| Clock dial selector handle size | 48 | dp | S37, S64 |
| Clock dial selector center / track width | 8 / 2 | dp | S64 (Compose default) |
| Period selector outline width | 1 | dp | S64 (Compose default) |
| Container corner radius | 28 (CornerExtraLarge) | dp | S64 (Compose default) |
| Container elevation | level 3 (6dp) | level | S64 (Compose default) |
| Container color | surface container high | — | S64 (Compose default) |
| Input field focus outline width | 2 | dp | S64 (Compose default) |
| Scroll field size / colors | use scroll fields (`components/scroll-fields.md`) | — | S37 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Scroll, text input, and AM/PM buttons: enabled, hovered, focused, pressed, disabled, error. [S37]
- Clock dials: enabled, hovered, focused. [S37]
- Colors: scroll uses surface container lowest / primary container; input and dial use primary / primary container, surface container highest, and tertiary container for selected AM/PM (Compose PeriodSelectorSelectedContainerColor = TertiaryContainer). [S37] [S64]

## Behavior
- **Dial:** hour/minute fields are toggles, not editable text fields; drag clock hand to select hour/minute; keyboard Right/Down moves dial clockwise, Left/Up counter-clockwise; hour field focused first. [S37]
- **Input:** fields are text inputs; keyboard entry supported. [S37]
- **Scroll:** fields are rotors; swipe or tap inactive values; Up/Down selects options; text-input toggle switches to input mode. [S37] [S24]
- **AM/PM:** radio group; selecting one unselects the other. [S37]
- **Modal:** modal time pickers block other actions; OK or Cancel closes modal. [S37]
- **24-hour:** no AM/PM buttons and smaller modal width; 24h dial has inner dial. [S37]
- **Adaptive:** scroll fields should expand in larger panes; inline time pickers can be shown and hidden to preserve space when not in use; if people only need preset times or intervals, consider a simpler component like a button group, menu, or combo box. [S37]

## Platform notes
- **Android/Compose:** `TimePicker.kt` / `TimeInput.kt` / `TimePickerDialog.kt` / `TimeFormat.kt` / `TimePickerTokens.kt` / `TimeInputTokens.kt`; dial `TimePicker`, input `TimeInput`, both in dialogs via `TimePickerDialog`. [S64] [S57]
- **M3 Expressive:** added scroll time picker; updated input/dial with expressive styles (vibrant in Compose code): higher contrast, expressive AM/PM buttons, removed "select time" label; baseline input/dial styling no longer recommended. [S37]

## Sources
- [S37] Time pickers — https://m3.material.io/components/time-pickers/overview (checked 2026-12-22; page updated 2026-11-23)
- [S57] Compose Time pickers guides — https://developer.android.com/develop/ui/compose/components/time-pickers and /time-pickers-dialogs (checked 2026-12-22)
- [S64] Compose TimePicker.kt / TimeInput.kt / TimePickerDialog.kt / TimePickerTokens.kt / TimeInputTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
