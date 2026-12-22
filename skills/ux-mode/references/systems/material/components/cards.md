# Cards

Cards display content and actions about a single subject; M3 has three variants — elevated, filled, outlined — with flexible layouts sized by their contents. [S12]

## Use / avoid
- **Use** to display related information and actions on a single topic; make content easy to scan with clear hierarchy. [S12]
- **Use** as entry points to deeper detail/navigation (cards can serve as entry points into deeper levels of detail or navigation); group in grids, vertical lists, or carousels. [S12]
- **Use** any of the three variants — they provide the same legibility and functionality; variant choice is stylistic. [S12]
- **Avoid** forcing content into cards when spacing, headlines, or dividers create a simpler hierarchy. [S12]
- **Avoid** placing text/icons on images without sufficient contrast (add scrim or bounding shape if necessary). [S12]

## Variants
- **Elevated card** — drop shadow/tone separation, container surface container low. [S12]
- **Filled card** — subtle separation, container surface container highest. [S12]
- **Outlined card** — visual boundary, surface with outline variant border. [S12]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Container corner radius | 12 (CornerMedium) | dp | S12, S64 |
| Left/right padding | 16 | dp | S12 |
| Padding between cards | 8 max | dp | S12 |
| Label text alignment | start-aligned | — | S12 |
| Elevated card color / elevation | surface container low / level 1 resting (hover level 2, dragged level 4) | — | S12, S64 |
| Filled card color / elevation | surface container highest / level 0 resting (hover level 1, dragged level 3 (6dp)) | — | S12, S64 |
| Outlined card color / border | surface + outline variant, outline width 1dp / level 0 resting | dp | S12, S64 |
| Card icon size | 24 | dp | S64 (Compose default) |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- Elevated/filled/outlined card states: hovered, focused, pressed, dragged, disabled. [S12]
- Disabled cards use disabled container color and elevation; state layers follow content color. [S12, S64]

## Behavior
- Card can be one large touch target triggering an expanded detail screen; card content can include images, headlines, supporting text, buttons, and lists. [S12]
- Can expand to full screen with container transform (hero moments) or navigate with forward/backward transition. [S12]
- **Gestures:** swipe on a single card at a time to dismiss or change state (one swipe action per card); pick-up-and-move to reorder in a collection (elevation increases); cards should not contain swipeable content like carousels. [S12]
- Content taller than max card height is truncated and not scrolled; card can expand to show more. [S12]
- In collections cards are coplanar and share resting elevation unless dragged. [S12]

## Platform notes
- **Android/Compose:** `Card.kt` with elevated/filled/outlined card composables and token files. [S64]
- **Adaptive:** cards can resize/reorient across breakpoints; in compact breakpoints consider swapping cards for lists if more compact form is needed. [S12]

## Sources
- [S12] Cards — https://m3.material.io/components/cards/overview (checked 2026-12-22; page updated 2026-07-24)
- [S64] Compose Card.kt / ElevatedCardTokens.kt / FilledCardTokens.kt / OutlinedCardTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
