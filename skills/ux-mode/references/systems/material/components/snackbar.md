# Snackbar

Snackbars show short updates about app processes at the bottom of the screen; they shouldn't interrupt the user and may disappear on their own or persist until an action is taken. [S38]

## Use / avoid
- **Use** snackbars for low-priority, minimally interruptive messages that don't require user action; they usually appear at the bottom of the UI and can disappear on their own or persist until action. [S38]
- **Use** for processes an app has performed or will perform; optionally one text button action (for example Undo). [S38]
- **Use** only one snackbar at a time; consecutive snackbars must appear one at a time (a snackbar with updated information can immediately replace an outdated one). [S38]
- **Avoid** using a snackbar as the only way to access a core use case; use a dialog for high-priority/required action. [S38]
- **Avoid** adding icons, stylized text, or inline links; avoid filled/elevated buttons inside snackbar. [S38]
- **Avoid** placing in front of navigation, FABs, or frequently used touch targets; appear above FABs. [S38]
- **Avoid** auto-dismissing snackbars on web unless there's also inline feedback; information in auto-dismissing web snackbars must also be communicated using another accessible method inline or near the action that triggered them (for example, updating the triggering button label). [S38]

## Variants
- **Configurations:** single line; single line with action; two lines; two lines with action; two lines with longer action. [S38]
- **Anatomy:** container, supporting text, optional action (text button), optional close/dismiss button. [S38]
- **Behavior variants:** dismissive (auto-dismiss) or non-dismissive (persist until action). [S38]
- **Colors:** container inverse surface; text/icon inverse on surface; action inverse primary. [S38]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Container height (single line, Compose token) | 48 | dp | S64 (Compose default) |
| Container height (M3 compact one/two line range) | 48 to 64 | dp | S38 |
| Large/two-line container height (Compose token) | 68 | dp | S64 (Compose default) |
| Container corner radius | 4 (CornerExtraSmall) | dp | S64 (Compose default) |
| Container elevation | level 3 (6dp) | level | S64 (Compose default) |
| Icon / close affordance size | 24 | dp | S64 (Compose default) |
| Supporting text style / action text style | Body medium / Label large | — | S64 (Compose default) |
| Max text label lines (compact) | 2 | lines | S38 |
| Auto-dismiss duration (no action) | 4–10 seconds depending on platform | time | S38 |
| Compose default Short / Long durations | 4000ms / 10000ms | ms | S64 (Compose default) |
| Compose default duration rule | Short when no action; Indefinite when action present | — | S64 (Compose default) |
| Ideal line length on medium/expanded | typically 40–60 characters | characters | S38 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Appears/disappears; not blocking page interaction. [S38]
- Action button has its own states (text button inverse primary). [S38]

## Behavior
- **Appear/disappear:** appears without warning and does not block content; snackbars without actions can auto-dismiss after 4–10 seconds; snackbars with actions shouldn't auto-dismiss and remain on screen until the user takes an action on the snackbar or dismisses it (non-dismissive). [S38]
- **Action:** single text button (for example Undo); dismiss/cancel optional; a close/dismiss icon may be provided. [S38]
- **Stacking:** only one at a time; updated snackbar can replace old immediately. [S38]
- **Placement:** bottom of UI, above FABs/docked toolbars; avoid covering navigation/focus; on wider layouts can be left- or center-aligned consistently. [S38]
- **Consecutive:** one at a time; don't animate other components along with snackbar animations. [S38]

## Platform notes
- **Android/Compose:** `Snackbar.kt` / `SnackbarHost.kt` / `SnackbarTokens.kt`; `SnackbarHostState.showSnackbar(message, actionLabel, withDismissAction, duration)` with Short/Long/Indefinite; default Short if no action, Indefinite if action; durations 4000ms / 10000ms. [S64]
- **Web:** auto-dismissing snackbars are inaccessible for people with low vision or who require additional time; communicate the information inline or near the triggering action as another accessible method. Making the snackbar actionable is an alternative only when it does not auto-dismiss (actionable snackbars shouldn't auto-dismiss). [S38]

## Sources
- [S38] Snackbar — https://m3.material.io/components/snackbar/overview (checked 2026-12-22; page updated 2026-11-23)
- [S64] Compose Snackbar.kt / SnackbarHost.kt / SnackbarTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
