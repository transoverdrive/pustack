# Lists

Lists are continuous, vertical indexes of text and images; list items let people find an item and act on it. M3 Expressive adds a segmented style, improved selection treatment, and slots; baseline lists remain available. [S32]

## Use / avoid
- **Use** lists to help people find a specific item and act on it; order items logically (alphabetical, numerical). [S32]
- **Use** standard or segmented styles; segmented style is a visual choice and doesn't change behavior. [S32]
- **Use** list items with label text (required) plus optional supporting text, overline, leading avatar/icon/image/video, trailing text/icon, checkbox/radio/switch, divider. [S32]
- **Avoid** adding interactive elements into slots that make items hard to navigate with screen readers; keep standard padding and target sizes (see a11y.md). [S32]
- **Avoid** mixing selection modes in one list; choose one mode at a time. [S32]
- **Avoid** excessively long lines of text in fluid layouts; aim for 40–60 characters per line (up to 120 on large screens with adjusted line height). [S32]

## Variants
- **Expressive list** (recommended): standard or segmented style; highlighted selection; flexible slots. [S32]
- **Baseline list** (not recommended for new designs): standard, square corners. [S32]
- **Selection modes:** single-action, multi-action, single-select, multi-select. [S32]
- **Interactions:** expand/collapse, swipe to reveal (Android Views only). [S32]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| List item height (one-line / two-line / three-line) | 56 / 72 / 88 | dp | S32, S64 |
| Vertical padding (standard / three-line) | 8 / 12 | dp | S64 (Compose default) |
| Start / end padding | 16 / 16 | dp | S64 (Compose default) |
| Label left padding | 16 | dp | S32 |
| Leading icon size (baseline / expressive) | 24 / 20 | dp | S64 (Compose default) |
| Leading avatar size | 40 | dp | S64 (Compose default) |
| Leading image size | 56 × 56 | dp | S64 (Compose default) |
| Leading video size (small / large) | 100 × 56 / 114 × 64 | dp | S64 (Compose default) |
| Leading icon top padding (normal / height ≥ 88dp) | 8 / 12 | dp | S32 |
| Trailing element left / right padding | 16 / 24 | dp | S32 |
| Alignment | center; top-aligned when height ≥ 88dp or 3+ lines of text | — | S32 |
| Divider padding above/below | 0 | dp | S32 |
| Divider inset left / right | 16 / 24 | dp | S32 |
| Expressive item corner radius — unselected | 4 inner, 16 outer | dp | S32 |
| Expressive item corner radius — selected | 16 | dp | S32 |
| Item elevation — resting / dragged | level 0 / level 4 | level | S64 (Compose default) |
| Segmented gap | 2 (Space25) | dp | S64 (Compose default) |
| Color roles | surface, on surface, on surface variant, outline variant, primary container / on primary container | — | S32 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- List item states: enabled, disabled, hovered, focused, pressed, dragged. [S32]
- Selected state changes corner shape (unselected 4/16dp inner/outer → selected 16dp all around) and uses emphasized treatment; use more than color to indicate selection. [S32] [S64]
- Expressive shapes: unselected needs context; tokens use CornerExtraSmall unselected items, CornerLarge dragged/focused/pressed, CornerMedium hovered. [S64]

## Behavior
- **Item actions:** single-action list item is one tappable area; multi-action items have a primary action plus one or more secondary actions (for example trailing icon button/menu). [S32]
- **Selection:** a list can have only one selection mode at a time; for selection lists, use only one selection interaction per list item. [S32]
- **Expand/collapse:** tapping a parent item expands vertically across the screen using container transform. [S32]
- **Swipe (Android):** list items can reveal buttons on swipe; final end-aligned primary action; a full swipe triggers it; always provide an alternative (for example more icon). Swipe-to-reveal is only available on Android Views. [S32]
- **Slot accessibility:** leading/content/trailing slots; slots are not accessible by default; follow list interaction patterns and standard padding. [S32]

## Platform notes
- **Android/Compose:** `ListItem.kt` / `ListItemDefaults.kt` / `ListTokens.kt`; expressive list styles and `ExpandedListTokens.kt` / `ReorderListTokens.kt` exist in the source tree. [S64]
- **Platform support:** expressive lists supported on Android Views and Jetpack Compose; on web expressive lists are built on baseline lists. [S32]
- **Adaptive:** lists can become multi-column at expanded breakpoints; items can reveal more content; lists can transform into carousels in expanded windows. [S32]

## Sources
- [S32] Lists — https://m3.material.io/components/lists/overview (checked 2026-12-22; page updated 2026-12-08)
- [S64] Compose ListItem.kt / ListItemDefaults.kt / ListTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
