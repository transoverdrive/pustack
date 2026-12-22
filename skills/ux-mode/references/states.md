# States

## State candidates

- As state candidates, choose only the states each screen can reach. Do not require the same list for every screen. If you cannot tell whether a state is reachable, keep it as a candidate and write the condition for reaching it as open.
- Default candidates: empty, loading, partial, error, success.
- Candidates to add only when actually reachable: first run, permission denied, offline, slow network, IME composition, long text, enlarged text, session expiry. `ux-accessibility` sets the criteria for enlarged text.
- **Axes of the empty state:** distinguish the data result (actually 0, 0 from search, 0 from a filter), the context of use (first run, right after deletion, everything done), and the access condition (no permission, locked by plan). Axes can overlap. Do not turn not queried, no permission, or unknown into 0 results.
- **Few records:** for an area that gains meaning only as records build up, such as a trend, an average, or a comparison, keep the state of too few records as a candidate even when the count is not 0. In that state, do not show a trend, average, or comparison from too few records or label the result as such; show just the current value under an accurate name, hide the area, or say that there are not enough records instead of showing a result. Do not set the required number of records in the UI; return it as a product decision.
- **Only when the feature actually exists:** open these as candidates only when the product has that feature and contract: leaving with unsaved changes, autosave, session expiry and extension, returning to work, concurrent edit conflicts, and stopping generation, partial results, and regeneration. Do not use the UI as a reason to newly set how saving works, session policy, conflict resolution, or the meaning of retry; return it as a product decision.
- **Permission requests and session checks:** check that a permission is asked for in the context of the action that needs it. While checking whether the user is signed in, keep the screen in a checking state; do not show the sign-in screen first and then replace it. When to require sign-in and what can be skipped are product decisions.
- Fine: an actual query with 0 results offers a possible next action. Counterexample: asking for a permission as soon as the app opens, with no reason the user can tell.
- Observe: compare each candidate's condition for being reached with the data source, permissions, and error contracts.

## Reachability, transitions, and recovery

- For each state, find in the product's data, permission, and error contracts the condition that actually reaches it, what is shown and what can be done in it, the transitions in and out, and the recovery path back after failure or interruption. Do not delete candidates that are not reached; leave the reason they do not apply.
- If a recovery path is needed but the contracts do not set one, do not set it in the UI; return it as a product decision.
- Fine: retrying after a failed query runs the query again with the same conditions and goes to the default state on success. Counterexamples: the only way out of an error state is restarting the app. Writing offline sync that is not in the contract as a recovery path.
- Observe: on the shipping surface, actually reach each state and follow its transitions and recovery.

## Preserving input

- Check that the values and selections the user entered remain after an error, failed validation, or interruption. Values that must be cleared for security (passwords, one-time codes, and the like) follow the product contract.
- Fine: after a failed server validation, other fields keep their values and only the failed field is marked. Counterexamples: one field's error empties the whole form. Input disappears on going back and returning, though the task requires going back and forth.
- Observe: actually cause the failure, then check whether the input values remain. Judge the burden of re-entry across the whole task with `flow-ia.md` "Task burden and return."

## Processing and feedback

- Check that the feedback right after input changes to the actual processing result (completed, failed, unknown). Distinguish saving, completed, failed, and unknown from stopped, cancelled, and rolled back, and do not conclude that a partial result is complete.
- Choose among a progress indicator, spinner, skeleton, and optimistic display by whether the remaining amount is known, whether a screen is loading or work is being processed, whether the layout of the result is known in advance, whether failure can be recovered, and the conditions for duplicate execution. If the total is unknown, do not make up progress. Use optimistic success and retry only when the product contract allows them. Do not use a number such as 400ms as a global threshold.
- For an action that cannot be pressed because a condition is not met, say in place what is missing. If you cannot say it there, do not leave it disabled; show the reason after it is pressed.
- Fine: the processing notice changes to the actual result, and when the response is unknown, the screen says so and how to check. Counterexamples: showing completion when the response is unknown. Offering a retry button without knowing the side effects. A cancel button that does not actually stop processing.
- Observe: compare the source of the state with the screen before and after the action. Actually cause a slow response, a failure, and no response.

## Accepted input formats

- Accept only differences in spaces and separators that the product allows and whose meaning is clear. Do not normalize or loosen validation by guessing the meaning of passwords, IDs, dates, amounts, or names. Return formats the contract does not set to the owner.
- Fine: accepting allowed phone number separators (spaces, hyphens). Counterexamples: interpreting an ambiguous date in an arbitrary order. Guessing at and converting the commas and periods in an amount.
- Observe: feed boundary input to the product's parser and formatter and compare the results.

## Protecting risky actions

- For an action that is hard to undo, weigh the size of the damage, reversibility, whether recovery is actually possible, the likelihood of mistakes, and the burden of operation, and choose among undo, confirmation, and review and edit. Do not fix an order by risk level alone, and do not make general rules such as a confirmation dialog on every click or deliberately placing destructive actions far away.
- Check that what is selected or focused first in the confirmation step is not the risky action. If platform convention differs, follow that convention.
- Type to Confirm and Hold to Confirm are candidates only when the conditions of the product, platform, keyboard, and assistive technology fit. `ux-accessibility` judges accessibility criteria (WCAG 3.3.4 and the like); this review does not replace that.
- Fine: undo for a deletion that can actually be recovered. A step to review and edit the details before an action that cannot be undone, such as payment. Counterexamples: showing undo when there is no recovery feature. Showing the same confirmation every time so that people press it out of habit.
- Observe: actually run the protection and check that recovery works and that the confirmation step shows the target and result of the action.
