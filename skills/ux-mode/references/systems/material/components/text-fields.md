# Text fields

Text fields let users enter text into a UI; they commonly appear in forms and dialogs. M3 has filled and outlined variants; M3 Expressive updates their shape, colors, and layout (removed active indicator, fully rounded shape, moved outlined label). [S29]

## Use / avoid
- **Use** filled or outlined text fields for text entry (contact, payment, forms, dialogs); show state (empty, populated, error) at a glance. [S29]
- **Use** concise, actionable labels and error messages. [S29]
- **Use** Expressive style for new designs; baseline filled/outlined are still available but don't have the latest visual style and shape. [S29]
- **Use** supporting text/counter below the field; replace supporting text with error text when invalid to keep layout height stable. [S29]
- **Avoid** full-width text fields on expanded/large/extra-large windows; instead, consider using columns, multi-pane layouts, or containers to limit the maximum width of the text field. [S29]
- **Avoid** images that are not 24dp high inside fields; images inside text fields must be 24dp high. [S29]

## Variants
- **Variant:** filled, outlined (baseline and Expressive styles). [S29]
- **Anatomy:** container/outline, optional leading icon, label text, optional trailing icon, supporting text, prefix/suffix, input text, caret. [S29]
- **Configurations:** single-line/multi-line, fixed-height, optional icons, supporting text, character counter, error. [S29]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Compose default min height | 56 (TextFieldDefaults.MinHeight) | dp | S64 (Compose default) |
| Compose default min width | 280 (TextFieldDefaults.MinWidth) | dp | S64 (Compose default) |
| Compose filled indicator thickness — unfocused / focused | 1 / 2 | dp | S64 (Compose default) |
| Compose outlined border thickness — unfocused / focused (OutlinedTextFieldDefaults) | 1 / 2 | dp | S64 (Compose default) |
| Compose focused outline width token (OutlinedTextFieldTokens.FocusOutlineWidth) | 3 | dp | S64 (token) |
| Left/right padding inside field — baseline / expressive | 12 / 16 | dp | S29 |
| Supporting text inset padding — baseline / expressive | 12 / 16 | dp | S29 |
| Supporting text & counter top padding — baseline / expressive | 4 / 2 | dp | S29 |
| Supporting text height — baseline / expressive | 16 / 12 | dp | S29 |
| Corner radius — baseline / expressive | 4 / 16 | dp | S29 |
| Leading/trailing icon size | 24 | dp | S64 (Compose default) |
| Image height inside field | 24 | dp | S29 |
| Minimum spacing between standard text fields | 20 | dp | S29 |
| Container color (filled, Expressive) | surface container (M3: "Filled surface container changed from container to surface container") | — | S29 |
| Outline / label / input / focus colors | outline, on-surface-variant, on-surface, primary | — | S29 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Filled and outlined states: enabled (empty), focused (empty), hovered (empty), error (empty), disabled (empty); enabled (populated), focused (populated), hovered (populated), error (populated), disabled (populated). [S29]
- Error state uses error color and error text linked to field (see a11y.md). [S29]

## Behavior
- Focusing/selecting moves the label upward and shows cursor and cancel icon; label position animates between empty and populated. Keyboard focus: Tab lands on leading icon button, then text field. [S29]
- Label moves to top when focused or filled; prefix/suffix and leading/trailing icons are optional anatomy parts. [S29]
- Error: supporting text is replaced by error text; layout height is maintained without pushing content down. [S29]
- Text scales with OS font settings; supporting text and field layout adapt. `[unverified]` — not stated on M3 text-field page; platform behavior presumed. [S29]

## Platform notes
- **Android/Compose:** `TextField.kt` / `OutlinedTextField.kt` / `TextFieldDefaults.kt`; secure entry `SecureTextField.kt`; Compose defaults use baseline indicator/box behavior and 56dp min height. [S64]
- **M3 Expressive (June 2026):** removed active indicator; fully rounded shape (corner radius 16dp per measurements table); outlined label moved to match filled placement; filled surface container; label on-surface-variant. [S29]

## Sources
- [S29] Text fields — https://m3.material.io/components/text-fields/overview (checked 2026-12-22; page updated 2026-12-09)
- [S64] Compose TextField.kt / OutlinedTextField.kt / TextFieldDefaults.kt / FilledTextFieldTokens.kt / OutlinedTextFieldTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
