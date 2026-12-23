---
name: tdd
description: "Use when the user or project requires TDD, a failing test, or a regression test, when poteto-mode checks applicability before implementation, or when the bug has an obvious cheap local test target. Unless required, skip when the test path is unclear, expensive, or integration-heavy."
disable-model-invocation: true
---

# TDD

Paths under `references/common/` in this file are relative to the directory directly above `skills/` in this file's resolved real path.

When fixing a bug with a clear, cheap test path, make the broken behavior executable before changing production code. The goal is a focused regression test that fails before the fix and passes after it.

## Applicability

If the user or project explicitly requires TDD or mandatory checks, follow that. Otherwise, do not force a test when it would be impractical. If the available test would require broad harness setup, brittle mocks, slow end-to-end infrastructure, production-only state, vague reproduction steps, or large unrelated fixture churn, skip adding a new test and use the closest useful verification instead, per `references/common/testing.md` "Verification when TDD is not selected." Prefer no new test over a bad test. A bad test is one that mostly tests mocks, encodes current implementation details, depends on timing or unrelated global state, needs expensive infrastructure for a small fix, or would be deleted immediately after proving the fix.

If the benefit, cost, or detection scope is still unclear after investigation, present two options with a recommendation, the reasons, the difference in verification, and the cost, and get the user's decision. No reply or the passing of time is not a decision. Hold only the implementation that depends on that decision, and keep investigating.

## Workflow

Before writing or changing tests, read and apply `references/common/testing.md` "Test design" and "Isolation, mocks, fixtures, async."

1. **Understand the bug.** Identify the intended behavior, current behavior, affected path, and smallest observable reproduction.
2. **Choose the narrowest executable check.** Prefer the closest unit, component, integration, or regression test already used for that codepath. If no practical test path is obvious, do not create one from scratch just to satisfy the workflow.
3. **Write the failing test first.** Add the smallest focused test that would have caught the bug. The test should encode intended behavior, not mirror the current implementation.
4. **Run the new test before fixing.** Confirm it fails for the intended reason. If it passes or fails for an unrelated reason, correct the test or reproduction before editing the implementation.
5. **Fix the bug.** Make the smallest production change that satisfies the intended behavior while preserving nearby contracts.
6. **Rerun the regression test.** Confirm the test now passes.

Keep the regression test focused on the bug. Avoid broad fixture churn or unrelated coverage expansion. If the bug exposes a broader class of failures, first land the focused regression path, then consider additional sibling coverage.

## Final Response

Report the evidence, not just the outcome:

- State whether TDD was used or not, whether the user decided it, and why.
- Name the failing-before test or executable check and the failure it produced.
- Name the passing-after test run and any nearby validation performed.
- If failing-before evidence could not be demonstrated, state why and describe the closest regression check used instead.
- Name the checks that could not run and why. Write results in the vocabulary of `references/common/testing.md` "Evidence and result reporting."
