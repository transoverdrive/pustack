# Segmented buttons

Segmented buttons let people select options, switch views, or sort elements; M3 offers single-select and multi-select variants. **M3 Expressive note: segmented buttons are no longer recommended — use the connected button group instead.** [S8]

## Use / avoid
- **Use** for simple choices between two to five items; use chips for more items or complex choices. [S8]
- **Use** labels short and succinct; if a label is too long to fit within its segment, consider using an icon alone. [S8]
- **Avoid** more than five segments in a single segmented button; choices should be scoped, and if you have more than five choices, consider using another component such as chips. [S8]
- **Avoid** wrapping segment text onto a new line. [S8]
- **Avoid** mixing icon-only labels with text labels; choose one label type for all segments. [S8]
- **Avoid** in new Expressive designs — segmented buttons are no longer recommended; use the connected button group instead. [S8]

## Variants
- **Variant:** single-select, multi-select. [S8]
- **Content:** icons, label text, or both; optional selected check icon. [S8]
- **Shape:** fully rounded corners. [S8]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Container height | 40 | dp | S8 |
| Outline width | 1 | dp | S8 |
| Left/right padding | min 12 | dp | S8 |
| Padding between elements | 8 | dp | S8 |
| Container width | dynamic based on labels | — | S8 |
| Segment width | container width / total segments | — | S8 |
| Label alignment | center | — | S8 |
| Segments per control | 2–5 | segments | S8 |
| Density | each step down removes 4dp from height | dp/step | S8 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Unselected states: enabled, disabled, hovered, focused, pressed. [S8]
- Selected states: selected, hovered on selected, focused on selected, pressed on selected. [S8]

## Behavior
- Single-select allows only one selected segment; multi-select allows multiple. [S8]
- Labels should be short and succinct, do not wrap, and icon-only labels must clearly communicate meaning. [S8]

## Platform notes
- **Android/Compose:** `SegmentedButton.kt` with `OutlinedSegmentedButtonTokens.kt`; single-select and multi-select APIs. [S64]
- **Expressive:** use connected button group (`components/button-groups.md`) instead for updated visuals and interaction. [S8] [S3]

## Sources
- [S8] Segmented buttons — https://m3.material.io/components/segmented-buttons/overview (checked 2026-12-22; page updated 2026-09-16)
- [S64] Compose SegmentedButton.kt / OutlinedSegmentedButtonTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
