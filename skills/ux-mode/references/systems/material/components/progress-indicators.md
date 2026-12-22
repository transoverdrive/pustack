# Progress indicators

Progress indicators show the status of a process in real time; M3 has linear and circular variants, determinate/indeterminate behavior, flat/wavy shapes, and configurable track thickness. [S22]

## Use / avoid
- **Use** progress indicators for processes longer than 5s (long waits) or when progress/status must be shown; use a loading indicator for short indeterminate waits 200ms–5s. [S22]
- **Use** one indicator for a group of items; don't add an indicator to every activity. [S22]
- **Use** the same variant throughout the product for the same process (for example circular everywhere for refresh). [S22]
- **Use** linear along the edge of a loading container; circular centered on the container/item. [S22]
- **Use** determinate when progress is known; indeterminate when wait time is unknown; transition indeterminate → determinate as information becomes available. [S22]
- **Use** stop indicator for linear determinate when track/surface contrast is below 3:1; remove only when contrast ≥3:1. [S22]
- **Avoid** transitioning a loading indicator into a progress indicator; avoid very large indicators beyond 240dp. [S22] [S21]

## Variants
- **Variants:** linear, circular. [S22]
- **Behavior:** determinate (default), indeterminate. [S22]
- **Thickness:** fixed default 4dp, configurable (Expressive). [S22]
- **Shape:** flat (default), wavy. [S22]
- **Anatomy:** active indicator, track, stop indicator. [S22]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Default track thickness | 4 | dp | S22, S64 |
| Linear active/track thickness (Compose default) | 4 (LargeHeight 10) | dp | S64 (Compose default) |
| Linear active wave amplitude / wavelength | 3 / 40 | dp | S64 (Compose default) |
| Indeterminate linear wave wavelength | 20 | dp | S64 (Compose default) |
| Linear stop indicator size | 4 | dp | S22, S64 |
| Compose linear track-active space | 4 (Space50) | dp | S64 (Compose default) |
| Circular size (default / large Compose token) | 40 / 48 | dp | S64 (Compose default) |
| Circular active thickness | 4 | dp | S64 (Compose default) |
| Circular wave amplitude / wavelength | 1.6 / 15 | dp | S64 (Compose default) |
| Circular flexible size range | 24–240 | dp | S22 |
| Stop indicator (linear determinate end mark) | 4 | dp circle | S22 |
| Linear inset from screen edge | 4 | dp | S22 |
| Colors | active / stop indicator primary; track secondary container | — | S22, S64 |
| Touch target / accessible target size | n/a (non-interactive) — see a11y.md for general criteria | — | not duplicated |

## States
- Behavior depends on determinate vs indeterminate; M3 page does not enumerate an interaction-state list (`[unverified]` for non-interactive state list). [S22]
- Color contrast: active/stop indicators provide at least 3:1 contrast against most backgrounds; M3 page does not publish enabled/disabled states (`[unverified]`). [S22]

## Behavior
- **Determinate:** fills accurately from 0% to 100%. [S22]
- **Indeterminate:** active indicator grows/shrinks along track repeatedly; linear flows leading→trailing; circular starts at top, clockwise by default. [S22]
- **Wavy shape:** overall component height changes; may be less visible at very small sizes. [S22]
- **In buttons:** circular indicator can replace content to show in-progress; in very small buttons use flat shape, match icon/text color, remove track to keep 3:1 contrast. [S22]
- **RTL:** linear indicators mirror horizontally; circular do not. [S22]
- **Timing guidance:** instant <200ms no indicator; short 200ms–5s loading indicator; long >5s progress indicator. [S22]

## Platform notes
- **Android/Compose:** `ProgressIndicator.kt` / `WavyProgressIndicator.kt` / `LinearProgressIndicatorTokens.kt` / `CircularProgressIndicatorTokens.kt` / `ProgressIndicatorTokens.kt`; default linear/circular sizes 4dp thickness, circular 40dp. [S64]
- **M3 Expressive:** configurable track height and wavy shape added; default remains flat with 4dp thickness. [S22]

## Sources
- [S22] Progress indicators — https://m3.material.io/components/progress-indicators/overview (checked 2026-12-22; page updated 2026-07-29)
- [S21] Loading indicator — https://m3.material.io/components/loading-indicator/overview
- [S64] Compose ProgressIndicator.kt / WavyProgressIndicator.kt / *ProgressIndicatorTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
