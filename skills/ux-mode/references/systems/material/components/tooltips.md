# Tooltips

Tooltips display brief labels or messages that add context to a UI element; M3 has plain and rich variants. [S30]

## Use / avoid
- **Use** plain tooltips to briefly describe/label icon-only buttons and fields with no text; a plain tooltip isn't needed when the element already has a text label. [S30]
- **Use** rich tooltips to provide more details, like describing the value of a feature; rich tooltips can include an optional title/subhead, link, and up to two text buttons. [S30]
- **Avoid** wrapping text to multiple lines or including many pieces of information; keep rich tooltip subheads brief, ideally to one line. [S30]
- **Avoid** hiding critical information inside tooltips; use an interruptive dialog instead. [S30]
- **Avoid** persistent rich tooltips on icon buttons. [S30]
- **Avoid** stacking rich tooltip buttons; keep them side by side when possible. [S30]

## Variants
- **Plain tooltip:** supporting text + container; transient. [S30]
- **Rich tooltip:** optional subhead, supporting text, optional text button(s); transient or persistent. [S30]
- **Rich configurations:** subhead + text + two buttons; subhead + text + one button; subhead + text; text + one button; text + two buttons. [S30]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Plain tooltip container min height | 24 | dp | S30, S64 |
| Plain tooltip padding (spec) | 8 | dp | S30 |
| Plain tooltip Compose content padding horizontal / vertical | 8 / 4 | dp | S64 (Compose default) |
| Plain tooltip min width / max width (Compose token) | 40 / 320 | dp | S64 (Compose default) |
| Plain tooltip max height (Compose token) | 56 | dp | S64 (Compose default) |
| Plain tooltip Compose default `plainTooltipMaxWidth` | 200 (implementation default; token MaxWidth = 320) | dp | S64 (Compose default) |
| Plain tooltip shape | extra small (4dp) | dp | S64 (Compose default) |
| Rich tooltip top / bottom / leading-trailing padding | 12 / 8 / 16 | dp | S30 |
| Rich tooltip shape | medium (12dp) | dp | S64 (Compose default) |
| Rich tooltip elevation | level 2 (3dp) | level | S64 (Compose default) |
| Rich tooltip max width | 320 (Compose default) | dp | S64 (Compose default) |
| Rich tooltip subhead / supporting / action styles | Title small / Body medium / Label large | — | S64 (Compose default) |
| Tooltip caret size (Compose) | 16 × 8 | dp | S64 (Compose default) |
| Rich action label min height / bottom padding | 36 / 8 | dp | S64 (Compose default) |
| Spacing between tooltip and anchor | 4 | dp | S64 (Compose default) |
| Plain tooltip distance — with visual boundary / without boundary | 4 / 8 | dp | S30 |
| Tooltip repositioning increment | 8 | dp | S30 |
| Transient tooltip disappear delay after leaving target | 1.5 | seconds | S30 |
| Max rich tooltip buttons | 2 | buttons | S30 |
| Colors — plain / rich | inverse on-surface on inverse surface / on-surface-variant and primary on surface container | — | S30 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Plain/rich tooltip states: shown (hover/focus/tap-hold or click for persistent) and hidden. [S30]
- Transient by default; persistent rich tooltip remains active when leaving target and disappears on interacting with another UI element. [S30]

## Behavior
- **Show:** hover on desktop or tap-and-hold on mobile; persistent rich tooltip appears on click/tap, or on page load when a new feature is being explained. Persistent does not trigger on hover. [S30]
- **Hide:** transient tooltips disappear 1.5 seconds after navigating away from the target region; triggering a new tooltip immediately closes any other; only one tooltip shown at a time. [S30]
- **Placement:** plain tooltip above parent by default (4dp from button boundary, 8dp from text baseline); if in app bar, appears below at same distance. Rich tooltip bottom-right by default, adjusts in 8dp increments to stay on screen and shouldn't cover the parent element; desktop may center below parent and stay visible while moving within target. [S30]
- **Accessibility:** tooltips can appear on hover or focus for actionable elements; rich can also appear on selection; don't hide crucial information. [S30]

## Platform notes
- **Android/Compose:** `Tooltip.kt` (`TooltipBox`, `TooltipDefaults`); plain/rich tooltip tokens; placeholder/caret support. [S64]
- **M3:** rich tooltips have more rounded corners and dynamic color compatibility. [S30]

## Sources
- [S30] Tooltips — https://m3.material.io/components/tooltips/overview (checked 2026-12-22; page updated 2026-12-03)
- [S64] Compose Tooltip.kt / PlainTooltipTokens.kt / RichTooltipTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
