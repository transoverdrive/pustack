# Live Activities

Lets people track the progress of an activity, event, or task at a glance across system locations (Lock Screen, Home Screen, Dynamic Island, StandBy, Apple Watch Smart Stack, CarPlay, Mac menu bar). [S95]

## Use / avoid
- **Use.** Offer Live Activities for tasks/events with a defined beginning and end; best for short-to-medium activities that don't exceed eight hours. [S95]
- **Use.** Focus on important glanceable information; use large, heavier-weight text (medium weight or higher) and small text sparingly. [S95]
- **Use.** Match the app's visual aesthetic/personality in both dark and light appearances; if you include a logo mark, show it without a container; don't use the full app icon. [S95]
- **Use.** On iOS and iPadOS, support the four presentations the system may choose — Compact, Minimal, Expanded, and Lock Screen (the system also uses them to create default appearances for other contexts); start with iPhone design then refine for StandBy, CarPlay, Apple Watch. [S95]
- **Use.** Use standard Lock Screen layout margin of 14 points (tighter may suit graphics or buttons; don't crowd edges); keep content compact within a concentric margin; adapt compact/minimal to fit a 28pt-diameter circle for limited width (landscape Dynamic Island). [S95]
- **Use.** In CarPlay avoid interactive elements; system deactivates buttons/toggles; consider a custom small family layout for larger text. [S95]
- **Avoid.** Avoid ads or promotions; display only information related to the event/task. [S95]
- **Avoid.** Avoid sensitive information on Lock Screen/Always-On; show an innocuous summary or redact. [S95]
- **Avoid.** Don't draw attention to the Dynamic Island with added elements in the app. [S95]
- **Avoid.** Don't use the entire app icon; don't rely on small text. [S95]

## Variants
- Presentations: Compact, Minimal, Expanded, Lock Screen; locations include Dynamic Island, Lock Screen/Home Screen/StandBy, Mac menu bar, Apple Watch Smart Stack, CarPlay Dashboard. [S95]
- Custom layouts for contexts like StandBy, CarPlay, Apple Watch; CarPlay small family. [S95]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Recommended activity duration | short-to-medium activities that don't exceed eight hours (HIG says Live Activities "work best" for this range; suitability guidance, not a stated hard limit) | hours | S95 |
| Lock Screen layout margin | 14 points | pt | S95 |
| Limited-width presentation | fit compact and minimal presentations inside a 28pt-diameter circle | pt | S95 |
| iPhone 430x932 | Compact 62.33x36.67; Minimal 36.67–45 x 36.67; Expanded 408x84–160; Lock Screen 408x84–160; Limited width 28x28 | pt | S95 |
| iPhone 393x852 | Compact 52.33x36.67; Minimal 36.67–45 x 36.67; Expanded 371x84–160; Lock Screen 371x84–160; Limited width 28x28 | pt | S95 |
| iPadOS Lock Screen (1366x1024) | 500x84–160 | pt | S95 |
| iPadOS Lock Screen (1194x834) | 425x84–160 | pt | S95 |

## States
- Compact, minimal, expanded presentations with relative placement maintained across them. [S95]
- Lock Screen light/dark; Always-On reduced appearance; StandBy Night Mode red tint. [S95]
- CarPlay interactivity deactivated. [S95]

## Behavior
- Starts on iPad/iPhone and appears automatically across system locations; tap opens app for more detail. [S95]
- Dynamic Island compact uses leading and trailing elements; limited-width abbreviations or graphics replace full text. [S95]
- StandBy/Night Mode and Always-On adaptations; CarPlay deactivates controls. [S95]

## Platform notes
- **iOS, iPadOS.** Compact/minimal/expanded presentations; limited-width circle for landscape Dynamic Island; Lock Screen margin 14 points; dark/Always-On contrast. [S95]
- Also appears in Mac menu bar, Apple Watch Smart Stack, and CarPlay Dashboard; CarPlay dimensions 240x78, 240x100, 170x78 pt. [S95]

## Sources
- [S95] Live Activities — https://developer.apple.com/design/human-interface-guidelines/live-activities (checked 2026-12-22; latest change-log entry: October 13, 2026 | Added guidance for limited width layouts, and updated supported platforms and specifications.; page notice: 2026-10-13 Added guidance for limited width layouts, and updated supported platforms and specifications.)
