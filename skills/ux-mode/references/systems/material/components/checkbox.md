# Checkbox

Checkboxes let users select one or more items from a list or turn an item on or off; M3 supports selected, unselected, indeterminate, and error states. [S35]

## Use / avoid
- **Use** checkboxes (not switches or radio buttons) when multiple options can be selected from a list, or for parent-child selection groups. [S35]
- **Use** checkboxes to turn an item on/off; action takes effect immediately when used that way. [S35]
- **Use** a parent checkbox to select/deselect all children; partial child selection makes the parent indeterminate. [S35]
- **Avoid** using switches for a list of multiple related options — use checkboxes. [S35]
- **Avoid** applying density by default (see a11y.md); offer density as a user choice instead. [S35]

## Variants
- **States:** selected, unselected, indeterminate. [S35]
- **Error variants:** error states exist for unselected, selected, and indeterminate. [S35]
- **Parent-child:** parent checkbox + child checkboxes. [S35]
- **Layout:** adjacent text label; expanded breakpoints can group in a contained region like a side sheet. [S35]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Container size | 18 | dp | S35, S64 |
| Container corner radius | 2 | dp | S35 |
| Icon size | 18 | dp | S35, S64 |
| State layer size | 40 | dp | S35, S64 |
| Unselected outline width | 2 | dp | S64 (Compose default) |
| Selected outline width | 0 | dp | S64 (Compose default) |
| Icon alignment | center | — | S35 |
| Colors | selected primary/on-primary, unselected on-surface-variant outline, error error color | — | S35, S64 |
| Label text color | on-surface (unchanged across states) | — | S35 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- States: enabled, disabled, hovered, focused, pressed; plus selected/unselected/indeterminate and error variants. [S35]
- State layer shape full (circle), 40dp; disabled colors use on-surface/surface. [S64]

## Behavior
- Tapping either the checkbox or its text label toggles selection. [S35]
- Parent-child rules: parent checked → all children checked; parent unchecked → all children unchecked; some children checked → parent indeterminate; checking indeterminate parent checks all children. [S35]
- Multiple checkboxes in a list can be selected independently. [S35]
- **Keyboard:** Space or Enter activates/selects/deselects the focused checkbox; Tab moves focus. [S35]
- When used to turn something on/off, action executes immediately. [S35]

## Platform notes
- **Android/Compose:** `Checkbox.kt` / `CheckboxTokens.kt`; supports checked/onCheckedChange and tri-state via `ToggleableState` in Material3. [S64]
- **M3 changes:** indeterminate states and error states for unselected/selected/indeterminate added vs M2. [S35]

## Sources
- [S35] Checkbox — https://m3.material.io/components/checkbox/overview (checked 2026-12-22; page updated 2026-08-12)
- [S64] Compose Checkbox.kt / CheckboxTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
