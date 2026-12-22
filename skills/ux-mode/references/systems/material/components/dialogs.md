# Dialogs

Dialogs provide important prompts in a user flow and make sure people act on information; M3 has basic and full-screen variants. Dialogs are modal, interruptive, and should be dedicated to a single task. [S15]

## Use / avoid
- **Use** for critical information or decisions requiring user action/acknowledgement; typical use is confirming high-risk actions such as deleting progress. [S15]
- **Use** basic dialogs for alerts, quick selection, and confirmation; full-screen dialogs for multi-step tasks, keyboard input, unsaved changes, or nested dialogs (compact breakpoints only). [S15]
- **Avoid** using dialogs for low- or medium-priority information — use a snackbar instead. [S15]
- **Avoid** more than two actions in a dialog; with two, one confirms and one dismisses; with one, it must be an acknowledgement. [S15]
- **Avoid** unclear confirmations such as vague "Done/OK/Close"; name the result (Send, Create). [S15]

## Variants
- **Variant:** basic dialog, full-screen dialog. [S15]
- **Basic anatomy:** container, optional icon, optional headline, supporting text, optional divider, action buttons, scrim. [S15]
- **Full-screen anatomy:** container, header, close icon, optional headline, text button, optional divider, bottom action bar. [S15]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Basic dialog container corner radius | 28 | dp | S15, S64 (CornerExtraLarge) |
| Basic dialog width | min 280; max 560 | dp | S15 |
| Basic dialog divider height | 1 | dp | S15 |
| Basic dialog icon size | 24 | dp | S15, S64 |
| Basic dialog top/left/right/bottom padding | 24 | dp | S15 |
| Padding between buttons | 8 | dp | S15 |
| Padding between title and body | 16 | dp | S15 |
| Padding between icon and title | 16 | dp | S15 |
| Padding between body and actions | 24 | dp | S15 |
| Alignment | center with icon; start without icon | — | S15 |
| Full-screen dialog corner radius | 0 | dp | S15 |
| Full-screen header height | 56 | dp | S15 |
| Full-screen bottom action bar height | 56 | dp | S15 |
| Full-screen max width | 560 | dp | S15 |
| Full-screen close icon size | 24 | dp | S15 |
| Full-screen top/left/right padding | 24 | dp | S15 |
| Full-screen padding between elements | 8 | dp | S15 |
| Custom basic dialog placement margin (from screen edges) | 56 | dp | S15 |
| Container color / elevation | surface container high / level 3 (6dp) | — | S15, S64 |
| Icon color / headline style / supporting style / action style | secondary / Headline small / Body medium / Label large | — | S64 (Compose default) |
| Max actions | 2 | actions | S15 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Dialog blocks app content until confirmed, dismissed, or required action taken; scrim behind the container. [S15]
- Buttons use their own states; disable confirming actions until a choice is made. Never disable dismissive actions. [S15]

## Behavior
- **Open:** appears over scrim with enter/exit transition; retains focus until dismissed/acted on. [S15]
- **Close:** basic dialog closes on action/dismissal; full-screen closes via close icon/Cancel/Back and should confirm discard of unsaved changes with a basic dialog. [S15]
- **Scrolling:** avoid scrolling content; if needed, keep title pinned at top and buttons pinned at bottom. [S15]
- Buttons align to trailing edge with confirmation closest to edge (mirrored in RTL). [S15]

## Platform notes
- **Android/Compose:** `AlertDialog` / `Dialog`; basic dialog tokens in `DialogTokens.kt` (shape extra large, level 3, 24dp icon). [S64]
- **Adaptive:** full-screen dialogs are for compact breakpoints; at medium/expanded use a basic dialog; a full-screen dialog can swap to basic at larger breakpoints. [S15]
- **Project convention (not M3):** focus management follows platform dialog behavior; see a11y.md for keyboard/modal criteria.

## Sources
- [S15] Dialogs — https://m3.material.io/components/dialogs/overview (checked 2026-12-22; page updated 2026-07-28)
- [S64] Compose AlertDialog.kt / DialogTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
