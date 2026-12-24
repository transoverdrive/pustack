# Lists, search, and filters

This document is a set of recommendations. It is not a hard gate or a principle: do not record a `FAIL` or a required finding only because something does not match it; record a non-blocking finding at most. If the product decided otherwise, follow that decision and do not raise a finding. Sentences written as plain statements are recommendations too. The criteria in other documents this one points to are not weakened, and breaches of them are judged by those documents.

Applies only to screens where the user scans many items, searches for them, or narrows them by conditions (product lists, post lists, search results, admin tables). It does not apply to short lists with fixed items such as menus and settings, lists for choosing a value in a form (country, date), summaries that show only the latest few items such as dashboard cards, or messages in a chat. What can be searched, which filters and sort orders to offer, and how ranking is decided are product decisions, so do not set them anew on the screen. This document does not judge whether a screen meets the law. List what needs checking as open, ask the owner to confirm it, and go on with the screen work.

## List

- **How to continue the list:** choose by the comparison in `flow-ia.md` "List style." If it is not decided, propose page numbers or "Show more" (「더 보기」) for lists where the user looks for or compares particular items and for admin tables, and loading more on scroll for lists browsed without a particular goal. When more loads on scroll, keep what is below the list (footer, contact) reachable.
- **Count:** show the total for results that were searched or filtered. If the exact number is not known, do not make it up; write only what is known, as in "100 or more" (「100개 이상」). With "Show more," also show how many are being shown now.
- **Coming back:** when the user returns from a detail screen, the position, search term, filters, and sort order are as they were (`flow-ia.md` "Task burden and return").
- **Loading more:** if the next items fail to load, keep the items already shown and let the user load again at the end of the list. When there are no more, say that this is the end. If new items appear while the user is looking, do not push the position; tell the user, as in "3 new posts" (「새 글 3개」), and show them when it is pressed.
- **Items:** pressing an item opens its detail; other actions, such as saving or adding to the cart, have their own place to press. Do not leave any action available only by swiping; make the same action available in the detail screen or a menu.
- **Sold out and closed:** mark items that are sold out or closed so that the user knows before pressing them. Whether to remove them from the list or move them to the end is a product decision. If it is not decided, propose keeping them and moving them to the end.
- Fine: the user scrolls past about 30 products, opens a detail screen, and comes back to the same product. Counterexamples: every return goes to the top. New items push the footer away as the user tries to press it. A new post slips in while the user is reading and the position shifts.
- Observe: load more several times and then visit a detail screen and return, cut the connection while loading, and go down to the last item.

## Search

- **Search field:** let the user know what can be searched. Keep the field and the search term on the results screen so that the user can revise it, and provide a button that clears it at once. If only part of the product is being searched, show that scope and let the user widen it to everything.
- **When to search:** it is recommended that a search within the list being viewed filters right away as the user types, covering items not loaded yet as well, and that a search across the whole product shows suggestions while typing and goes to the results when the user presses Enter, the search button, or a suggestion. Do not search on an Enter pressed while a Korean character is being composed. If the results of an earlier search arrive late, they do not replace the results for the current term.
- **Suggestions:** show only as many as can be taken in at a glance; 4 to 8 on narrow screens and up to 10 on wide screens are recommended. Make search term suggestions distinguishable from items that open directly.
- **Recent searches:** if the product stores recent searches, show them when the search field is pressed, with a way to delete them one by one and all at once. A way to turn storing off is also recommended.
- **Corrected searches:** if a typo was corrected or a similar word was used instead, say above the results what was searched, and give a way to search exactly what was typed. If it is not certain that the correction is right, do not change the term; only suggest it, as in "Did you mean ○○?" (「혹시 ○○을 찾으세요?」).
- **No results:** show what was searched, and tell apart whether the search term or a filter in effect is the cause. If it is the filter, offer a button that clears the filters; if it is the term, suggest checking the spelling or using a broader word. If it cannot be told which, provide both. If recommended items are shown instead, say that they are not search results. For wording follow `skills/ux-copy/references/copy.md` "Empty states," and for telling this apart from a failed query, `states.md` "State candidates."
- Fine: a search for 「운동와」 (a typo of 「운동화」, sneakers) shows "Results for 운동화" (「운동화로 찾은 결과예요」) together with "Search for 운동와" (「운동와로 찾기」). Counterexamples: while the user types 「서울」, the results for 「서우」 arrive late and replace the current ones. A screen with no results shows only recommended products, and the user takes them for matches.
- Observe: type Korean quickly and press Enter, change the term on a slow connection, search with a typo and with a term that has no results, and delete recent searches.

