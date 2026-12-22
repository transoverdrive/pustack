# Edit menus

Lets people make changes to selected content in the current view and offering related commands such as Copy, Select, Translate, and Look Up. [S56]

## Use / avoid
- **Use.** Prefer the system-provided edit menu; its contents and behavior are familiar. [S56]
- **Use.** Let people reveal the edit menu using system-defined interactions they already know. [S56]
- **Use.** Offer only commands relevant to the current context; remove or dim commands that don't apply. [S56]
- **Use.** List custom commands near relevant system-provided ones and avoid overwhelming people with too many. [S56]
- **Use.** When it makes sense, let people select and copy noneditable text (captions, status); in general, let people copy content text, but not control labels. [S56]
- **Use.** Support undo and redo when possible; the edit menu performs actions without confirmation. [S56]
- **Use.** Use short verb-led labels for custom commands. [S56]
- **Use.** On iOS/iPadOS adjust placement if needed to avoid covering important content; the system shows a pointer to the target. [S56]
- **Avoid.** In general, avoid implementing other controls that duplicate edit menu functions. [S56]
- **Avoid.** Avoid requiring a custom interaction to reveal the edit menu; people don’t appreciate having to learn one. [S56]
- **Avoid.** Distinguish Delete (like Delete key) from Cut (copies to pasteboard before deleting). [S56]

## Variants
- iOS: compact horizontal list when revealed by touch-and-hold or double-tap, expandable to a context menu via the trailing chevron. [S56]
- iPadOS: compact horizontal appearance with touch; context-menu style with keyboard or pointing device. [S56]
- macOS: context menu plus Edit menu in the menu bar; visionOS: horizontal bar or context menu. [S56]
- Not provided on tvOS and watchOS. [S56]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Edit menu dimensions | use system component (HIG publishes no fixed dimensions) | — | S56 |
| Menu placement | above or below the insertion point or selection; placement can be adjusted | — | S56 |

## States
- Commands not applicable to the context are removed or dimmed. [S56]
- **iOS/iPadOS/visionOS.** System detects data type of selected item and can add a related action (e.g., Get directions for an address). [S56]

## Behavior
- **iOS.** Touch and hold or double-tap selects content; edit menu appears; chevron expands it into a context menu. [S56]
- On iPadOS with keyboard/pointer, edit menu opens directly in a context-menu style. [S56]
- System-defined gestures reveal it; no confirmation before actions, so undo/redo is the recovery path. [S56]

## Platform notes
- **iOS, iPadOS.** Work well in both styles: compact horizontal via Multi-Touch and vertical via keyboard/pointing device. [S56]
- **iOS, iPadOS.** Default position above or below insertion point/selection; move it if it covers important content. [S56]
- macOS edit commands also live in the app's Edit menu; visionOS opens a horizontal bar or context menu; tvOS/watchOS have no edit menu. [S56]

## Sources
- [S56] Edit menus — https://developer.apple.com/design/human-interface-guidelines/edit-menus (checked 2026-12-22; latest change-log entry: June 21, 2023 | Updated to include guidance for visionOS.; page notice: 2023-06-21 Updated to include guidance for visionOS.)
