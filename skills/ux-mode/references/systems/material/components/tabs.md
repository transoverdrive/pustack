# Tabs

Tabs organize content across different screens and views; M3 has primary and secondary tabs. [S34]

## Use / avoid
- **Use** tabs to group related content at the same hierarchy level; primary tabs at top of content pane under app bars; secondary tabs within a content area for another level. [S34]
- **Use** fixed or scrollable containers; container spans full window width with equal tab sizes for fixed tabs. [S34]
- **Use** icons and/or text labels consistently across tabs; icons alone only when globally recognizable. [S34]
- **Avoid** using tabs for sequential content that must be read in order. [S34]
- **Avoid** more than four fixed tabs at once (at five or more tabs the container becomes cramped); scrollable tabs can allow longer text labels and a larger number of tabs. [S34]
- **Avoid** mixing icon+text labels on some tabs but not others; label text should clearly and succinctly describe the content, and labels should be short and succinct. [S34]
- **Avoid** truncating labels unless required. [S34]

## Variants
- **Primary tabs** (main content destinations) and **secondary tabs** (nested content within a region; always placed below primary tabs). [S34]
- **Fixed** or **scrollable** tab row. [S34]
- **Icon + label combinations:** icon optional; label text standard; badge optional. [S34]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Container height (label text only) | 47 | dp | S34 |
| Container height (icon and label text) | 63 | dp | S34 |
| Compose primary tab container height (text only / large with icon) | 48 / 64 | dp | S64 (Compose default) |
| Compose secondary tab container height | 48 | dp | S64 (Compose default) |
| Icon size | 24 | dp | S34, S64 |
| Divider height | 1 | dp | S34 |
| Primary active indicator height | 3 | dp | S34, S64 |
| Secondary active indicator height | 2 | dp | S34, S64 |
| Active indicator shape | 3, 3, 0, 0 (top corners) | dp | S34 |
| Active indicator minimum length | 24 | dp | S34 |
| Padding between inline icon and text | 8 | dp | S34 |
| Padding between inline text and badge | 4 | dp | S34 |
| Overlap of badge on stacked icon | 6 | dp | S34 |
| Scrollable tab min width | 90 | dp | S64 (Compose default) |
| Scrollable tab edge start padding / first tab offset | 52 | dp | S34, S64 |
| Label text style | Title small | — | S64 (Compose default) |
| Container color / elevation | surface / level 0 (0dp) | — | S64 (Compose default) |
| Badge max characters | 4 (including `+`) | characters | S34 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Active and inactive states of a tab can inherit a hover, focus, and pressed state. [S34]
- Primary active uses primary color for icon/label/indicator; secondary active uses on-surface label/icon with primary indicator. [S64]
- Badge updates or disappears once content is viewed. [S34]

## Behavior
- Tapping a tab selects it; fixed tabs can also be switched by swiping left/right in the content area. [S34]
- Scrollable tabs scroll horizontally; first tab offset 52dp from leading edge to indicate more content (m3 says both web and mobile); tab width defined by label length. [S34]
- Fixed tabs display all tabs simultaneously; content may scroll under the container; divider on bottom edge separates content. [S34]
- Tab row can be nested in cards/sheets or joined with app bars. [S34]

## Platform notes
- **Android/Compose:** `Tab.kt` / `TabRow.kt` / `PrimaryNavigationTabTokens.kt` / `SecondaryNavigationTabTokens.kt`. [S64]
- **Adaptive:** compact: fixed tabs use max width of widest tab and align center or leading edge; avoid more than four tabs at once. [S34]

## Sources
- [S34] Tabs — https://m3.material.io/components/tabs/overview (checked 2026-12-22; page updated 2026-12-02)
- [S64] Compose Tab.kt / TabRow.kt / PrimaryNavigationTabTokens.kt / SecondaryNavigationTabTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
