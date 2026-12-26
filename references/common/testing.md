# Common testing methods

Read when designing, running, or reporting tests, and for static checks. TDD applicability and sequence follow `skills/tdd/SKILL.md`. This file sets check results (`PASS`/`FAIL`, `N/A`, `UNVERIFIED`, `WAIVED`) and the order for folding several results into one; `references/common/review.md` "Status vocabulary" sets review verdicts (clean/`FAIL`) and shared states (`BLOCKED`/`NOT RUN`). Do not convert check results into review verdicts automatically.

## Ownership boundaries

| Owner | What it decides |
|---|---|
| `skills/tdd/SKILL.md` | Whether to use TDD, and when used, the order: failing test first → minimal implementation → the same test passing |
| This file | Test design, reuse of existing tests, isolation/mocks/fixtures/async, required static checks per stack, live and performance observation, before-and-after comparison, verification size and evidence reuse, evidence and result reporting, proposals to create or maintain project verification skills, the common method for migrating test guides |
| Project canonical sources | Required checks per change, coverage figures and denominators, product-specific scenarios, domain expectations, release and live conditions, approved exceptions |
| Project code, config, and runner | Actual commands and where they run, environment loading, DB/fixture/mock setup, collection and filtering, locks and cleanup. The agent confirms these from current source and relevant runs |
| AGENTS | Where the project-specific criteria, commands, and environment above live and when they apply, project exceptions, and links to this file and tdd |

- Link common methods and verification-skill bodies where they live instead of copying them into project documents. Do not copy runner facts into AGENTS or guides.
- Do not promote one project's coverage, scenarios, DB, fixtures, mocks, parallelism, release checks, or commands to common defaults. The table in "Static checks" is the only exception.
- When source behavior differs from an approved obligation, do not treat the code as correct; return it to the obligation's owner.
- Applying these methods does not require a separate test guide (TESTING.md), profile, manifest, or certification file.

## Test design

- **What to check.** For each changed behavior, decide normal, boundary, counterexample, and failure cases. Check observable behavior; when only internal structure changes, the tests must keep passing.
- **Independent expectations.** Take expected values from primary evidence such as the original requirements, policies, and contracts. Do not reproduce the current implementation in a test or copy current code output as the expectation. Without evidence, return it as open instead of inventing one.
- **Reuse existing tests.** Before writing new tests, check whether existing tests actually protect the behavior and its boundaries. A similar name or covering the same file does not count as protection.
- **Assertions.** Do not change a test to fit a wrong implementation. Weaken an existing assertion only when the expected behavior has really changed and the reason is clear.
- **Check scope.** Choose the narrowest check that can run. Keep regression tests focused on the bug and avoid broad fixture changes or unrelated coverage growth. When a broader failure class shows up, land the focused regression path first, then consider adjacent coverage. Do not write tests that will be deleted right after proving something.

## Isolation, mocks, fixtures, async

- **Mocks and integration.** Mock only boundaries the product already has, such as external services, network, and time. Do not write tests that only check mock behavior. Do not add product APIs or branches just for tests. Understand the real dependency's side effects and data shape before mocking it. Synthetic data that stands in for the product's own output, such as rows fed to a comparator or a verification tool, takes its leaf values (null, enum values, field names) from real output or the producer's types, with the source recorded, not from assumption. Do not postpone a needed integration test and call unit tests alone a pass.
- **Fixtures and DB.** Setup and cleanup follow the project's canonical source and runner.
- **Async and state.** Wait for an observable completion condition instead of a fixed delay. Control time and global state so results do not vary between tests. Make flaky tests deterministic where possible and record the signal being stabilized.
- **Version evidence.** Confirm library and tool behavior against primary documentation matching the installed version and lock or pin. When the version does not match or the documentation could not be checked, record it separately as `UNVERIFIED`.

## Verification when TDD is not selected

Not choosing TDD under `skills/tdd/SKILL.md` "Applicability" does not waive verification. Choose the runnable method closest to the change: a real reproduction command, relevant existing tests, a narrow script, browser automation or snapshot comparison, observation of a screen, CLI, or API, log checks and assertions, or a focused integration check. If you could not get pre-change failure evidence, report that, why, and the check you used instead. Do not force failing tests for moves, documents, or exploratory sketches that do not change meaning.

## Static checks

The lint and type checks required for work that changes code. In a proof language, the build and the empty-proof check are also part of them. They do not replace tests or live observation.

