# Lockups

Combines multiple separate views into a single interactive unit (content view, header, footer); tvOS only. [S48]

## Use / avoid
- **Use.** Allow adequate space between lockups because a focused lockup expands. [S48]
- **Use.** Use consistent lockup sizes within a row or group. [S48]
- **Avoid.** Not supported on iOS/iPadOS (tvOS only). [S48]

## Variants
- Four lockup types: cards (ratings/reviews), caption buttons (title/subtitle with image or text), monograms, posters. [S48]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Lockup dimensions | use system component (HIG publishes no fixed sizes) | — | S48 |

## States
- Focused state: header, content, and footer expand and contract together; focused lockup expands in size. [S48]

## Behavior
- The three views expand/contract together on focus; lockups can be combined into rows/groups. [S48]

## Platform notes
- **iOS, iPadOS.** Not available on iOS/iPadOS (tvOS only). [S48]
- tvOS only: cards, caption buttons, monograms, posters (TVLockupView and related APIs). [S48]

## Sources
- [S48] Lockups — https://developer.apple.com/design/human-interface-guidelines/lockups (checked 2026-12-22; no dated change-log entry on page)
