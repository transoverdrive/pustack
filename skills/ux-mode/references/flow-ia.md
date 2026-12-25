# Information architecture and flow

Criteria for writing the screen skeleton, data connections, and navigation. `states.md` sets the meaning of states and recovery. Read the documentation of the product's navigation library as project material; do not make a particular framework's API part of these criteria.

## Screen skeleton

- **Information architecture:** divide the screen into sections and set their priority and grouping. Order the sections by a criterion that fits the screen, such as importance (how much a section contributes to the screen's purpose), the steps of the task, or chronological order; if criteria are mixed, each section needs a reason for its place. For a section that does not contribute to the screen's purpose or does not apply to the user's current situation, see whether it can be removed. Content required by law, safety, or product requirements is legitimate. Before adding a section or screen, first see whether removing or changing what exists would do; when adding a section, do not append it at the bottom without setting the order again.
- **Place of input:** on a screen whose main purpose is not input or editing, if an input form comes before the central information or stands out more than it, check whether there is a task-related reason. Search, filters, and quick add that do not push the central information aside are fine. If the product lets users change a value, make the edit entry point findable, and choose how editing opens by the number of values to change and the task.
- **Duplication:** when the same information or an entry point to the same action repeats, check whether there is a task-related reason for each place, and remove the places without one. Compare not only within this screen but also with the screens that follow, the other tabs of the same navigation, and floating buttons that appear on several screens. A summary and a detail with different roles, and the same action started from different tasks, are fine. When a header title and a body title are shown together and the body title alone tells where the user is and what to do, the header title is a repeat even if it is worded differently; leave it out unless a requirement needs it or it tells something the body title does not, such as the parent section, or the body title scrolls out of view on a long screen such as a table. In a flow the user goes through in order, such as onboarding, neither the flow's name nor scrolling is a reason to keep it, and that a platform usually shows a title there is not a reason to keep it. A button that only does what back or close on the same screen does also counts as a repeat. Keep an action that states a choice, such as declining consent, discarding input, or the confirm and cancel buttons for something hard to undo, and a close control that platform convention or accessibility requires.
- **Key actions:** the primary action with which the user moves the task forward on this screen, and the secondary actions. Placement is settled in the sketch; if a requirement has already set it, or the screen gets no sketch, set it here.
- **Entry and exit:** the paths into and out of this screen. Write only the connections seen from this screen; the screen index sets the overall navigation structure.
- Counterexamples: sections are stacked in the order features were added. An edit form is open at the top of a screen for checking current status, with no reason. The same start button is on several tabs with no reason. The primary and secondary actions are given the same weight. The context each entry path needs is not checked.

## Data connections

- For each dynamic area, write the field of the actual source. Write an area that has no source yet as `absent`.
- For an `absent` area, set only the shape, and do not settle values or copy as if they were facts.
- Counterexamples: settling the skeleton with example values when there is no field. A calculated value has no source.

## Close and back

- Distinguish Close from Back, and moving through history from moving to a parent level. Follow the conventions for the target platform's system back, its gestures, and how it presents screens.
- Fine: back and close return as the product contract says. Counterexample: guessing from where a screen appears whether the background is blocked or state is kept.

## Overlays and notifications

- Choose among Dialog/Sheet/Drawer, Alert dialog/Toast, and Tooltip/Popover by comparing the task, blocking of the background, input and focus, and closing and return.
- When comparing, look at three things together: whether a screen is right if it must be reopened by a link or back navigation, whether to promote it to a screen if steps grow inside the overlay, and whether enough space remains with the keyboard, long labels, and enlarged text. Do not make count rules.
- Decide modality separately from the position and form of the panel. A sheet or drawer can be modal too. Do not open a modal on top of a modal; close the first before opening the next. A single alert dialog that asks for confirmation is an exception.
- Do not assume that every popover contains interaction or that every result notification needs a confirmation dialog.
- For judgments on accessibility criteria, use `ux-accessibility` results.

## List style

- Choose between pagination and infinite scroll by comparing the task (finding a particular item, skimming to the end) and keeping the position on return visits.
- Counterexample: coming back from the detail view loses the list position, though the task returns repeatedly.

## Task burden and return

- **Burden on the normal path and after failure:** from the same start and goal, with the same user and input conditions, compare the burden of re-entry, going back and forth, waiting, and remembering on the normal path and on the path after a failure. Even if there is a recovery path, requiring input from scratch again is a counterexample. Write observation, code tracing, and estimation separately.
- **Return after authentication, completion, or a deep link:** compare with the product contract whether the user returns to the original task, the tab and list position, and the input context, and whether a finished action cannot be re-entered and run twice.
- Do not remove needed authentication and safety confirmations. Do not make blanket rules such as a cap on clicks, always returning home, or blocking back.