| Stack | Required checks | Default tools | Language server for navigation (when available) |
|---|---|---|---|
| Python | lint, type check | `ruff check`, `mypy` | Pyright |
| TypeScript (React, Next.js, React Native, Electron, Node) | lint, type check | `eslint`, `tsc --noEmit` | typescript-language-server |
| Astro | lint, type check | `eslint`, `astro check` | Astro language server |
| Lean 4 | build (warnings count as failure), lint, empty-proof check | `lake build --wfail`, `lake lint`, `#print axioms` | Lean language server |

- **What to run.** Follow the checks and exceptions the project declares first. For a check the project does not declare, find the stack of the code you changed in the table and run it with the command configured in the repository (scripts, Makefile, CI). If there is no such command, run the tool found in the project's dependencies or configuration directly. It counts even if it is not the table's default, as long as it does the same job, such as `pyright` instead of `mypy`. A tool that is not in the repository's configured commands, the project's dependencies, or its configuration does not count as adopted, even if it is installed on the current computer or in another project. For a stack not in the table, run the checks configured in the repository. A format check is required only when the project sets it.
- **Empty-proof check.** In a proof language, a passing build alone does not mean the proofs are finished. Print and check the axioms that the key theorems depend on (the theorems the project names or, if it names none, the ones this work relies on as evidence of completion). In Lean, run the build after the last code change, then write `#print axioms <theorem name>` in a temporary file that imports the module containing the theorem and run it with `lake env lean <file>`. Without the build, you get the axioms of the old build. The command is part of Lean, so run it even if the repository does not configure it. If `sorryAx` appears, it is `FAIL`. The project decides which axioms are allowed. If it has decided, any other axiom is also `FAIL`; if it has not, report the axioms as a list. The command exits successfully even on `FAIL`, so judge by reading the output.
- **Lean lint setup.** If the repository has no configured lint command, run `lake check-lint`. If it succeeds, run `lake lint`; if it fails, treat the lint tool as not adopted. When proposing adoption, offer `builtinLint = true` in the Lake configuration (Lean's built-in lint) or a lint driver (a lint program the project chooses).
- **When and how much.** After the last code change, check the full scope the command is configured for. Do not narrow it to changed files, because type errors also appear in files you did not touch. Zero checked files is not a pass. If the root `tsconfig.json` has only `"files": []` and `references`, `tsc --noEmit` passes without checking any file, so use `tsc -b --noEmit` or point to each config file. `lake build` checks only files that the default build targets import, so if a file you changed is not among them, also build that module by name (`lake build --wfail <module>`). For code that workers changed, main runs the checks on the combined state before completion, whether or not the workers ran them.
- **Errors that were already there.** Compare with the state before the change and leave no new errors. Report existing errors separately and leave fixing them to separate work.
- **How to pass.** Fix the cause. Do not add suppression comments (`noqa`, `type: ignore`, `eslint-disable`, and so on), turn off rules, or shrink the checked scope just to pass. Use autofix only on files you changed in this work.
- **When a check could not run.** If a check configured in the project could not run, record `NOT RUN` with the reason and do not report completion. The same applies when only the executable is missing in the current environment. If the project has not adopted a tool for a required check, run the other checks, report the missing one as `NOT RUN` (tool not adopted), and propose adopting it. Write this item separately with the reason and leave it out of the fold ("Evidence and result reporting" "Folding into one"); not having adopted it does not by itself block completion of the current work. In either case, do not install without approval.
- **Language server (LSP).** When one is usable on the current host and stack, use it before text search to find definitions, references, and callers, and check its diagnostics while editing. The first reference query after the server starts can return only some references with no error. Only in that case, run the same query up to three times to see whether the locations found become the same, regardless of order, and compare them with a text search for the name. If they still differ after three runs, or a candidate appears only in the text search, check that code directly. Also use text search for uses in strings, settings, and documents. If the server is missing or fails to start, report it in one line and continue with text search. LSP diagnostics do not replace the static checks you run before completion.

## Live and performance observation

When tests alone cannot confirm the behavior a user experiences, exercise the actual surface with a concrete scenario and pass condition. Use a project verification skill (such as `verify-*`) or the live verification method AGENTS links when one exists. When there is none, or observation reveals a mismatch in a verification skill, check the proposal conditions in "Creating and maintaining project verification skills."

Observe performance only when performance is affected. Define the workload, pre-change baseline, inputs and environment, measurement method, cost, and the number that counts as failure first (the `benchmark-checklist` skill). Trust a measured number only after confirming what determines it. Treat a change within the spread between repeated runs as variation. If it is larger than that but below the number that counts as failure, do not investigate the cause; record only the value and the spread. For units the plan groups into a measurement interval, record only values per unit, then judge once by measuring the code at the interval's start and end the same way. Judge a unit outside any interval on its own.

Do not require live or performance observation, or a full run, for every document change or small change. When it does not apply, give the reason and leave it out. Do not leave out observation the project makes mandatory.

## Before-and-after comparison

Use this when a refactor, migration, or performance fix is judged by comparing many outputs before and after the change.

- **Set first.** Before the pre-change measurement, set the list of expected changes: the outputs and fields that change, their grounds, and the input conditions they apply to. Finish the comparison tool and its classification rules at the same time, then measure the same pre-change code twice and confirm the two runs differ by zero.
- **Sort mechanically.** The comparison tool sorts differences against the expected-change list. Differences left outside the list are what gets judged. When the same type repeats, settle its cause from a few representative cases. Add to the list only changes that have grounds. If an ungrounded change remains, stop and report.
- **Reread when only the tool changed.** If only the comparison or reading tools used after results are collected changed, reread the stored results. If product code, the measurement runner, the collection method, inputs, settings, or environment changed, measure again.
- **When results can be reused.** Use an earlier measurement as the next baseline only when code, runner, collection method, inputs, settings, and environment are all the same. A matching commit hash alone does not make them the same. Record those conditions with the results. Do not reuse the before-and-after pair of a performance judgment sensitive to load at run time, such as latency or memory; measure it back to back under the same conditions.
- **When reducing samples.** Reducing the sample or full range used to judge completion changes the completion condition, so get the decision owner's approval. Only measurements for impact reports may be reduced without approval, with a one-line reason.
- **Reuse tools.** Do not build measurement and comparison tools anew for each task. Keep them shared and add only the task-specific comparison.

## Verification size and evidence reuse

The default is to link what was checked and how, the result, and the unverified scope to existing command output, CI, PRs, or work records. Do not create a new evidence file, full environment or dependency list, or exhaustive test ledger per task.

| Situation | What to do |
|---|---|
| An ordinary small fix | Link the relevant check or live observation, its result, and its limits |
| A required check set applies, or filtering or sharding risks omissions | Compare that set with what was actually selected and run, as far as needed |
| Inputs, settings, dependencies, environment, or related code changed in a way that can affect results | Recheck and rerun only the affected checks. If the current task changed code under formal verification, rerun the project's formal-verification skill by its rules |
| A required check is missing, or zero tests were selected, collection failed, a skip or xfail fails an obligation, or evidence is stale | Return the completion claim as unmet. Judge unrelated or expected skips and xfails by project criteria, and a static check tool the project has not adopted by "Static checks" |
| Detailed evidence obligations for coverage, release, or data transition apply | Follow the canonical source's denominator, changed-code measurement, environment and inputs, and recovery conditions. When coverage does not apply, write `N/A`; never report 0/0 as success |

- Moves and test cleanup that do not change meaning must keep real dependencies, detection, and unique failure protection, and be checked by the relevant runs.
- If the plan or project sets where the full test suite runs, run it only there and do not add it per unit. A change that affects everything, such as shared settings or foundations, is the exception. Run the full suite so it does not overlap heavy work such as measurement.
- Collect failures into one list and fix them by cause at once. If only the test side changed, rerun only the failed tests, the changed tests, and the affected group, and record it as "full = first run + rerun." Do not call a partial run a full pass.
- Pick a unit's impact tests mechanically from the tests that reference the changed modules (imports, the dependency graph, the test tool's related-test selection, and so on), and merge them with the manually chosen list. Mechanical selection alone misses tests that reach the change through an API or another module.
- A past pass or a worker's report alone does not prove current behavior. Reuse past evidence only when no result-affecting change came after it. Do not repeat the same verification at every stage.
- Sizing verification this way does not change independent review's required inputs, fresh context, or stopping rules.

