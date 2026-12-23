# Planning and work management

## Common classification

| Judgment | Default | Avoid |
|---|---|---|
| Epic/CR (management unit) | Epic when there are several results to accept independently, or units to accept, transition, or recover separately, and the dependencies, acceptance, and transitions between them must be managed together. CR when one bounded result transitions, verifies, and closes together. Split results that are independent of each other | File or class counts, duration, number of stages, or number of consumers alone do not make an Epic. Do not hide a compound transition inside a CR behind one goal sentence or one final acceptance |
| Full/Lightweight (planning depth) | Lightweight when requirements, approach, and impact are settled, the change is bounded within existing contracts and authority, and a short plan can connect the relevant checks. Full when a shared-contract change, data transition or recovery, new authority or security, migration of several consumers, or verification, performance, or operational risk needs its own design | Unsettled premises, policy, or ownership call for investigation and decisions first. When evidence is insufficient, return the scope that depends on the judgment. Lightweight never waives required tests, audits, approvals, or review |

Judge Epic/CR and Full/Lightweight separately. An Epic can still be Lightweight in planning depth.

multi-phase-plan chooses execution units and PR count from technical dependencies, verification, and transition. An Epic is not automatically several PRs, nor a CR one PR. If a technical split changes an independently released result or a management boundary, return it to requirements for reclassification.

## Authoring responsibilities by path

The requirements owner sets purpose, scope, and acceptance criteria; the planning owner writes the technical execution plan that carries out and verifies the settled requirements. Each owner fills its own part, requirements or technical, of the same management source, with no separate brief or second canonical source.

| Path | Requirements owner (requirements) writes or checks | Planning owner writes or checks |
|---|---|---|
| Epic | The master's purpose, In/Out, overall acceptance, result units and boundaries, management unit and planning depth with rationale, required decisions | The same master's technical overview, units and dependencies, integration verification, transition and recovery, and a plan per child result |
| Full CR | In the same document: purpose, scope, non-goals, acceptance, type and rationale, decisions and open items | Takes the architect design when one is needed and writes detailed changes, production locations and direct consumers, tests, transition and recovery |
| Lightweight CR | Existing evidence, short purpose and scope, acceptance, rationale for simplification | The relevant implementation playbook writes a short execution and check plan. When only a plan is requested, multi-phase-plan writes it by the depth criteria below |

Keep the Epic's master/child-result relationship. For Lightweight without a request for a detailed plan, write per-result approach, prerequisites, checks, and open items briefly in the technical part of the same management source, without mandatory PR IDs, a DAG, or per-PR detail. For Full, or when a detailed plan is requested, follow "Writing plan units."

For an Epic/CR that contains results owned by `ux-mode`, ux-mode defines the playbooks to run and the required gates and records them in the management source; when the scope changes, it defines them again.

The requirements part and the technical part do not overwrite each other. Planning does not re-judge requirements or classification. Return to requirements only the parts where requirements, management unit, or planning depth must change.

A WBS holds only the durations, prerequisites, and dates across Epics, and is not a second canonical source for an Epic's requirements or completion criteria. "Registering as Issues" in `skills/poteto-mode/playbooks/wbs.md` sets which source holds what.

## Default templates

The project documents or Issue forms that AGENTS links decide actual field names, placement, and wording.

| Template | Use |
|---|---|
| `templates/planning/epic-master.md` | An Epic's master |
| `templates/planning/epic-detail.md` | A Full plan under an Epic, or an explicitly requested detailed plan |
| `templates/planning/full-cr.md` | Full CR |
| `templates/planning/lightweight-cr.md` | Lightweight CR. No separate master or detail document is required |
| `templates/planning/wbs.md` | The order and dates of several Epics. Make one only when `skills/poteto-mode/playbooks/wbs.md` calls for it |

All four templates other than the WBS have "Source living documents" and "Living documents this task updates" fields. In lightweight-cr, fill them only when observable behavior changes. Whether an update is needed is judged by the criteria in "Work management"; when none is needed, write `none` with the reason. Using a default template does not reduce project-specific required fields. If the actual form is missing required content or contradicts itself, return first-time setup and incomplete scope to `setup-pustack`'s "Project setup preparation." For scope where setup is complete, update AGENTS and the document that owns that setting within approved scope; without authority, return the proposed update and resumption conditions. Do not work around it by creating another canonical source.

## Writing plan units

Use the existing PR order, dependency graph, and verifiable units as they are, and connect the following for each unit. Do not fix every function and fixture in advance or build an exhaustive function ledger.

