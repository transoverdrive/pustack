# Independent review and C3

When using EGM review perspectives, also read `integrations/review/egm.md`.

## When to review

Review when one of the three below applies, or when the calling playbook's additional review condition does. Once triggered, set the scope of further review under "Reuse and reopen." When independent review is requested outside a playbook, apply this method to that target.

1. The user asked for independent review.
2. AGENTS makes independent review mandatory at this stage.
3. There is actual risk: it touches a shared contract or service policy, carries risk from migrating several consumers, data transition, data loss, security, or performance, or earlier review opinions conflict.

Do not review automatically for work without risk, settled small changes, or formatting. Changes to AGENTS or settings themselves are decided by the same framework. When none applies, reread the changed parts yourself to confirm them. Not using EGM does not waive independent review that was triggered. When the main purpose of review is document comprehension, a requirements draft, or a plan's feasibility, EGM is the default candidate.

Plan review, specialist audit, UX and user approval, and execution verification do not substitute for one another. When a mandatory project condition conflicts with these rules, return the conflict and the dependent scope.

**Author check.** Before requesting review (or, when asking for approval without independent review, before that), the author looks over this change again with a reviewer's eye and fixes what they find. The author decides what to look at.

## What reviewers receive

- **Inputs.** Give the review target and purpose, the original request and approved scope, and where the applicable AGENTS and the evidence for judgment are. For change review add the base point and the whole change; when judging execution results, add the relevant evidence.
- **Change scope.** When reviewing a change, combine without duplication the commits, staged, unstaged, deleted, untracked new files, and explicitly targeted ignored files in the review scope since the base point. Do not give only a diff between the last commits and claim the whole was reviewed.
- **Not given.** The parent session's conversation, the author's explanation or persuasion, past PASS results.
- **Model and host.** Before calling, check `docs/harness/model-selection.md` and the current harness's delegation schema, settings, and permissions.
- **Fresh context.** It must be a newly launched reviewer. Looking again in the current context, or continuing an earlier conversation, does not count as independent review. If you cannot launch a new reviewer (for example, a worker or subagent that cannot delegate again), build a review request from "Inputs" and "Change scope" above, put it in the return, and give that scope back to the caller as `NOT RUN`.
- **Read-only.** The reviewer does not edit the target. Distinguish whether this is blocked by instructions only or by tools. Do not claim technical write blocking from instructions alone. When the request, AGENTS, or the chosen procedure explicitly requires tool blocking, check the current harness for an enforcement mechanism; if none is available, return that review scope as `BLOCKED`.
- **Missing inputs and large targets.** When required inputs are missing, return that scope as `BLOCKED`. When the inputs exist but exceed one reviewer's context capacity, split the responsibility across several reviewers and have main check the connections between the split results. Do not cut evidence or create new certification documents.

## Review questions

Check every requirement and convention that applies to the target on both evidence axes. Choose the remaining questions to fit the target and purpose.

- **Two evidence axes.** For each finding, state which axis it belongs to: requirements/spec (comparing the target with the original request, approved scope, and acceptance criteria) or implementation conventions/contracts (comparing it with the relevant section of the project conventions and contracts that apply). Passing one axis does not cover a mandatory failure on the other. When the requirement or convention evidence needed for judgment is missing, return that axis as `BLOCKED`. When the same defect is found on both axes, count it once and keep both grounds. When using EGM, a standard's pass is not a pass on the conventions axis.
- **Decision authority.** When checking decision authority, read `references/common/decision-layers.md` "Classifying decisions and owners" and "Decision authority and returning open decisions." Check whether a decision was made outside the author's authority, and return the decision itself to its owner.
- **Reference-document updates.** When checking how a change is reflected in documents, use `references/common/planning.md` "Work management" to check whether a needed update is missing or an unapplied update was reported as done. Do not add rounds or audit stages for the decision-authority and document-update questions.
- **Requirements drafts.** Check that purpose, scope, and acceptance criteria are observable and that open items were not filled with invented values.
- **Plans.** Compare the feasibility of plan units with `references/common/planning.md` "Writing plan units." For changed failure handling, check that error propagation, responses, and recovery connect, and that fallbacks and defaults have approval evidence.
- **Changes and PRs.** Check the items the change affects among data and SQL, concurrency and side effects, places that reread or recompute the same input within one request (do not drop a contract-defined defensive revalidation for speed alone), LLM trust boundaries, shell and input handling, missing enum cases, and documents and tests.
- **Execution evidence.** When judging execution results or whether required execution verification was met, check that the actual evidence supports the claim and change. Judge required omissions and skips with `references/common/testing.md` "Verification size and evidence reuse."

## Return results