## Evidence and result reporting

Link evidence to the commands, targets, and results that support the claim, and to the relevant changes and conditions. Report each check as below. An inconclusive observation, or one made on the wrong surface, is not a pass; write it as `NOT RUN` with the reason.

| Result | Meaning |
|---|---|
| `PASS` | Ran and met the pass condition |
| `FAIL` | Ran and did not meet the pass condition |
| `NOT RUN`, `BLOCKED` | Follow [review](review.md) "Status vocabulary" |
| `N/A` | Does not apply to this change, with a reason |
| `UNVERIFIED` | Evidence could not be confirmed because the version did not match or primary documentation was not checked. Not a pass. When that evidence is mandatory and the dependent scope cannot proceed or be judged, write that scope as `BLOCKED` |
| `WAIVED` | In a skill or playbook that allows waivers, the user waived the item with a reason and a resolution time. That document decides what can be waived; do not use it where waivers are not allowed |

**Folding into one.** Folding several results into one gives the first of `FAIL` > `BLOCKED` > `NOT RUN` > `UNVERIFIED` > `WAIVED` > `PASS` > `N/A`. Skills and playbooks do not change this order; when they need an exception, they write it as the item's value (such as adding an item whose condition is not met as `BLOCKED`) or name the items to leave out of the fold and the conditions for doing so. When running, leave out of the fold only the items this document or the applicable skill or playbook names, and write them separately with the reason.