1. **Prerequisites and boundaries.** What this unit waits for, the files it may change, and the responsibility it carries.
2. **Production locations and direct consumers.** Where the changed decisions or data originate, and the code, tools, and documents that actually read the result. Listing names or counting registrations does not substitute.
3. **What changes and what does not.** Include normal, boundary, counterexample, and failure cases. When an acceptance value is undecided, leave it open instead of inventing one.
4. **Checks.** Separate existing checks from checks to add. Put live or performance observation only in the units it applies to. Follow `references/common/testing.md` for method.
5. **Transition, recovery, and exit.** The order of moving consumers to the new path, how to roll back, and the condition for calling it done. Registering a new structure or passing a search without moving consumers does not close a unit.

Mark files, checks, and nodes that do not exist yet as "planned." For open items, write the content, owner, when it will be resolved, and the affected scope. Write the owner as a role (user, author, reviewer, and so on), not as the name of an execution tool. When a unit changes failure handling, connect where errors originate, how they propagate, and how each boundary responds and recovers in an existing diagram or table. When a fallback or default changes observable behavior, return it instead of deciding it in the plan. `references/common/review.md` sets the perspective for reviewing plans. This plan does not approve API or policy-meaning changes or data deletion outside current approval.

## Work management

requirements creates requirements and management units; multi-phase-plan creates technical execution units. Do not write operating conditions that apply only to this request (such as limits on write permissions or commands for this run) as fixed AGENTS rules or user decisions. What the result changes and does not change is not an operating condition but a scope decision (`references/common/decision-layers.md` 8); write it in the plan's scope field.

When an approved change makes the description in a current reference document that AGENTS links, such as a policy, shared contract, DS, or screen definition, no longer match reality, bring it in line within the same change. If a skill owns that document, do it through that skill's procedure (for each item of a screen definition, the playbook named at the head of each part of `skills/ux-mode/templates/screen.md`; for a spec where only behavior changed, `skills/ux-mode/playbooks/realize.md` "Spec update for behavior-only changes"). If the existing document already describes the post-change behavior accurately, leave it alone. Without authority for a required update, return the proposed update, its owner, resumption conditions, and its unapplied status, and hold only the completion steps that depend on that update.

| Operation | Method |
|---|---|
| Read and reuse | Read the current management source, item URL or ID, body, comments, state, and relationships, and search existing open and closed work. If the same unfinished scope exists, use the existing item |
| Write and update | Fill the needed fields in the exact template. Reread immediately before changing to preserve what others wrote. For documents change the owning file and section; for Issues change the actual target item |
| Splits and dependencies | Connect approved execution units with the actual parent, child, and blocking relationships. Write relationships for new items after they receive actual IDs |
| Progress, review, and blocked states | Check the meaning, owner, and prerequisites of the project's states before transitioning. Follow whichever of board state and open/closed is canonical. A state change is not approval to implement or deploy |
| Review, PR, close, and reopen | Check actual acceptance, required checks and audits, remaining work, and closure authority. Merge, CI, or a board's Done alone does not close work |
| Errors, retries, and duplicates | Distinguish read failure, write failure, and unknown outcome. When the outcome is unknown, query the actual target again and confirm the result first. Return authentication, policy, and conflict problems with scope and resumption conditions |
| Plan document size and status | When a document-type plan runs over several units, put the status, remaining units, start conditions, next action, and update date on its first screen, and update them as each unit ends. When the document grows enough that what is current is hard to find, move finished units, discarded versions, and review history to an archive file and keep only what is current in the body. Do not break IDs or references when moving, and do not change past `FAIL` or `BLOCKED` verdicts. Cite policies and contracts by location instead of restating or copying them. CR documents work the same way |
| Confirming and resuming | Check body, relationships, and state, and record actual URLs and IDs, partial successes, and unconfirmed items in the work record. Confirm writes with unknown outcomes before continuing |

Without remote-write authority or required inputs, investigate and prepare the content, and do not mark registrations or updates that did not run as complete. Check whether the actual connector or CLI supports relationships and Projects. If not, use only link forms the project permits. If that is not possible either, return the unapplied relationship or state change with resumption conditions and continue independent updates. Create, edit, or close external Issues only within the current user request and action-specific authority. Do not require Issues or boards in document-based projects, and do not require a document or Issue for every small task.

## Do not

- Create a new tracker service or SDK, or a general file-count gate.
