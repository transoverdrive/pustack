# review

**Reviews UX plans and sketches, inspects required pre-release assets, and diagnoses problems on a screen. Does not fix defects in screen code, specs, or the DS; passes them to the playbook that will. `ux-accessibility` owns judgments on individual accessibility criteria.**

## Minimum inputs

- The screen or task to review and its surface
- Plan review: the plan part of the screen definition, or the sketch
- Asset inspection: the target surfaces and assets
- Diagnosis: the screen, or a capture
- If any: the screen definition, the DS definition, the handoff record and approvals in the record location in `SKILL.md` "Return" (including earlier Epics/CRs), and earlier check results

## Steps

1. **Use and target.** Choose from below. If there are several, write the results separately.
   - **Plan review:** asks whether a plan or sketch fits the requirements and criteria before implementation.
   - **Asset inspection:** asks whether the required pre-release assets meet their specification and inspection criteria.
   - **Diagnosis:** asks what is wrong with a screen and what to fix first.

   Pass requests that ask whether an implemented screen matches its screen definition, the DS, and the approved screen to `skills/poteto-mode/playbooks/ui-conformance.md`.

   Set the target screens, tasks, surfaces, locales, states, widths, and build or commit.
2. **Read the criteria.** In "Criteria to read" below, read only the sections for what the target contains.
3. **Compare.** For a plan review follow "Six axes"; for an asset inspection, "Judging assets"; for a diagnosis, "Finding problems."
   - Write the judgments made by eye first, then add the machine check results. If you could not do it that way, say so in the report.
   - Observe implemented screens as `references/surfaces.md` "Evidence ladder" and "Capture matrix" describe, and connect evidence as "Evidence records" in the same document describes. Reuse an earlier result only when its criteria, build or commit, surface, locale, and state are the same, or when what changed does not affect that result.
   - In plan reviews and asset inspections, a finding is mandatory, and its item `FAIL`, only when you can connect an observed fact to a violation of an approved requirement or applicable criterion. A better alternative is a nonblocking finding and does not change the result. The shape of a pattern, the name of a law, or a difference in appearance between OSes alone is not `FAIL`.
4. **Pass on.** Pass on assets that do not match as "Judging assets" describes. For other findings, write the playbook that will fix them as the next action. Pass local compositions worth sharing to `design-system` as nonblocking candidates.
5. **Judgment and approval.** Judge the matching subsection of "Done" as `SKILL.md` "Gates and approval" describes. If this playbook was run in a fresh context separate from the target's author, its result is the reviewer judgment; do not add another reviewer.

### Criteria to read

| What the target contains | Sections to read |
|---|---|
| Every screen in a plan review; in a diagnosis, screens with decoration, metrics, or live indicators | `references/anti-slop.md` "Principles," "Pattern judgment" |
| Direction, brand fit, external reference material | `references/direction.md` "Sources of direction and the baseline," "Thesis," "Comparison criteria" |
| The look of placement, typography, color, images, motion; web landing and brand pages | The opening paragraphs of `references/craft.md` and the matching sections |
| Color roles, tokens, font size steps | `references/tokens.md` "Semantic roles and provisional," "Canon per surface," "Type ramp" |
| Grouping of information, options, controls, platform conventions | The matching sections of `references/ux-principles.md` |
| Skeleton, navigation, overlays, lists, return | The matching sections of `references/flow-ia.md` |
| States, feedback, input, actions that are hard to undo | The matching sections of `references/states.md` |
| Chat | `references/chat.md` (recommendations) |
| Screens where values are entered and submitted | `references/form.md` (recommendations) |
| Sign-in, signup, verification codes, password reset, consent at signup, account deletion | `references/account.md` (recommendations) |
| Price display, cart, order form, payment, payment result, subscription, order cancellation and refund | `references/purchase.md` (recommendations) |
| Lists and tables where items are scanned, searched, or filtered | `references/list.md` (recommendations) |
| Settings, notification permission request, push notifications, notification list | `references/settings.md` (recommendations) |
| Price, consent, signup and cancellation, declining, permissions, loss warnings | `references/anti-slop.md` "Deceptive pattern review" |
| Copy | `skills/ux-copy/references/copy.md` "Scope and product inputs" and the matching sections |
| Rendered screens | `references/surfaces.md` "Overflow, clipping, and overlap"; if sheets, scrolling, and the keyboard move together, "Combined observation" |
| Code and assets of an implemented screen being diagnosed | `references/surfaces.md` "UI code screen gallery," "Mock isolation," "Asset references" |
| A shared DS, two or more surfaces | `references/ds-governance.md` "Operating across platforms," "Means of checking compliance" |
| Logos and brand assets, pre-release assets | `playbooks/handoff.md` "Required assets" |
| Accessibility in a plan review | The two opening paragraphs of `skills/ux-accessibility/references/a11y.md` and the matching sections |

### Six axes

