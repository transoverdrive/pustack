# Badges

Badges show notifications, counts, or status information on navigation items and icons; M3 has small and large variants. [S33]

## Use / avoid
- **Use** small badges as a simple dot for unread notification/status; large badges to show a count/label (1–4 characters including `+`). [S33]
- **Use** badges inside the icon bounding box at the upper trailing edge of the icon, typically in navigation bar, navigation rail, app bars, tabs. [S33]
- **Use** the default error/on-error color mapping; custom color roles must reach at least 3:1 contrast. [S33]
- **Avoid** arbitrary badge positions or placing the badge over the icon; keep placement fixed (mirror for RTL). [S33]
- **Avoid** cutting off badge labels or letting them collide with adjacent elements; truncate as needed. [S33]
- **Avoid** large badges when they might overlap with a trailing element; either place the badge at the trailing edge or use a small badge instead. [S33]
- In navigation bars, hide the badge once the destination has been selected; when a badge indicates an unread notification, the badge is hidden once it is selected. [S33]

## Variants
- **Small badge:** no text, simple circular marker. [S33]
- **Large badge:** label text/count in a container; expands width as count grows. [S33]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Small badge corner radius | 3 | dp | S33 |
| Small badge size (height × width) | 6 | dp | S33, S64 |
| Large badge corner radius (spec) | 8 | dp | S33 |
| Large badge shape (Compose token) | full (CornerFull; 16dp pill) | — | S64 (Compose default) |
| Large badge one-digit size | 16 | dp | S33, S64 (LargeSize) |
| Large badge max character count size | 16 × 34 | dp | S33 |
| Small badge: icon top-trailing corner to badge bottom-leading corner (H×W) | 6 × 6 | dp | S33 |
| Large badge: icon top-trailing corner to badge bottom-leading corner (H×W) | 14 × 12 | dp | S33 |
| Large badge padding between badge and text container | 4 | dp | S33 |
| Max characters in large badge | 4 (including `+`) | characters | S33 |
| Colors | error / on-error | — | S33, S64 |
| Large badge label style | Label small | — | S64 (Compose default) |

## States
- Badges indicate a notification, item count, or other information relating to a navigation destination, placed on the ending edge of icons, typically within other components; in navigation bars the badge is hidden once the destination is selected, and a badge used for an unread notification is hidden once selected. [S33]
- Accessibility announcements: numbers read as values; non-counting badges announce "New notification". [S33]

## Behavior
- Static indicator; width expands with count while placement stays anchored top trailing. [S33]
- Position mirrors for RTL languages. [S33]

## Platform notes
- **Android/Compose:** `Badge.kt` / `BadgeTokens.kt`; `BadgedBox` anchors badge to content. [S64]
- **Navigation bars:** hide the badge once the destination has been selected; **unread notifications:** the badge is hidden once selected. [S33]

## Sources
- [S33] Badges — https://m3.material.io/components/badges/overview (checked 2026-12-22; page updated 2026-07-17)
- [S64] Compose Badge.kt / BadgeTokens.kt — https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3 (checked 2026-12-22)
