# Sliders

Sliders let users make selections from a range of values; M3 has standard, centered, and range variants with five sizes, horizontal/vertical orientation, optional inset icon, stops, and value indicator. [S27]

## Use / avoid
- **Use** sliders to select a value along a track (volume, brightness, filters); present the full range of available values. [S27]
- **Use** standard when starting from zero/beginning; centered when zero/default is in the middle of a positive/negative range; range to choose two values (min/max). [S27]
- **Use** immediate effect: changes take effect while moving the slider. [S27]
- **Use** `stops` (discrete) with stop indicators when snapping to stops is needed; value indicator optional. [S27]
- **Avoid** vertical range sliders (too much cognitive load). [S27]
- **Use.** Inset icon is optional (standard slider only; sizes M, L, XL). [S27]

## Variants
- **Variants:** standard (formerly continuous), centered, range; discrete as "stops" configuration. [S27]
- **Sizes:** XS (default), S, M, L, XL. [S27]
- **Orientation:** horizontal (default), vertical. [S27]
- **Options:** inset icon, stops, value indicator. [S27]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Track height — XS / S / M / L / XL | 16 / 24 / 40 / 56 / 96 | dp | S27 |
| Label container height / width | 44 / 48 | dp | S27 |
| Handle height — XS / S / M / L / XL | 44 / 44 / 52 / 68 / 108 | dp | S27 |
| Handle width (all sizes) | 4 | dp | S27, S64 |
| Track shape corner — XS / S / M / L / XL | 8 / 8 / 12 / 16 / 28 | dp | S27 |
| Inset icon size — M / L / XL | 24 / 24 / 32 | dp | S27 |
| Compose active/inactive track height (XS default) | 16 (ActiveTrackHeight/InactiveTrackHeight) | dp | S64 (Compose default) |
| Compose handle width / height (default) | 4 / 44 | dp | S64 (Compose default) |
| Compose pressed / focus handle width | 2 | dp | S64 (Compose default) |
| Compose stop indicator size | 4 (StopIndicatorSize; trailing space 4) | dp | S64 (Compose default) |
| Compose active handle padding/leading/trailing space | 6 (Space75) | dp | S64 (Compose default) |
| Compose value indicator bottom space | 12 (Space150) | dp | S64 (Compose default) |
| Colors | active track/handle primary, inactive track secondary container, stop indicator on-secondary-container (selected: on-primary), value indicator inverse-surface/inverse-on-surface | — | S27 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- States: enabled, disabled, hovered, focused, pressed. [S27]
- Handle narrows when pressed (width 2dp in Compose default) and value indicator appears; focus also narrows handle. [S27, S64]

## Behavior
- **Select & drag:** drag handle (horizontal or vertical); with stops the handle snaps to the closest stop indicator. [S27]
- **Keyboard:** Arrow keys increase/decrease by one value or stop indicator; Space + arrows increases/decreases by a larger interval or stop indicator. [S27]
- **Value indicator:** optional (configuration default: No); can appear while the handle is being pressed or dragged. [S27]
- Sliders: standard and centered sliders select one value from a range; centered starts from the middle; range sliders select two values on one slider (minimum and maximum). [S27]
- Changes take effect immediately during drag. [S27]

## Platform notes
- **Android/Compose:** `Slider.kt` / `SliderTokens.kt`; default size tokens are XS; token-only configurations have no code presets (swap the XS size tokens for the desired size). [S64] [S27]

## Sources
- [S27] Sliders — https://m3.material.io/components/sliders/overview (checked 2026-12-22; page updated 2026-07-17)
- [S64] Compose Slider.kt / SliderTokens.kt / MeasurementTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
