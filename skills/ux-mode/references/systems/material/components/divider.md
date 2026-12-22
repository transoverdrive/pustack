# Divider

Dividers are thin lines that group content in lists or other containers; make them visible but not bold, and use only when open space cannot group items. [S16]

## Use / avoid
- **Use** full-width dividers for larger sections of unrelated content or separating interactive/non-interactive areas. [S16]
- **Use** inset dividers for related content within a section; align with leading elements (icons/avatars) or inset equally from both sides. [S16]
- **Use.** Vertical dividers can be used to arrange content on larger screens (for example separating text from media). [S16]
- **Avoid** separating every individual item; use dividers to group things, not separate each row. [S16]
- **Avoid** too many divider lines — it makes UI cluttered. [S16]
- **Avoid** using the `outline` color for dividers; use `outline variant`. [S44]

## Variants
- Full width, inset, middle-inset, vertical. [S16]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Thickness | 1 | dp | S64 (DividerTokens.Thickness) |
| Color role | outline variant | — | S16, S64 |
| Full-width divider width | 100 | % | S16 |
| Inset leading / trailing margin | 16 / 0 | dp | S16 |
| Middle-inset leading / trailing margin | 16 / 16 | dp | S16 |
| Space between divider and supporting text | 4 | dp | S16 |
| Divider top / bottom margin | 8 / 8 | dp | S16 |
| Touch target | none — divider is decorative | — | S16 |

## States
- Decorative, non-interactive separator; M3 page does not enumerate states (`[unverified]` for explicit state list). [S16]

## Behavior
- Static separator; full-width or inset placement defines grouping. [S16]
- Vertical variant separates regions on larger screens. [S16]

## Platform notes
- **Android/Compose:** `Divider.kt`; `HorizontalDivider` / `VerticalDivider` thickness 1dp, color outline variant. [S64]
- **Accessibility:** dividers are decorative and have no contrast minimums. [S16]

## Sources
- [S16] Divider — https://m3.material.io/components/divider/overview (checked 2026-12-22; page updated 2026-12-03)
- [S44] Color roles — https://m3.material.io/styles/color/roles
- [S64] Compose Divider.kt / DividerTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
