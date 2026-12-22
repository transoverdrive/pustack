# Controls

A button or toggle that provides quick access to an app feature from Control Center, the Lock Screen, or the Action button. [S94]

## Use / avoid
- **Use.** Offer controls for actions that provide the most benefit without launching the app. [S94]
- **Use.** Use a descriptive symbol that suggests the behavior; for toggles provide symbols for both on and off states. [S94]
- **Use.** Use symbol animations to highlight state changes; animate indefinitely for actions with duration. [S94]
- **Use.** Select a tint color that works with the app's brand; the system applies it to a toggle's on-state symbol and Action button Dynamic Island value. [S94]
- **Use.** Prompt people to configure the control when first added if requirements exist; provide placeholder content when title/value vary. [S94]
- **Use.** Provide Action button hint text using verbs; hide sensitive title/value when locked; require authentication for security-related actions. [S94]
- **Use (iOS 18+).** Camera capture controls launch to camera on a locked device; use the same camera UI as the app and provide instructions for adding the control. [S94]
- **Avoid.** Avoid symbols that don't convey enough information when title/value aren't shown. [S94]
- **Use.** When the device is locked, consider having the system redact the title and value to hide personal or security-related information. [S94]
- **Avoid.** Don't allow security-affecting actions without authentication. [S94]
- **Avoid (iOS 18+).** Avoid different camera UI in the locked capture experience vs the app. [S94]

## Variants
- Control button (performs action/links/launches camera) vs control toggle (switches two states). [S94]
- Appearances: Control Center (symbol and, at larger sizes, title and value), Lock Screen (symbol), Action button (press-and-hold shows symbol in Dynamic Island + value). [S94]
- Camera experience control on locked device (iOS 18 and later). [S94]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Control dimensions | use system component (HIG publishes no fixed sizes) | — | S94 |
| Anatomy | symbol image, title, optional value | — | S94 |

## States
- Toggle on/off symbols; on state uses tint color. [S94]
- In-progress state animates symbol indefinitely until completion. [S94]
- Locked state: title/value may be redacted; if symbol-state redaction is also specified, the symbol shows off. [S94]
- Placeholder state shown in controls gallery when title/value are situational. [S94]

## Behavior
- Tap/click performs action or toggles; Action button press-and-hold triggers configured action with hint text. [S94]
- Update control contents on interaction, completion, or remote push; controls can be reconfigured any time. [S94]
- Locked camera capture allows capture while locked; other tasks require authentication/unlock. [S94]

## Platform notes
- **iOS, iPadOS.** Control Center, Lock Screen, Action button placements; locked camera capture with identical camera UI and add-control instructions. [S94]
- Also available on macOS; supported platforms iOS, iPadOS, macOS. [S94]

## Sources
- [S94] Controls — https://developer.apple.com/design/human-interface-guidelines/controls (checked 2026-12-22; latest change-log entry: June 10, 2024 | New page.; page notice: 2024-06-10 New page.)
