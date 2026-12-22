# Windows

Presents UI views and components in an app or game; on iPadOS, macOS, and visionOS, defines visual boundaries and supports multitasking. [S76]

## Use / avoid
- **Use.** Make windows adapt fluidly to different sizes for multitasking and multiwindow workflows. [S76]
- **Use.** Open a new window when it helps multitask or preserve context; avoid doing so by default unless it benefits the experience. [S76]
- **Use.** Consider providing the option to view content in a new window (for example, with a command in a context menu or in the File menu). [S76]
- **Use.** Use system window UI; avoid custom window frames or controls and don't try to replicate system appearance. [S76]
- **Use.** Use the term window in user-facing content, not scene. [S76]
- **Avoid.** Avoid opening new windows excessively; it creates clutter and can make navigating your app more confusing. [S76]
- **Avoid.** Avoid custom window frames or controls. [S76]
- **Avoid.** Don't call windows scenes in user-facing copy. [S76]

## Variants
- Primary window (main navigation/content) vs auxiliary window (one dedicated task, no navigation to other app areas, typically a close button). [S76]
- iPadOS: full-screen or windowed (freely resizable, multiple windows, remembers size/placement). [S76]
- visionOS: default window or volumetric window; iPadOS/macOS resizable windows. [S76]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Window dimensions | use system window sizing; adapt fluidly (HIG publishes no fixed iOS/iPadOS sizes) | — | S76 |
| iPadOS window modes | full screen or windowed with free resize | — | S76 |

## States
- Full-screen vs windowed state on iPadOS; system remembers size and placement. [S76]
- Auxiliary window typically includes a button people use to close it after completing the task. [S76]

## Behavior
- System-provided window frames and controls let people open, close, resize, and relocate windows. [S76]
- **iPadOS.** In windowed mode multiple windows can be onscreen, repositioned, and brought to front. [S76]
- New window can be opened from a context menu or File menu when offered. [S76]

## Platform notes
- **iOS, iPadOS.** Not supported in iOS, tvOS, or watchOS; iPadOS supports full-screen and windowed modes. [S76]
- visionOS default window measures 1280x720 pt (not iOS/iPadOS); windows can be resized and repositioned in space. [S76]

## Sources
- [S76] Windows — https://developer.apple.com/design/human-interface-guidelines/windows (checked 2026-12-22; latest change-log entry: June 9, 2025 | Added best practices, and updated with guidance for resizable windows in iPadOS.; page notice: 2025-06-09 Added best practices, and updated with guidance for resizable windows in iPadOS.)
