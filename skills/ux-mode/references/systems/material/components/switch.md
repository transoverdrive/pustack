# Switch

Switches toggle the selection of an item on and off; they are the best way to let people adjust settings and standalone binary options. [S28]

## Use / avoid
- **Use** switches to toggle a single item on/off or immediately activate/deactivate something; best for settings and standalone/verbose options in a list. [S28]
- **Use** an inline label describing what the switch controls; supporting text may use on-surface-variant. [S28]
- **Use** the optional handle icon only when it clearly communicates on/off (for example checkmark/X). [S28]
- **Avoid** switches for opposing options (use a connected button group) or multiple options requiring save (use checkboxes). [S28]
- **Avoid** using a switch as a button or replacing radio buttons for a single choice from a list. [S28]
- **Avoid** putting label text inside the switch; use an icon instead. [S28]
- **Avoid** applying density by default; see a11y.md. [S28]

## Variants
- **Without icon**, **icon on selected switch**, **icon on selected and unselected switch**. [S28]
- **Handle states:** unselected handle 16dp, selected handle 24dp, pressed handle 28dp; with icon handle 24dp. [S28]
- **Colors:** track surface container highest/unselected outline, selected primary; handle outline/on-primary; icon on-primary-container/surface container highest. [S28]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Track height | 32 | dp | S28, S64 |
| Track width | 52 | dp | S28, S64 |
| Track outline width | 2 | dp | S28, S64 |
| Track shape | full | — | S28, S64 |
| Handle height/width — unselected | 16 | dp | S28, S64 |
| Handle height/width — selected | 24 | dp | S28, S64 |
| Handle height/width — pressed | 28 | dp | S28, S64 |
| Handle size with icon | 24 | dp | S28 |
| State layer size | 40 | dp | S28, S64 |
| Icon size — selected / unselected | 16 / 16 | dp | S28, S64 |
| Adjacent label text color | on-surface | — | S28 |
| Touch target / accessible target size | see `skills/ux-accessibility/references/a11y.md` | — | not duplicated |

## States
- States: enabled, hovered, focused, pressed, disabled. [S28]
- On tap/drag or click, handle size grows (28dp pressed) as interaction feedback. [S28]
- Focus indicator secondary; state layer shape full, size 40dp. [S64]

## Behavior
- **Tap or drag:** toggling slides handle to opposite end of track; action takes effect immediately. [S28]
- **Keyboard:** focus lands directly on the switch handle; Space or Enter toggles on/off; Tab moves focus to handle. [S28]
- **Accessibility label:** when implemented correctly, the switch's accessible label uses its adjacent label text. [S28]
- **Hover:** hover area grows as visual cue; click grows handle. [S28]

## Platform notes
- **Android/Compose:** `Switch.kt` / `SwitchTokens.kt`; `SwitchDefaults.IconSize = 16.dp`. [S64]
- **M3 changes:** taller/wider track, new color mappings, optional icon in handle. [S28]

## Sources
- [S28] Switch — https://m3.material.io/components/switch/overview (checked 2026-12-22; page updated 2026-07-17)
- [S64] Compose Switch.kt / SwitchTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