The reviewer gives all in-scope findings at once in the first review. The reviewer returns the execution status per requested perspective and target (completed or `NOT RUN`) and the verdict for completed perspectives (clean, `FAIL`, `BLOCKED`). Each finding has a unique ID, original severity (mandatory or nonblocking), scope and location, evidence and its axis, impact, and repair direction. State any required material that could not be read or scope that could not be checked, and give resumption conditions for remaining open items.

## Status vocabulary

| Status | Meaning |
|---|---|
| clean | No mandatory open items remain, every requested reviewer completed, and the required review actually took place |
| `FAIL` | Confirmed mandatory defects remain |
| `BLOCKED` | Missing mandatory inputs, evidence, judgment, or authority prevents progress or judgment in that scope |
| `NOT RUN` | The required execution, review, or observation did not actually finish. This covers timeouts, reaching a tool's maximum iterations, no report, unread required material, isolation failure, an earlier `BLOCKED`, and inconclusive observation |

`NOT RUN` is neither zero findings nor clean. Do not automatically equate other verdict vocabularies (upstream shipping's `PASS`, EGM lite's LGTM, a project's PASS) with these states. When carrying them over, judge by what actually ran and was checked.

## Finding dispositions

The work owner decides a disposition for each finding and takes on repair within approved scope and checking of actual evidence.

| Disposition | Use when |
|---|---|
| CONTEST | Readable counterevidence exists |
| ESCALATE | Evidence is insufficient or a new decision is needed. Hand it to whoever decides |
| PROPOSE FIX | It can be fixed within approved scope |
| DECLINE | Not accepting a nonblocking suggestion. State the reason |

A "fixed" label alone does not close a finding; confirm it with actual evidence. Do not turn a mandatory `FAIL` or `BLOCKED` into accepted risk. Do not DECLINE mandatory defects or lower their original severity. Main's CONTEST is resolved only when the next reviewer accepts the evidence or the user decides. Hand product, policy, and scope-choice findings over as ESCALATE.

## Repetition and stopping (C3)

- **Stop at the first clean.** When only nonblocking suggestions remain, record their dispositions; you may stop there. If the target was changed again after a clean, re-review in a fresh context the scope whose evidence is no longer valid, under "Reuse and reopen." If you move on to the next step without re-review because the change does not affect existing evidence, state the changed scope and that it was not re-reviewed in the approval request and the completion report.
- **After a repair, send only the affected scope** to a reviewer with fresh context. Do not reuse the same reviewer.
- **If the same target and goal is still not clean after three reviews, counting the first** (any mandatory finding, `BLOCKED`, or `NOT RUN` remains), do not close it automatically; tell the user. Write what kept it from passing over those three reviews, the recurring causes and what looks like the root cause, and the options for how to proceed, and get the direction approved. Re-reviews after a fix, retries, high-risk extra checks, and additional reviews after reuse all count toward the three, and reusing earlier results continues that count. A return that only handed a review request back to the caller because a new reviewer could not be launched does not count. After three (including when continuing in an approved direction or re-reviewing after a clean), ask again the same way each time a review is not clean. When several reviewers or perspectives were used, record the number of reviewers and the number of perspectives separately.
- **Do not reset rounds.** A change of session, worker, or revision, an exchange of questions, or checking or updating settings does not reset the count to zero. Do not multiply hidden repetitions per perspective or provider.
- **When stopping.** If the user chose a direction that stops, or cannot be asked, return `FAIL` if confirmed mandatory defects remain and `BLOCKED` otherwise, and record the execution status `NOT RUN` for reviews that did not finish. Include the remaining scope, cause, needed repair, and resumption conditions.
- **High risk.** Decide it from the actual impact of policy or numeric meaning, migration of a shared owner or several consumers, security or data loss, input changes, and review conflicts, and from project conditions. High risk is not a reason to set a fixed reviewer headcount.

## Reuse and reopen

Main checks the actual review scope and evidence of existing results, such as interrogate and shipping, and reuses the parts still valid for the current target, inputs, contracts, and criteria. Scope accepted as completed independent review must also meet this file's independence and required-input conditions. Parts confirmed only by execution evidence are reused as execution evidence.

Honor explicit rerun requirements from the user or AGENTS and each procedure's required verification. Otherwise, run additional fresh-context review only on unconfirmed scope and scope whose existing evidence is no longer valid. When no required condition remains, do not call additional reviewers.

Reuse findings closed with valid evidence for the same scope, inputs, and contracts. Reopen them for a new counterexample, a recurrence, or change impact. When the repaired target connects to direct or indirect consumers, shared types, prerequisite units, or places where it was copied into other documents, check that impact too.

## Do not

- Create fixed perspective bundles.
- Create new report forms, required result files, or permanent checkers.
