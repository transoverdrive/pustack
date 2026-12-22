# Activity rings

Show an individual's daily progress toward Move, Exercise, and Stand goals; watchOS always shows three rings; iOS shows one Move ring or three with a paired Apple Watch. [S88]

## Use / avoid
- **Use.** Display Activity rings when relevant to the app's purpose (health/fitness, HealthKit) and show progress for a single person, making whose progress clear with a label, photo, or avatar. [S88]
- **Use.** Keep the appearance identical everywhere: never change ring colors/opacity, always black background, prefer circular enclosure via corner radius, keep black visible around the outer ring, avoid gradients/shadows. [S88]
- **Use.** Maintain outer margin no less than the distance between rings; never crop or obstruct rings. [S88]
- **Use.** Use the ring-specific RGB colors for Move, Exercise, Stand labels and current/goal values. [S88]
- **Use.** Use Activity rings only for Move, Exercise, and Stand; never for other data or decoration/branding. [S88]
- **Avoid.** Never show more than one person's progress, use Activity rings for other types of data, or show Move, Exercise, and Stand progress in another ring-like element. [S88]
- **Avoid.** Don't replicate or modify rings for other purposes; don't change colors or add gradients/shadows. [S88]
- **Avoid.** Don't send notifications repeating Activity app updates or show rings in notifications. [S88]
- **Avoid.** Never use Activity rings for decoration or branding (e.g., app icon or marketing). [S88]

## Variants
- watchOS: always three rings (Move, Exercise, Stand). [S88]
- iOS: single Move ring approximation without paired Apple Watch, or all three rings with paired Watch (HKActivityRingView adjusts automatically). [S88]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Activity ring dimensions | use system component (HIG publishes no fixed sizes) | — | S88 |
| Outer margin | minimum outer margin no less than the distance between rings | — | S88 |
| Background | always black; black remains visible around the outermost ring | — | S88 |

## States
- Progress state reflects daily Move/Exercise/Stand goals; no other component states enumerated. [S88]

## Behavior
- Rings fill as progress advances; iOS auto-switches between one Move ring and three rings based on Apple Watch pairing. [S88]

## Platform notes
- **iOS, iPadOS.** Use HKActivityRingView; with Apple Watch paired show three rings; without it show only the Move ring approximation based on steps and workout information. [S88]
- watchOS: always three rings; available on iOS, iPadOS, and watchOS. [S88]

## Sources
- [S88] Activity rings — https://developer.apple.com/design/human-interface-guidelines/activity-rings (checked 2026-12-22; latest change-log entry: March 29, 2024 | Enhanced guidance for displaying Activity rings and listed specific colors for displaying related content.; page notice: 2024-03-29 Enhanced guidance for displaying Activity rings and listed specific colors for displaying related content.)
