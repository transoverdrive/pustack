# flow

**Owns the product's screen index (`templates/screens-index.md`). `decide` sets the requirements and skeleton of an individual screen.**

## When it applies

Run it on a direct request. In the full path, or when another playbook calls it, run it when the work adds or removes screens or changes navigation, or when there is no screen index or a screen in the work scope is missing from it (create or extend it only for that work scope). If neither applies, report the completion conditions as `N/A` with the reason.

## Minimum inputs

- The authoring-mode results of the screens that went through `decide`, and the workstream's direction

## Steps

1. **Check inputs.** If AGENTS does not declare the target screens' shipping surface, return `MISSING_INPUT`. In work where G1 does not apply and the direction is open, write without a direction. Write reverse-documented existing screens and newly added screens without `decide` results.
2. Write or extend the screen index with `templates/screens-index.md`. Settle navigation with `references/flow-ia.md` "Close and back" and screen composition with the sections of `references/ux-principles.md` that match the target. When choosing an overlay or list style, read "Overlays and notifications" and "List style" in `flow-ia.md`. For each object users create, follow creating, viewing, editing, and what happens after it ends to find missing screens.
3. For each key task, review its task paths (recovery after failure, and return after authentication, completion, or a deep link) with `references/flow-ia.md` "Task burden and return." Write where the user continues in "Key tasks" and "Deep link entry points" of the screen index, and the other results in the decisions section of the screen index or of the screen definition concerned; do not create a separate document.
4. If you changed the screen index in work that already has G2, reopen `flow`'s completion conditions. Only G2 becomes stale; G3 stays. If you added a screen, request G2 after the screen is in the screen index and its `decide`, `sketch`, and `ux-copy` are all finished.
5. Judge "Done" as `SKILL.md` "Gates and approval" describes. If G2 is in the definition and `flow` finished last among the playbooks G2 bundles, request G2 with the flow and screen inventory, copy samples, and, if screens were built first as evidence for the DS draft, their state matrix and capture matrix.

## Done

The completion conditions are the items below.

- Entry and end of the key tasks, and where the user continues after leaving the screen with the task unfinished because of failure, interruption, or authentication. A task with no such case is marked "None." Recovery within one screen, and re-entry that returns to the same screen by its address alone, need not be written
- Screen inventory
- Shipping surface of each screen
- Navigation model
- Deep link entry points

**Return:** in addition to the items in `SKILL.md` "Return," the list of screens in the work scope that have no plan part (marked new or reverse-documented), `decide` for those screens as the next action, and the status of the G2 request.
