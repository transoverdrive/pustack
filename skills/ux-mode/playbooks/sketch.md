# sketch

**Turns the skeleton `decide` set in words into a black-and-white wireframe (lo-fi prototype), settling placement on the screen, relative size, and visual hierarchy and showing the skeleton's entries and exits as flow arrows. It owns the "Lo-fi sketch" field of the screen definition. `decide` owns what the skeleton contains, and `realize` owns realizing the hi-fi screen in the shipping stack.**

## Minimum inputs

- The target screen's plan part (skeleton, state candidates, data connections); for a direct request with no plan part, the purpose and task of the screen as written in the request
- The target screen's shipping surface

## Targets

When G1 is in the definition, the targets are the screens `decide` set as new or skeleton change. Skip condensed and reverse-documented screens, whose skeleton stays. If there are no targets, set the completion conditions to `N/A` with the reason and do only step 6. For a direct request, the targets are the requested screens.

## What lo-fi contains

| Include | Leave out |
|---|---|
| Section blocks with their placement and relative size | Any color other than grays, one solid accent color, and the annotation color |
| The skeleton's real labels (titles, actions, field names). For copy the skeleton does not have, use temporary copy of similar length and mark it "temporary." Among those, write titles, actions, and field names by the copy criteria in the "Skeleton" row of `decide` step 3. `skills/ux-copy/SKILL.md` sets the final copy | Typeface choices, real components, DS tokens, lorem |
| The difference in visual weight between the primary and secondary actions | Real data. Give values only their shape, and only a place for `absent` areas |
| Flow arrows: they start at the element that triggers the action and carry its text, or a verb label when no element triggers the step. The main path is a solid line and alternative paths are dotted. Draw a change within the same screen, such as an overlay, as a step of its own. Paths that enter from outside the board, such as app launch or a deep link, start at an "outside" marker | Images. Leave an empty box |
| Annotations: numbered markers and notes in a color different from the accent, stating decisions and open questions | Progress text such as gate status or awaiting approval |
| The shipping surface's screen size | State implementation, motion |

## Steps

1. **Questions.** Write the questions the skeleton could not settle in words and only placement can answer (e.g. whether the primary action goes at the top or is pinned at the bottom, whether the list and filters sit side by side). If there are no questions, make one option.
2. **Build.** Work in the sketch location: the folder AGENTS declares, or else `sketches/` in the screen definition location. Every session uses this one folder from the first draft, so that all sketches build up in one gallery. In a git worktree, a relative location means the folder in the main checkout (the first entry of `git worktree list`). Write links between sketches and screen definitions as they will be once merged there. Use a scratch path only if neither is declared, and propose a sketch location for AGENTS in the return.
   - If the folder already has a board for the target screens at that screen size, change that board. If a "Lo-fi sketch" field already links to it, keep its adopted option first and add the new design as another option even if there are no questions; move it to the front only when it is adopted. Otherwise copy `templates/sketch-board.html` there under a name for the group of screens. Fill in its two CONTENT blocks (single static HTML file).
   - If the folder has no `index.html`, copy `templates/sketch-index.html` as `index.html` and list every board already in the folder in `BOARDS`. Add the new board's file name to `BOARDS`.
   - Other sessions may be working in the folder. Change only the boards of your target screens and their lines in `BOARDS`, and read `index.html` again right before changing it. If such a board has uncommitted changes you did not make, ask the user before changing it.

   Use the template's switch button and board features instead of building them. For how to build it, follow only steps 3–5 of `skills/poteto-mode/playbooks/prototype.md` (throwaway build, switching between options, observing the surface), but build in the sketch location instead of its scratch directory. Lo-fi is a set stage, so build it even when there is no decision question. Do not run it in the shipping stack. Write every entry and exit of the target screens in `FLOWS`, and in each action's `data-go` write the `FRAMES` key of the next frame. If the frame before is not where back really goes, give `bar` the destination. When there are too many flows or screens to scan at once, group them in `GROUPS`. Make one board per screen size and write the size in `BOARD.title`. Set placement and hierarchy by the criteria below.
   - `references/flow-ia.md` "Screen skeleton." For a direct request with no plan part that chooses close and back, an overlay, or a list style, read that section too.
   - `references/ux-principles.md` "Self-evidence and scanning," "Grouping and emphasis," and "Placement and reach." If there are options or advanced settings, "Cognitive load and choice" too.
   - `references/craft.md` "Layout, density, and rhythm"
   - `references/anti-slop.md` "Principles," and the rows of "Pattern judgment" that show up in placement (wrapping in cards, grids, hero composition, metric strips, decoration that looks like a control)
   - For a chat screen, whichever fits the conversation in `references/chat.md`: "Grouping and telling senders apart" (except color and reading aloud), and saying it is an AI and the empty conversation in "AI answers"; for a screen where values are entered and submitted, `references/form.md` "Questions and layout" and "Multiple steps"; for a screen for sign-in, signup, verification codes, password reset, consent at signup, or account deletion, what concerns layout in the matching sections of `references/account.md`, leaving out states such as failure and expiry; for a screen for price display, cart, order form, payment, payment result, subscription, or order cancellation and refund, what concerns layout in the matching sections of `references/purchase.md`, leaving out "Processing," "When the result is unknown," and "Declined and cancelled" in "Payment result"; for a list or table screen where items are scanned, searched, or filtered, what concerns layout in the matching sections of `references/list.md`, leaving out "No results" and failed loading; for a screen for settings, a notification permission request, push notifications, or the notification list, what concerns layout in the matching sections of `references/settings.md`, leaving out "When saving fails," "After refusal," "When off on the device," and "Turning back on" unless that state is what is being worked on (all recommendations)
