# Chips

Chips help people enter information, make selections, filter content, or trigger actions. M3 Expressive focuses on filter and input chips (updated colors/shapes); baseline also has assist and suggestion chips (now recommended to migrate to XS buttons). [S14]

## Use / avoid
- **Use** filter chips to filter results/select options; input chips to enter information (default or avatar people chips). [S14]
- **Use** chips for secondary choices such as refining results; use buttons for primary choices/actions. [S14]
- **Use** chips in a set; if space is tight, the set can scroll horizontally, otherwise chips overflow to the next line. [S14]
- **Use** 8dp gap between chips and keep accessible targets (see a11y.md). [S14]
- **Avoid** assist/suggestion chips in Expressive designs — recommended to become XS buttons with square outlined/elevated styling (not recommended in chips page). [S14]
- **Avoid** chip labels longer than 20 characters; truncate labels when the full label cannot fit. [S14]
- **Use.** Elevation configuration can be used to provide more visual separation for a filter chip (elevated/outlined). [S14]

## Variants
- **M3 Expressive variants:** filter chip (elevated or outlined), input chip (default or avatar). [S14]
- **Baseline variants:** filter, input, assist, suggestion. [S14]
- **People chips:** input chip with avatar — fully rounded in selected and unselected states. [S14]
- **Multi-action chips:** filter/input chips can have multiple actions (for example select + menu). [S14]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Container height | 32 | dp | S14, S64 |
| Filter/input padding between elements — baseline / expressive | 8 / 4 | dp | S14 |
| Filter/input left/right padding with icon — baseline / expressive | 8 / 4 | dp | S14 |
| Filter/input corner radius — baseline / expressive | 8 / 12 | dp | S14 |
| Input chip right padding for avatar — baseline / expressive | 8 / 4 | dp | S14 |
| Input chip space between elements — baseline / expressive | 8 / 4 | dp | S14 |
| Input chip corner — baseline / expressive | 8 (people chips fully rounded) / 12 | dp | S14 |
| Assist/suggestion chip height / corner radius | 32 / 8 | dp | S14 |
| Icon size (leading/trailing) | 18 | dp | S14, S64 |
| Assist/suggestion left-right padding without icon | 16 | dp | S14 |
| Assist/suggestion left-right padding with icon | 8 | dp | S14 |
| Assist/suggestion padding between elements | 8 | dp | S14 |
| Leading circular image (avatar) size | 24 (icons are 18) | dp | S14, S64 |
| Gap between chips | 8 | dp | S14 |
| Multi-action chip minimum width | 88 | dp | S14 |
| Filter/input outline width — unselected / selected | 1 / 0 | dp | S64 (Compose default) |
| Chips token shapes (Expressive) | unselected CornerMedium (12dp), selected CornerFull, pressed CornerSmall (8dp) | dp | S64 (Compose default) |
| Drag elevation (Expressive elevation option) | level 4 (8dp); flat level 0; elevated level 1 (hover level 2) | level | S64 (Compose default) |
| Touch targets for multi-action parts | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Filter/input chip: enabled, disabled, hovered, focused, pressed, dragged. [S14]
- Assist/suggestion chip: enabled, disabled, hovered, focused, pressed, dragged. [S14]
- Colors: unselected uses on-surface-variant label/icon + outline-variant border; selected uses secondary-container/on-secondary-container. [S14]

## Behavior
- Filter chip: tap selects/deselects; multi-action filter chip: left target selects, right target reveals more filter options in a menu; each action target separate. [S14]
- Input chip: tap edits/acts; avatar people chip can include actions; trailing icon removes/acts. [S14]
- Multi-action chips require each action target to be independently reachable; minimum chip width 88dp supports two targets. [S14]
- Dragged state and elevated drag elevation supported. [S14]

## Platform notes
- **Android/Compose:** `Chip.kt` / `ChipsTokens.kt` / `FilterChipTokens.kt` / `InputChipTokens.kt` / `AssistChipTokens.kt` / `SuggestionChipTokens.kt`; Expressive shape morph between 12dp unselected and full selected is represented in tokens. [S64]
- **Expressive note:** M3 notes "Expressive is known as vibrant in Compose code"; filter/input chips updated; assist/suggestion chips recommended to become XS buttons. [S14]

## Sources
- [S14] Chips — https://m3.material.io/components/chips/overview (checked 2026-12-22; page updated 2026-12-08)
- [S64] Compose Chip.kt / *ChipTokens.kt / MeasurementTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
