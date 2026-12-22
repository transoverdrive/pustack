# Search fields

An editable text field with a Search icon, Clear button, and placeholder text for searching a collection of content. [S65]

## Use / avoid
- **Use.** Use placeholder text to reinforce the search scope or teach what search can access. [S65]
- **Use.** If possible, start search immediately as the person types and refine results continuously. [S65]
- **Use.** You can display recent searches before search begins, or predictive search suggestions as a person types, to help people search faster. [S65]
- **Use.** Simplify results: most relevant first, optionally categorize. [S65]
- **Use.** Use a scope bar for clearly defined categories; default to a broader scope and let people refine. [S65]
- **Use.** Use tokens to filter by common search terms or items; consider pairing tokens with search suggestions so people learn available tokens. [S65]
- **Use.** On iOS, choose a search entry point: tab in a tab bar, toolbar at bottom or top, or inline with content. [S65]
- **Use (iOS).** Prefer search at the bottom when there is room; place search at the top when it's important to defer to content at the bottom of the screen, or there's no bottom toolbar. [S65]
- **Use.** On iPadOS, place the search field at the trailing side of the toolbar, at the top of the sidebar when filtering it, or as a dedicated sidebar/tab item for discovery. [S65]
- **Avoid.** Avoid showing search history where others might see it without a way to clear it. [S21]
- **Avoid.** Avoid putting search in a location where resizing to compact width hides it; on iPad compact views keep search where it's most contextually useful (e.g., Notes and Mail place it above the content list). [S65]

## Variants
- iOS search tab styles: Standard tab (landing page with search field and suggestions) or Button appearance (focuses field and shows keyboard immediately). [S65]
- iOS toolbar search at bottom (expanded field or button that animates into a search field above the keyboard) or top (toolbar button in the navigation bar). [S65]
- iOS inline search field: when at the top, position it above the list it searches; consider pinning it to the top toolbar when scrolling. [S65]
- Scope bar and tokens for refining search. [S65]
- iPadOS: toolbar trailing search field, sidebar-top search field, or dedicated sidebar/tab item. [S65]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Search field dimensions | use system component (HIG publishes no fixed dimensions) | — | S65 |
| iOS standard search tab | landing page with search field at top | — | S65 |
| iOS button-appearance search tab | focuses search field and shows keyboard immediately | — | S65 |
| iOS inline search placement | when at the top, position above the list it searches; consider pinning it to the top toolbar when scrolling | — | S65 |

## States
- Search field shows Search icon, Clear button, and placeholder text. [S65]
- Search tab states: standard landing page vs immediate focused field with keyboard. [S65]
- Results states: suggested searches before typing, predictive suggestions while typing, filtered results. [S65]

## Behavior
- **iOS.** Tapping the standard search tab opens a landing page; tapping the button-appearance tab focuses the field and raises the keyboard. [S65]
- **iOS.** Toolbar search expands into a field above the keyboard when tapped; top toolbar search opens a field either above the keyboard or at the top if there isn't space at the bottom. [S65]
- In a dedicated search area on iPadOS, consider focusing the field on entry, except when only a virtual keyboard is available. [S65]
- Scopes default broad; tokens can be selected and edited as a single item. [S65]

## Platform notes
- **iOS.** Choose among search as a tab, search in a toolbar (bottom or top), or an inline field; prefer bottom placement when room allows. [S65]
- **iOS.** Choose the standard tab style for suggestions/discovery; choose button appearance for quick resolution, returning to the previous tab on exit. [S65]
- iPadOS and macOS share placement patterns; if your app is available on both iPad and Mac, try to keep the search experience as consistent as possible across both platforms; account for fluid window resizing. [S65]
- macOS also has Token fields as a related component. [S65]

## Sources
- [S65] Search fields — https://developer.apple.com/design/human-interface-guidelines/search-fields (checked 2026-12-22; latest change-log entry: June 8, 2026 | Updated terminology and refined guidance for search as a tab in iOS.; page notice: 2026-06-08 Updated terminology and refined guidance for search as a tab in iOS.)
- [S21] Searching — https://developer.apple.com/design/human-interface-guidelines/searching (checked 2026-12-22; latest change-log entry: June 8, 2026 | Updated terminology and refined best practices.; page notice: 2026-06-08 Updated terminology and refined best practices.)