3. **Compare.** If there are questions, put 2–3 options behind one labeled switch button. Options differ only in how they answer the questions. Judge them by the same criteria as step 2. When there are several options and none is adopted yet, make the recommended one the adopted one.
4. **Observe.** Follow every flow of each option by clicking, once with the browser window at a phone width and once at a desktop width. Capture each option at each screen size of the shipping surface, and capture each flow at its full width too, widening the window until the whole row is visible. Do not run the capture matrix or accessibility checks. Before showing the sketch to the user, including partway to hear opinions, list from the sketch as drawn, for each state, the header title, the body title, and every action (including back, close, tabs, and rows that move on when tapped) with its result. Compare the list with the skeleton, if there is one, and with "Duplication" in `references/flow-ia.md` "Screen skeleton," and take out any action the user has no reason to need in that state. Also check that the same kind of choice moves on in the same way; a difference with a reason is fine, and a screen that asks the user to confirm a preselected default keeps its separate next action. Fix what does not hold before showing it.
5. **Record.** If drawing shows that the skeleton must change, return to `decide` and fix the plan part first.
   - **Saving.** Keep one HTML file per board in the sketch location, and link the "Lo-fi sketch" field to that screen in the board (`<path to the board>#<screen_id>`), one link per screen size. Opening the board shows the adopted option first; options that competed to the end stay behind the switch button in the same file, and reasons for rejection go in the decisions section. Do not keep options dropped early. For a direct request, keep only the option the user chose among those made for it, and if there is no plan part, return the path of every sketch instead of linking a field.
   - **Prototype gallery.** All sketches can be found on one screen, `index.html` in the sketch location. It lists only the board files and reads the rest from the boards each time it opens. Keep `docs` in each board to the screen definitions that exist. If `index.html` was made another way, replace it with the template and list every board in the folder. If it cannot read an older board, move that board's CONTENT blocks into the current template under the same file name, so that links to it keep working, and take out of `notes` any instructions for features the template no longer has.
   - **Replacement.** When the skeleton changes and a new sketch is adopted, change the link. If that leaves a board no screen points to, delete it and its line in `BOARDS` if it is in the repository history (after approval when G1 is in the definition); look at past sketches in the history. For a board that is not in the history, including a draft that was given up, ask the user before deleting it.
6. **Judgment and approval.** Judge "Done" as `SKILL.md` "Gates and approval" describes. If G1 is in the definition, there is a direction or screen that needs it, and `sketch` finished last among the playbooks G1 bundles, request G1 with the request contents of `decide` step 4 plus the sketches made and their captures, and follow `decide` step 4 for the records after approval. If the user picks a different option at G1, change the adopted option.

## Done

The completion conditions are the items below. For a direct request with no plan part, instead of field links and agreement with the skeleton, check that the sketch covers the purpose and task in the request.

- For each target screen, the adopted sketch is linked in the "Lo-fi sketch" field
- Every adopted sketch opens from the prototype gallery, and neither the gallery nor any board shows a warning
- The sketch matches the skeleton: it contains every section, grouping, action, entry, and exit of the skeleton and adds no section or action the skeleton lacks
- Nothing listed under "Leave out" in "What lo-fi contains" is present, and copy the skeleton does not have is marked "temporary"
- There is a sketch and a capture for each screen size of the shipping surface
- The flow board shows every entry and exit of the skeleton as an arrow
- Every flow of each option can be followed to its end by clicking
- In each state, every action has a reason the user needs it there, and no title, information, or action repeats without a reason under "Duplication" in `references/flow-ia.md` "Screen skeleton"
- Shrunk to thumbnail size, the sections and the hierarchy of primary and secondary actions still read, and the starting point of the task can be found from the title, labels, and primary action alone
- None of the placement slop patterns checked in step 2 is present
- If options were compared: the questions, how the options differ, and reasons for rejection

**Return:** in addition to the items in `SKILL.md` "Return," the sketch paths, the questions and recommendation, captures per surface, what must change in the skeleton (if anything), and the status of the G1 request.
