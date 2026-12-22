# Progress indicators

Lets people know an app isn't stalled while loading content or performing lengthy operations; appears only while work is ongoing. [S90]

## Use / avoid
- **Use.** When possible, prefer a determinate indicator when duration is known; use indeterminate for unquantifiable tasks. [S90]
- **Use.** Report advancement as accurately as possible; consider evening out the pace; avoid fast progress that stalls on the last part. [S90]
- **Use.** Keep progress indicators moving; if a process stalls, explain the problem and what people can do. [S90]
- **Use.** When possible, switch a progress bar from indeterminate to determinate once duration becomes known, but don't switch from circular to bar style. [S90]
- **Use.** Optionally display a brief, accurate description of the task; avoid vague terms like loading or authenticating. [S90]
- **Use.** Place the indicator in a consistent location; let people cancel or pause when feasible and warn if canceling loses progress. [S90]
- **Use.** On iOS/iPadOS, use refresh controls for manual reload (hidden until people drag down) and perform automatic updates too; give a short title only if it adds value. [S90]
- **Avoid.** Don't show a stationary indicator; it suggests the app is stalled. [S90]
- **Avoid.** Don't switch from the circular (activity indicator/spinner) style to the bar style. [S90]
- **Avoid.** Avoid vague description labels like loading or authenticating. [S90]
- **Avoid (iOS/iPadOS refresh controls).** Don't make people responsible for every content update; refresh automatically as well. [S90]

## Variants
- Determinate: linear bar or circular track that fills as task completes. [S90]
- Indeterminate: spinning activity indicator (all platforms); macOS also supports indeterminate progress bar. [S90]
- Refresh control on iOS/iPadOS: specialized activity indicator hidden by default, appears on pull-down. [S90]
- Progress description label optional. [S90]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Progress indicator dimensions | use system component (HIG publishes no fixed dimensions) | — | S90 |
| Bar direction | fills from leading to trailing; circular fills clockwise | — | S90 |
| Refresh control title | optional short title only if it adds value | — | S90 |

## States
- Determinate (progress known) vs indeterminate (unknown). [S90]
- In-progress only: appears while operation is ongoing and disappears after it completes. [S90]
- **iOS/iPadOS.** Refresh control: hidden by default, visible when people drag down the view. [S90]

## Behavior
- Operation completion removes the indicator; stalled processes need explanatory feedback. [S90]
- Users can cancel or pause where feasible, with confirmation if canceling loses progress. [S90]
- iOS/iPadOS refresh control triggers immediate reload; automatic updates should still occur periodically. [S90]

## Platform notes
- **iOS, iPadOS.** Refresh controls in table views: drag down to reload; perform automatic content updates; optional title describes content freshness, not how to refresh. [S90]
- macOS also supports an indeterminate progress bar; watchOS displays progress indicators in white over the scene's background color by default (tint color can change it). [S90]

## Sources
- [S90] Progress indicators — https://developer.apple.com/design/human-interface-guidelines/progress-indicators (checked 2026-12-22; latest change-log entry: September 12, 2023 | Combined guidance common to all platforms.; page notice: 2023-09-12 Combined guidance common to all platforms.)
