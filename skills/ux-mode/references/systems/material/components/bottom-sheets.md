# Bottom sheets

Bottom sheets show secondary content anchored to the bottom of the screen; M3 has standard (non-modal) and modal variants. Use at compact and medium breakpoints; content should be secondary, not the product's main content. [S11]

## Use / avoid
- **Use** for supplementary content and actions on mobile, including list/grid items, actions, media, and longer descriptions. [S11]
- **Use** a standard sheet alongside main content (for example a persistent audio player) with no scrim; a modal sheet for blocking tasks/choices with a scrim. [S11]
- **Use** modal sheets as an alternative to inline menus or simple dialogs on mobile for long action lists. [S11]
- **Avoid** putting primary product content in a bottom sheet. [S11]
- **Avoid** modal bottom sheets on large/desktop screens — at expanded and larger, consider side sheets instead. [S11]

## Variants
- **Variant:** standard bottom sheet, modal bottom sheet. [S11]
- **Anatomy:** container (required), optional drag handle, optional scrim (modal only). [S11]
- **Content:** list items, dividers, media, forms, and custom layouts. [S11]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Top corner radius | 28 | dp | S11, S64 (CornerExtraLargeTop) |
| Max width | 640 (full width up to 640) | dp | S11 |
| Top margin (window width ≤ 640dp) | 72 | dp | S11 |
| Top margin (window width > 640dp) | 56 | dp | S11 |
| Start/end margin (window width > 640dp) | 56 | dp | S11 |
| Drag handle top/bottom padding | 16 | dp | S11 |
| Drag handle alignment | center | — | S11 |
| Drag handle token size (width × height) | 32 × 4 | dp | S64 (Compose default) |
| Drag handle hit target | see `skills/ux-accessibility/references/a11y.md` (M3: top 48dp interactive when resizing) | — | S11, not duplicated |
| Container height | variable | — | S11 |
| Modal initial vertical position cap | 50% of screen height | % | S11 |
| Container color | surface container low | — | S11, S64 |
| Scrim | scrim color (modal only) | — | S11 |
| Elevation (modal/standard) | level 1 (1dp) | level | S64 (Compose default) |

## States
- States: `[unverified]` — M3 bottom-sheet page does not enumerate an enabled/disabled/hovered/focused/pressed/dragged state list; drag-handle interaction is described under Behavior. [S11]
- Like dialogs, modal sheets disable all other app functionality while shown until confirmed, dismissed, or required action taken. [S11]

## Behavior
- **Open/close:** appear when triggered by an action; modal sheets dismissed by tapping an action/menu item within the sheet, tapping the scrim, swiping the sheet down, or using a close affordance within the sheet's app bar (if available). [S11]
- **Resize:** drag handle can be dragged or selected to cycle preset heights/close without dragging; top of sheet is interactive for resizing when drag handle present. [S11]
- **Drag handle keyboard:** Tab focuses drag handle; Space or Enter toggles preset heights; drag handle role = button. [S11]
- **Single-pointer alternative** required for any drag action (selecting drag handle cycles heights or close; selecting scrim closes). [S11]
- **Scrolling:** content scrolls internally when it exceeds the initial view. [S11]
- **Back (Android):** predictive back lets people swipe left or right on the bottom sheet; the sheet detaches from the left and right screen edges to signal it will close, and the previous screen is revealed in a preview. [S11]
- Standard sheets at full-screen height contain a collapse icon in an app bar to return to initial position. [S11]

## Platform notes
- **Android/Compose:** `BottomSheet.kt` / `ModalBottomSheet.kt` / `SheetBottomTokens.kt` with drag handle composer. [S64]
- **Expressive/large screens:** bottom sheet can swap to a side sheet; bottom sheets are recommended at compact and medium breakpoints. [S11]

## Sources
- [S11] Bottom sheets — https://m3.material.io/components/bottom-sheets/overview (checked 2026-12-22; page updated 2026-12-03)
- [S64] Compose BottomSheet.kt / ModalBottomSheet.kt / SheetBottomTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
