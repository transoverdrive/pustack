# Outline views

Presents hierarchical data in a scrolling list of cells organized into columns and rows; macOS only. [S49]

## Use / avoid
- **Use.** Use an outline view for hierarchical, text-based content; expose hierarchy in the first column only. [S49]
- **Use.** Use descriptive column headings (nouns/noun phrases, title style, no punctuation); always provide them in multi-column outline views; a single-column view without one needs a label or other context. [S49]
- **Use.** Consider letting people click column headings to sort. [S49]
- **Avoid.** Don't use an outline view for non-hierarchical data; use a table instead. [S49]
- **Avoid.** Not supported on iOS/iPadOS (macOS only). [S49]

## Variants
- Single or multiple columns; parent containers use disclosure triangles. [S49]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Outline view dimensions | use system component (HIG publishes no fixed sizes) | — | S49 |

## States
- Expanded/collapsed parents via disclosure triangles. Selection highlight: `[unverified]` — not stated in the checked HIG text. [S49]

## Behavior
- Expand/collapse parents; click column headings to sort; usually appears in the leading side of a split view. [S49]

## Platform notes
- **iOS, iPadOS.** Not available on iOS/iPadOS (macOS only). [S49]
- macOS only; Finder windows offer an outline view for the file system. [S49]

## Sources
- [S49] Outline views — https://developer.apple.com/design/human-interface-guidelines/outline-views (checked 2026-12-22; no dated change-log entry on page)
