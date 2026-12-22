---
name: ux-accessibility
description: "Checks the accessibility of web, iOS, and Android screens on the actual runtime surface, criterion by criterion, against WCAG success criteria and platform accessibility guidance, and returns the result, evidence, unchecked scope, and repair proposals for each criterion. Do not use for implementing accessibility repairs, judging legal conformance, screen design decisions, or performance measurement."
disable-model-invocation: true
---

# Accessibility check

The `skills/` and `references/common/` paths in this file are relative to the directory directly above `skills/` in this file's resolved real path. `references/a11y.md` is relative to this skill's folder.

**Checks a screen's accessibility criterion by criterion and owns the results. Does not change product files; `skills/ux-mode/SKILL.md` owns repairs to screen code, and `skills/poteto-mode/SKILL.md` owns other implementation repairs.**

## Minimum inputs

- The surfaces, screens or tasks, and states to check
- The accessibility target: for web, the WCAG level declared in AGENTS or written in the request; for native, the platform guidance
- Means of execution: a running build or URL and the driver to use (browser automation, keyboard, screen reader, simulator or device)

## Steps

1. **Check inputs.** For return codes and items, follow `skills/ux-mode/SKILL.md` "No guessing and BLOCKED."
   - If web has no target level in AGENTS or the request, do not guess; check only level A criteria and return them as non-mandatory reference results. If a level must be kept from now on, propose declaring it in AGENTS. For native, check the criteria in the platform guidance.
   - If the means of execution or the driver cannot be run, return only the scope that needs that runtime surface, and continue with the checks under "Observe" in the matching section of `references/a11y.md` that can be done without it (such as static checks of native accessibility properties).
   - If the platform baseline values declared in AGENTS do not include a native surface's touch target or minimum font size, return the recommended values in `references/a11y.md` "Touch targets and platform recommended values" as a proposal, and do not judge by them. An item with no recommended value either is `N/A`.
2. **Choose criteria.** Choose the criteria in `references/a11y.md` that fit the surface, features, and target. Also choose success criteria that are not in that document if they apply within the requested scope (language of page and parts, reading order, navigation and predictability, input modalities). A partial check states only the criteria and scope checked and does not claim conformance of the whole web product (the full-page and complete-process conditions of the WCAG conformance requirements). Do not judge legal conformance.
3. **Run.** Observe each criterion on the runtime surface it requires. For the runtime surface, follow "Observe" in the matching section of `references/a11y.md`; for native, also follow the parts of "Observe" in "Apple surfaces" and "Android surfaces" that match the criterion. Run external check tools through the product's means of execution or the current host's driver. Do not judge a criterion of one runtime surface by the results of another.
4. **Judge.** Give each criterion a result value from `references/common/testing.md` "Evidence and result reporting." A criterion whose driver is missing or could not be run is `NOT RUN` or `BLOCKED`, not `N/A`; only a criterion that does not actually apply is `N/A`. Zero automated findings, a screenshot, or reading the criteria document alone is not a `PASS`. Attach reproduction conditions and a repair proposal to each `FAIL`.

## Done

- Every criterion in the requested scope has a result and evidence (runtime surface, surface, state, observation)
- The criteria and scope not checked, why, and the resumption conditions are visible
- The tools and drivers run, with versions

**Return:** in addition to the items in `skills/ux-mode/SKILL.md` "Return," results per criterion (criterion, surface and state, result, evidence, reproduction conditions, repair proposal) and the unchecked scope. If there is a caller, pass the results in its defect and evidence record format. If there is no caller, write repairs as next actions.