When TDD confirms the intended failure, proceed to the next implementation step under `skills/tdd/SKILL.md` "Workflow." Record the test result as `FAIL` and do not report it as a passing completion check.

When a check did not meet a prerequisite or completion condition, or required verification could not finish because of a missing environment or an inconclusive result, separate the confirmed results from the remaining required conditions. Hold only the execution and completion judgment that depend on those conditions, and return the cause, the needed action, its owner, and resumption conditions. Only a static check tool the project has not adopted follows the exception in "Static checks." Keep valid results from checks that partly succeeded and continue independent work. Reverification follows "Verification size and evidence reuse."

A missing judgment is not success. Report separately that documents or contracts are correct and that execution or the product succeeded.

## Creating and maintaining project verification skills

Read when setup investigation or the current work needs to reuse project-specific procedures for running, operating, and judging, or to bring an existing verification skill in line with the app or code. When existing tests, commands, and harnesses suffice, do not require a new skill.

| Proposal condition | Common skill to read and run |
|---|---|
| Live observation is needed and no existing method exists | `skills/create-verification-skill/SKILL.md` |
| Properties that tests struggle to reach, such as races or invariants, are central | `skills/create-formal-verification-skill/SKILL.md` |
| Live observation found a mismatch between an existing verification skill's feature map and the app | `skills/maintain-verification-skill/SKILL.md` |
| Unverified changes have accumulated in code under formal verification since the last sync | `skills/maintain-formal-verification-skill/SKILL.md` |

- Read and run the common skill when creating or maintaining the project verification skill is within approved scope. Reuse existing approval. Make the same proposal once per request and do not repeat it after a decline.
- Split maintenance into a separate PR after the current work; authority follows the current harness's execution instructions and the applicable AGENTS. Link only the actual location and usage conditions of existing or newly created skills into AGENTS, within approved scope.
- When it cannot run, return the draft, remaining decisions, and resumption conditions. Continue the verification that is possible even if a skill is missing or stale; required incomplete work follows "Evidence and result reporting."

## Migrating project test guides

A method for consolidating existing project test guides, cookbooks, or test contracts inside a router. Move, shrink, or delete actual project files only within that project's approved scope. This is not approval to lower required criteria, verification scope, policy meaning, or approval authority.

1. **Separate current ownership and content.** Identify the current canonical source and its consumers, and split the content into common methods, project-specific criteria and settings, valid examples, and retired or open items.
2. **Move the common part.** Compare with this file and tdd first and link what already exists. Only methods, failure protections, and valid examples approved for common use may be added, rewritten in general form without product names, values, or patterns.
3. **Keep the specific part.** Keep project-specific criteria and scenarios in the project's canonical source.
4. **Move consumers.** Change the paths that AGENTS, document indexes, playbooks, workers, CI, and tools actually read to the new owner and the project-specific source.
5. **Decide whether to shrink or delete.** Delete the original guide only when either no valid unique content remains or all of it has moved to the new owner, and no active consumer, link, or required obligation is lost.
6. **Confirm and close.** Confirm the new owner's content, actual reads and required test links, and removal of stale active references. Do not keep the old guide as an active fallback.

Even when a guide file exists, if required criteria or the environment are undecided, links are broken, or unique obligations are missing, hold the execution and completion that depend on it.
