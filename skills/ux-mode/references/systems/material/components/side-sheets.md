# Side sheets

Side sheets show secondary content anchored to the side of the screen; M3 has standard and modal variants. [S26]

## Use / avoid
- **Use** standard side sheets mostly at medium to expanded breakpoints (tablet/desktop) for complementary content/actions that stay visible while interacting with primary content (for example filters, supplemental info). [S26]
- **Use** modal side sheets at compact breakpoints (mobile), where they block and must be dismissed to interact with underlying content. [S26]
- **Use** a close icon button (highly recommended for accessibility/focused sheets); optional back icon button and action buttons. [S26]
- **Use** side sheets on the edge, usually the right side to avoid navigation on the left; may be inset slightly (16dp). [S26]
- **Avoid** allowing horizontal scrolling in a side sheet's narrow width. [S26]
- **Avoid** insetting a side sheet far beyond the recommended 16dp margin (makes position and scroll behavior unclear and obscures primary content). [S26]

## Variants
- **Variant:** standard side sheet, modal side sheet. [S26]
- **Docked/attached** or detached (margins 16dp). [S26]
- **Anatomy:** container, headline, close icon button, optional back button, optional divider, optional action buttons, modal scrim. [S26]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Modal side sheet corner radius | 16 | dp | S26 |
| Start/end padding (both variants) | 24 | dp | S26 |
| Start padding with icon (modal) | 16 | dp | S26 |
| Padding between top elements | 12 | dp | S26 |
| Bottom actions height | 72 | dp | S26 |
| Bottom actions top padding | 16 | dp | S26 |
| Bottom actions bottom padding | 24 | dp | S26 |
| Bottom actions alignment (horizontal) | left | — | S26 |
| Max width | 400 | dp | S26 |
| Margin when detached | 16 | dp | S26 |
| Default width | [unverified] not stated numerically on page; container width is fixed/default and resizable | — | S26 |
| Elevation — modal / docked | level 1 (1dp) / level 0 (0dp) | level | S47 |
| Color roles — standard / modal | surface / surface container low (with on surface variant, outline variant) | — | S26 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Standard and modal contain interactive elements (buttons, text, form controls) with their own states; modal uses a scrim behind it. [S26]

## Behavior
- Standard: stays visible while people interact with primary content; when it opens, body area shrinks while keeping trailing margin. [S26]
- Modal: a close icon button is highly recommended to make focused side sheets easier to close; that a modal side sheet must be dismissed to interact with underlying content is `[unverified]`: not confirmed against S26. [S26]
- Side sheet can be resized depending on layout; contents scroll vertically when taller than the screen. [S26]
- Section can contain additional navigation to another region inside the sheet via back icon. [S26]

## Platform notes
- **Android/Compose:** no dedicated SideSheet component file in Compose Material3 commonMain root at checked snapshot [unverified for Compose implementation]; follow M3 spec values. [S64]
- **Adaptive:** modal side sheet on smaller screens can transition to standard side sheet at larger sizes; side sheets can replace bottom sheets at expanded+. [S26] [S11]
- **RTL:** supports left-side sheets in RTL languages. [S26]

## Sources
- [S26] Side sheets — https://m3.material.io/components/side-sheets/overview (checked 2026-12-22; page updated 2026-07-28)
- [S47] Elevation — https://m3.material.io/styles/elevation/overview
- [S64] Compose Material3 source tree file list — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