## Filters and sorting

- **When to apply:** with one or two kinds of filter, fast results, and a list that stays visible while choosing, apply each choice right away. If there are several kinds, results are slow, or the filter screen covers the list, applying everything at once with a button after choosing is recommended. If the number of results is known before applying, write it on the button, as in "Show 128 items" (「128개 보기」). Closing without pressing the button applies nothing. Do not mix the two ways within one sheet or panel. Sorting and removing applied conditions above the list may still take effect right away.
- **Applied conditions:** even with the filters closed, show above the list what is in effect, with a way to remove conditions one by one and all at once. If they are collapsed for lack of space, show the number in effect on the filter button.
- **Choosing several:** showing items that match any of the choices within the same kind, and items that match all of the different kinds, is recommended. If the product filters differently, make that clear on the screen.
- **Choices with no results:** for a choice that would give 0 items, let the user know in advance with a count or by disabling it. If it is disabled, give the reason as in `states.md` "Processing and feedback."
- **Sorting:** if the order can be changed, always show the current order. Relevance is the recommended default for search results. If the name alone does not tell the basis, as with "Recommended" (「추천순」), let the user see right there what it is based on.
- **After a change:** when a filter or the sort order changes, apply it to the whole result again and show it from the first item. The filter the user is choosing in does not move. While waiting for new results, do not present the earlier results as the new ones (`states.md` "Processing and feedback").
- **Keeping conditions:** opening with the same conditions after a refresh or from a shared link is recommended. When the user comes in anew later, starting without the conditions they did not save is recommended.
- **Ads:** mark each item whose position was raised for an advertising fee as "Ad" (「광고」), and do not call an order that mixes in ads only by the name of another basis, such as "Lowest price" (「낮은 가격순」). Judge layouts that hide ads as results by `anti-slop.md` "Deceptive pattern review."
- Fine: while the user picks three conditions in a sheet the button changes to "Show 128 items," and pressing it shows the three conditions above the list. Counterexamples: a filter set last week is still in effect with no sign of it, and the user thinks the products are gone. Only the 20 items now shown are sorted.
- Observe: apply several conditions and remove them one by one, bring the results to 0, change the order, and try refresh and back.

## Tables and selecting several

- **Table:** in the first column, put a name that tells what the row is. Align numbers compared by size, such as amounts and quantities, to the right and everything else to the left. If the table is longer than the screen, keep the header fixed; if it overflows sideways, keep the first column fixed. On narrow screens, stack each row vertically as a group when rows need no comparison, and let the user scroll sideways when they do.
- **Selecting:** once at least one item is selected, show together how many are selected, what can be done, and a way to cancel the selection.
- **Select all:** say in words whether it covers only the items on the current page or loaded so far, or the whole result. Selecting only the former first, and having the user press "Select all 1,240 results" (「결과 1,240개 모두 고르기」) separately, is recommended. Items created after the whole result was selected are not included.
- **When conditions change:** if changing a filter or page after selecting hides selected items, clear the selection or say how many selected items are not shown.
- **Result of a bulk action:** if only some succeed, say how many succeeded, and which did not and why. Tell items whose result is unknown apart from failures, and let the user retry only the items that may be retried (`states.md` "Processing and feedback"). For protecting actions that are hard to undo, follow `states.md` "Protecting risky actions."
- Fine: after selecting 20 items, the whole result is selected only when "Select all 1,240 results" is pressed. Counterexamples: the user presses select all and deletes, and pages that were not shown are deleted too. 3 of 100 items failed, but it only says "Done" (「완료」).
- Observe: with test data, try select all, changing a filter after selecting, and a partial failure.

## What to have confirmed

When the product is offered in Korea, ask the owner to confirm only what applies to the screen: whether advertising fees affect the order and how that is marked, and how products that cannot be bought are kept in the list.