Write a result value and its grounds for each axis, and do not combine the six axes into one result.

| Axis | What to look at |
|---|---|
| Information architecture | Do the order and grouping of screens and sections, and the key actions, fit the task? |
| States | Are the reachable states and the conditions for reaching them written without gaps? |
| Task journey | Do progress from entry to completion or exit, moments of uncertainty, and return after interruption connect? |
| Form and slop | Is there evidence that hierarchy, contrast, and rhythm realize the direction, and is there no slop? |
| DS alignment | Can it be built with the DS's tokens and shared components? If there is no DS, judge by the tokens and components the plan proposes |
| Responsiveness and accessibility | Does it fit the supported widths and window changes and the accessible construction criteria? On web with no declared target level, write accessibility only as nonblocking findings |

- Something the target does not settle at its stage (transitions, recovery, visual style, and tokens in a plan part; states, visual style, and tokens in a lo-fi sketch) is not `FAIL` but `N/A` with the reason.
- For a plan that compared alternatives, check on the axis concerned that the reasons for choosing and rejecting match the grounds.
- Use the questions below when looking for grounds under "Form and slop." They are not a score or a pass criterion.
  - (Web landing and brand pages) Can the brand or product be recognized immediately in the first viewport? Is there one visual focal point? Is the page understandable by scanning only the headings? Does each section have one job?
  - (Common) Are cards really necessary? Does motion support hierarchy or input feedback (including atmosphere on web landing and brand pages)? Does quality hold up even if all decorative shadows are removed?
  - (Product screens) Do the area, state, and action remain clear when only titles, labels, and numbers are left?
- Write product and design decisions not yet made separately from the axis results, all of them, with content, owner (role), and affected scope.

### Judging assets

- Judge each asset by `handoff` "Required assets" and the specification and product-specific inspection criteria written in the DS definition's tokens.
- For assets that pass (except assets the user decided to leave as they are), change the status in the DS definition's tokens "Required assets" to "inspected," unless only a report was requested.
- Pass on each asset that does not match: to `realize` if screen code is the cause, to `skills/poteto-mode/SKILL.md` for asset file size, format, and build settings, and to the asset owner (the user if unknown) for original artwork, with the specification needed. After the fix, rejudge only that asset.
- Only the user decides to leave an asset as it is; write that decision in the record location in `SKILL.md` "Return," and write that asset as `PASS` along with that record. Do not close this way a violation of a product hard gate or a `FAIL` from a live or specialist check the project requires.

### Finding problems

| Question | What to look at |
|---|---|
| Does the user know what is happening now? | Do processing, completion, and failure show their real state, and is there a next action? |
| Does the wording make sense to the user? | Do terms match the product glossary and the user's own words, and are internal codes kept out of sight? |
| Can the user go back? | Do the actual results of cancel, close, and back match their names, and is input kept? |
| Do the same things look the same? | Do the same meanings and actions have the same name, place, and result? Differences in platform conventions are fine |
| Are mistakes prevented and fixable? | Do actions that are hard to undo have suitable protection? Is invalid input pointed out with how to fix it, and are entered values kept, including the wrong one (except values cleared for security)? |
| Can the user avoid memorizing or repeating? | Can earlier choices, information to compare, and help be seen where they are needed? Do frequent tasks avoid unnecessary re-entry and back-and-forth? |
| Does what matters come first? | Are the information and actions the task needs not pushed aside by decoration or less important things? |

- Look within the requested tasks and screens. If you can see the real behavior, carry the task through to the end. Perform actions whose results are hard to undo, such as orders, payments, deletions, and messages to other people, only in a test environment or with a mock. If neither is available, stop just before the action and record the rest as not verified.
- Write observed facts, estimated impact, and what you could not confirm separately. If you only saw captures, make no claims about transitions and recovery; if there is no usage data, make none about frequency and success rates.
- For each problem, write its location, the observation, the criterion it runs into, the affected task, reproduction conditions, and the direction for improvement.
- Set priority by the blocked task, the burden of recovering or working around, and the conditions under which it recurs, and write those grounds. Do not score or average.
- For accessibility, use valid `ux-accessibility` results if there are any; otherwise write that a check is needed. Write DS defects only as change candidates.

## Done

The completion conditions are the items below for the requested use; for an asset inspection, machine is among the judges. Do not write a plan review's result as verification of the implemented screen, or any use's result as verification with real users or as the user's approval.

### Plan review

- Results and grounds for the six axes
- Decisions not yet made

### Asset inspection

- For each asset, the result and grounds, and the assets passed on and where

### Diagnosis

- Observation separated from estimation, problems with reproduction conditions, priorities with grounds, direction for improvement, and the scope not confirmed. The work is done when the report is complete, even if problems remain.

**Return:** in addition to the items in `SKILL.md` "Return," the use, the target build or commit, mandatory and nonblocking findings, and the assets and candidates passed on.
