# Loading indicator

Loading indicator is an M3 Expressive component that shows the progress of a process for a short wait time; it is recommended as a replacement for indeterminate circular progress indicators and is used in pull-to-refresh. [S21]

## Use / avoid
- **Use** for short indeterminate waits between 200ms and 5s; never purely decorative; always reflect an ongoing process. [S21]
- **Use** the contained variant when placed over other content/pull-to-refresh to improve contrast; uncontained directly on a surface. [S21]
- **Use.** Loading indicators can be placed in buttons for actions that take a few seconds (for example validating a form or checking for updates). [S21]
- **Avoid** for processes that transition from indeterminate to determinate (use progress indicators instead). [S21]
- **Avoid** exceeding the size range; scale up with window/pane size staying proportional. [S21]
- **Avoid** decorative use or overlapping existing content when loading more items. [S21]

## Variants
- **Configurations:** default (uncontained) and contained. [S21]
- **Anatomy:** active indicator (looping shape morph through seven unique M3 shapes), optional circular container. [S21]
- **Colors:** default primary; contained primary-container container with on-primary-container indicator (switch color from primary when container visible). [S21]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Default size (container) | 48 × 48 | dp | S21, S64 |
| Shape container / active indicator size | 38 | dp | S21, S64 |
| Flexible size range | 24–240 | dp | S21 |
| Recommended wait range | 200ms–5s | time | S21 |
| Instant threshold (no indicator) | under 200ms | time | S21 |
| Long-wait threshold (use progress indicator) | over 5s | time | S21 |
| Shape morph shapes | 7 unique M3 shapes | count | S21 |
| Container shape | full (circle) | — | S64 (Compose default) |
| Touch target / accessible target size | n/a (non-interactive) | — | not duplicated |

## States
- States: `[unverified]` — M3 loading-indicator page does not publish an enabled/disabled or interactive state list; it is a continuous ongoing-process indicator. [S21]
- Contained variant changes active indicator color to on-primary-container. [S21]

## Behavior
- **Animation:** active indicator loops through shape-morph sequence to capture attention. [S21]
- **Placement:** centered on the page/container when loading it; when loading more items, placed in the empty space where new content will appear (don't overlap existing content). [S21]
- **Pull-to-refresh:** used in pull-to-refresh on Jetpack Compose only; must pass a threshold before refresh triggers; container recommended with pull-to-refresh. [S21]
- **Responsive:** scales with window size; keep container-to-indicator ratio when resizing. [S21]

## Platform notes
- **Android/Compose:** `LoadingIndicator.kt` / `LoadingIndicatorTokens.kt`; pull-to-refresh available via `pulltorefresh` package. [S64]
- **M3 Expressive:** new component; replaces most uses of indeterminate circular progress indicator. [S21]

## Sources
- [S21] Loading indicator — https://m3.material.io/components/loading-indicator/overview (checked 2026-12-22; page updated 2026-07-29)
- [S64] Compose LoadingIndicator.kt / LoadingIndicatorTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
