---
name: ux-mode
description: "For projects whose AGENTS names pustack: use to plan, design, build, change, or UX-review screens, and when continuing that work or after compaction, if its full text is not loaded. Owns UX direction, screen requirements and skeletons, information architecture and flow, realizing screens as UI code in the shipping stack, filling in states, drafting, changing, and promoting in the design system (DS), developer handoff and required assets, and UX review and diagnosis. Routes UI copy and accessibility requests that name no skill to their skills. Do not use for implementing or repairing features and data connections in shipping code, conformance checks of implemented screens, screen parity after a migration, editing document prose, terms or privacy wording and legal interpretation, editing design-tool files, performance measurement or diagnosis, or user research and usability testing. Do not self-start for explanations or questions, setup, requests that name another skill, or work started from worker.md."
---

# UX mode

The `skills/`, `references/common/`, `integrations/`, and `docs/` paths in this file are relative to the directory directly above `skills/` in this file's resolved real path. The `playbooks/`, `references/`, and `templates/` paths are relative to this skill's folder.

## Before you start

- Changing the project's canonical documents, plans or Issues, UX artifacts, or product files → you need the completed scope in the applicable AGENTS, or a setup completion result whose scope and evidence are confirmed in the current request. If neither exists or the work is out of that scope, use `setup-pustack` to fill only the missing setup. If only the DS status declaration is missing, follow `playbooks/recon.md` step 4.
- A playbook that creates or changes a DS, screen definitions, or UI code needs AGENTS to declare the locations of the DS and screen definitions that work uses; if they are missing, return that scope as `MISSING_INPUT` (when there is no DS yet, leave the DS location out of this check; a draft or alignment that writes the DS definition for the first time is exempt because it sets that location). For a missing declaration or an AGENTS update a playbook requests, attach a proposed value, and once the user approves, apply only that item through `setup-pustack`'s AGENTS preparation. `playbooks/realize.md` "Small visual edits to shipped screens" proceeds without an alignment even when the DS status declaration, the location declaration of the DS or screen definitions, or the DS definition is missing; write missing declarations as next actions.

## Playbooks and gates

Pick the one playbook in the table below that matches the missing judgment and open it. Read only the references and templates named in that file, and copy its steps into the todolist tool first (when you must propose the "Epic/CR definition" below, make it the first item). A request to take the work from start to finish, or to deliver a particular gate's acceptance (the full path), runs the playbooks in table order.

| Playbook | Open it for | Prerequisite |
|---|---|---|
| `playbooks/recon.md` | Starting a new product or surface; checking whether a DS exists and what the current criteria are | None |
| `playbooks/decide.md` | UX requirements, one screen's skeleton (information architecture, key actions), agreeing on direction | G0 |
| `playbooks/sketch.md` | A lo-fi wireframe of the skeleton (placement, visual hierarchy) | `decide`'s plan part, or a direct request |
| `playbooks/flow.md` | The product's screen list, navigation, and flow | G1 |
| `skills/ux-copy/SKILL.md` | UI copy, error messages | G1 |
| `playbooks/realize.md` | Realizing a screen as UI code in the shipping stack (hi-fi), filling in states of a built screen, editing a screen's spec | `flow`'s screen index and G3. Screens built first as evidence for a DS draft need only the screen index |
| `playbooks/design-system.md` | Defining a DS for the first time (draft), matching the DS definition to a DS already in use (alignment), judging whether to share a component or keep it local, requesting and applying DS changes | Draft: G2. Alignment: `flow`'s screen index (`recon` step 4 table). Sharing judgments and change requests or application: G3 |
| `playbooks/handoff.md` | Preparing developer handoff; settling the specification and status of required assets (app icons and the like) | Developer handoff: G4 |
| `playbooks/review.md` | Reviewing a plan or sketch, pre-release asset inspection, diagnosing problems in a screen | A target to review, inspect, or diagnose |
| `skills/ux-accessibility/SKILL.md` | Checking individual accessibility criteria | When a playbook that uses it calls it, or a direct request |

`realize` and `design-system` do not each run once in table order; they alternate.

- When a DS draft is needed and G3 is in the definition, build the evidence screens first with `realize` (skip this when the draft in the `recon` step 4 table is extracted from existing screens), get the `design-system` draft approved, then build the remaining screens.
- When a DS is already in use (except a product that will draft a new DS through replace), run `design-system` alignment before `realize`. Skip alignment when a DS definition that matches the canon exists and G3 is not in the definition.

Once every playbook a gate bundles has finished (a playbook not run because it does not apply is `N/A`), the playbook that finished last requests the gate.

| Gate | What it approves | Completion conditions it bundles (each playbook's "Done") | Approval | Required for |
|---|---|---|---|---|
| G0 | Current criteria, mode, base DS | `recon` | Self | New product or surface |
| G1 | Direction, and each screen's requirements, skeleton, and lo-fi sketch | `decide`, `sketch` | User | New product or surface, adding or changing screens |
| G2 | Flow, copy, and the screens built first as evidence for the DS draft (if any) | `flow`, `ux-copy`, `realize` (screens built first) | User | New product or surface |
| G3 | DS draft or alignment | `design-system` (draft, alignment) | User | New product or surface |
| G4 | Screens to hand off, and the DS changes applied and sharing judgments made | `realize` (every screen to hand off), `design-system` (from change requests and application, the sharing judgment and the application) | User | New product or surface, adding or changing screens |
| G5 | Developer handoff | `handoff` (developer handoff) | User | New product or surface, adding or changing screens |

Work that only changes copy or only deals with the DS follows that playbook's approval step without gates. Work that only brings a screen definition's spec in line with an approved behavior change follows `playbooks/realize.md` "Spec update for behavior-only changes" without gates.

**Epic/CR definition.**

- The full path and a request to deliver a particular gate's acceptance need an Epic/CR; if there is none, return to `skills/poteto-mode/playbooks/requirements.md`.
- On the first run in which ux-mode produces an artifact or asks for approval in an Epic/CR, propose the playbooks to run and the required gates (the gate table's "Required for"; the union when several kinds of work apply) and record them in the management source. For a new product or surface, also record screen implementation conformance after implementation (`skills/poteto-mode/playbooks/ui-conformance.md`), and decide whether to include or drop it by the same rules as required gates. With the default templates, write them in "Decisions and open items" of the requirements portion for an Epic or Full CR, and in "Remaining work and approval" for a Lightweight CR; when AGENTS links a form, use that form's field.
- When the required gates match the table, settle them yourself; when they differ, attach the grounds and get the user's approval. When the Epic/CR's scope changes, define them again and judge the newly included gates and the completion conditions of artifacts whose scope changed. Approvals outside gates do not go in the definition; the playbook that does that activity decides them.

G5 approval is not a request to implement. Without an explicit implementation request, return at G5 and write implementation and the screen implementation conformance after it as the next action. `skills/poteto-mode/SKILL.md` does the implementation when it is explicitly requested.

For shipped screens too, ux-mode edits the screen code, and `skills/poteto-mode/SKILL.md` owns data connections and features.

When a screen decision touches a rule outside UX, such as what content to show or what to allow or block, or when it is unclear which layer owns it, classify it with `references/common/decision-layers.md`. When user experience conflicts with scope or implementation convenience, apply `skills/principle-experience-first/SKILL.md`.

For autonomy, delegation defaults, ownership of results, fresh subagents by default, writing the reply, and the prose and document triggers, follow `skills/poteto-mode/SKILL.md` "Autonomy," "Subagents" (except the first paragraph, which sets the agent type), and "Writing the reply," and the prose and docs line of "Non-negotiables."

## Gates and approval

- **Applicability:** Apply only the gates in the Epic/CR definition. Any other gate is "not an applicable gate"; when one is requested, treat it as a change to the definition. Even when the request does not mention an Epic/CR, if the target screen belongs to one in progress, apply that definition (find it in the management source, `references/common/planning.md` "Work management"). When there is no such Epic/CR, the work is a direct request without gates, unless it asks for the full path or a particular gate's acceptance; it follows only the playbook's input check instead of the table's prerequisites. Do not reopen approvals of a closed Epic/CR. A playbook in the Epic/CR definition proceeds only when its prerequisite in the playbook table is met and so is every gate in the definition numbered before the gate that bundles its completion conditions in the gate table; otherwise return the dependent scope as `BLOCKED`. (`ux-accessibility`, `review`, and a `handoff` that only prepares required assets do not wait for earlier gates; `design-system` alignment does not wait for G2. Do not check gates that are not in the definition. For when G1 is met, see `playbooks/decide.md` "Direction and G1.") There is no partial approval; to split the scope, split the workstream (one Epic/CR) or the batch (a group of screens judged and handed off together).
- **Judgment:** Result values and the folding order follow `references/common/testing.md` "Evidence and result reporting"; this skill uses `WAIVED`. The judge is machine (results from the product check tools AGENTS links, or from check tools run through the product's means of execution or a host driver), reviewer (a fresh context separate from the author; `references/common/review.md` covers requesting and repeating), or human (the user's actual approval). Reviewer judgment is required when requesting a gate, when closing a self-approved gate, and when a playbook calls for it. When requesting or closing gates, have one review request judge every completion condition bundled by the gates being handled, whether one or several (reuse results already judged that are not stale). Otherwise use a reviewer only when `references/common/review.md` "When to review" applies; if not, the author rereads the same items, judges them, and records that this is how they were judged. Where no tool exists or a tool does not cover the scope, judge by a manual check against the same criteria and record the manual substitution and the scope it covered.
- **Passing:** A gate passes when every bundled completion condition is `PASS`, `WAIVED`, or `N/A` and the user has approved (a self-approved gate needs only the completion conditions). Waivers are per completion condition. Never waive the completion conditions of a self-approved gate, a product hard gate, a required live or specialist check, or an unresolved defect. `N/A` is not a waiver.
- **Rejudging:** When requesting a gate, rejudge only the completion conditions that used an AGENTS setting changed since the last approval. A DS canonical link and DS status changed after a DS draft was approved, so that they point to the DS that approval judged, do not count as changed settings. When you reopen a completion condition, mark the gate that bundles it and the completion conditions of affected artifacts as stale within the scope of the impact analysis, and do not count them as passed until they are rejudged. If the rejudgment passes, and what the user approved (scope, requirements, how the screen looks and behaves, copy, the DS, how open items are handled) is unchanged, and only the record was filled in or corrected, write that down and keep the approval (the author may make this judgment). Otherwise get approval again. Gate requests in the playbooks follow this distinction too. If another workstream reused the approval, pass it to that workstream as a reason to recheck.

A request for a gate or for an approval outside gates contains the target and the proposed decision; if completion conditions were judged, the result, judge, evidence, and reason for each; any waiver requested (completion condition, reason, when it will be resolved); open items; and whatever the playbook that requires the approval specifies. Follow the form AGENTS links, if there is one, and do not keep the request material. For an approval request with screen or gallery captures, include where those captures are; when getting the approval, the main session shows them to the user. Record the approval (who, when, what) and any waivers in the record location in "Return," following `references/common/planning.md` "Work management" and the project's procedure; do not copy them into other sections of the same Epic/CR, screen definitions, or DS documents, and attach only that location there (and the date, if the form has a date field). The main session handles approvals and the records after them. It also separately requests any reviewer judgment that is not in the kickoff or is outside the assigned task tier.

## No guessing and BLOCKED

External facts such as brand guides, API schemas, supported devices and OS versions, error codes, and the canonical source of existing tokens and code are project inputs. Do not fill them in by guessing. When an input is missing and the playbook defines a way to proceed without blocking, follow it. Otherwise return only the scope that cannot proceed without the input and continue independent scope. The status of that dependent scope is `BLOCKED` (`references/common/review.md` "Status vocabulary"), and the codes below are its cause. The return states the playbook, code, dependent scope, needed input, owner, and resumption conditions.

| Code | Use when |
|---|---|
| `MISSING_INPUT` | A required input or setting does not exist, or exists but was not linked or passed on. This includes failing to read a sibling skill's file on the host; do not copy that file to work around it |
| `UNSUPPORTED_STACK` | The declared stack cannot be built or run, or no rung of `references/surfaces.md` "Evidence ladder" can be reached |
| `CANON_CONFLICT` | Canonical sources disagree (the surface holds code in a stack other than the declared one, or canons across surfaces disagree). A missing or different setting value is an update request instead |
| `UNDECIDED_PRODUCT_DECISION` | A product decision its owner must make has not been made |

## Return

When finished, report the output (documents and the paths of the parts concerned), completion-condition results, skipped playbooks, open items, and next actions. A request that only returns results (a `ux-accessibility` check, `review`'s diagnosis and review of plans or sketches, an asset inspection that only returns a report, a `ux-copy` review or draft that edits no file) stays in the report only, whatever the playbook says about recording. Otherwise, along with the report, record it in whichever comes first: the Epic/CR in progress → the work record location AGENTS sets → the report. When looking for earlier records, check both the Epic/CR (including earlier ones) and the work record location AGENTS sets. A record meant for the DS decision log or the DS definition's tokens goes in this record location, regardless of declared locations, while that document does not exist yet (for a record about a new DS that replace will create, the new DS's document). Do not put evidence files such as captures and run logs in UX documents; keep them in whichever comes first: the Epic/CR in progress or the PR → the evidence location AGENTS sets → the report.

## Delegation and commits

- Launch subagents as general-purpose subagents, and follow the kickoff line of `skills/poteto-mode/SKILL.md` "Non-negotiables" (`<path>` is the absolute path of `skills/poteto-mode/`). In place of that line's file path for a `poteto-agent`, give the absolute path of ux-mode's `SKILL.md` and the chosen playbook (with any references already settled), add verification and stopping conditions, and include the TDD decision only for delegation that creates or edits code in the shipping stack. For the role values in `docs/harness/model-selection.md` for low- and mid-tier work, use `feature, refactoring` for `realize` and `design-system` (draft, application) work that builds screen or component code, and `judgment and prose` for writing settled content into documents.
- When ux-mode changes code (UI code, shared components), follow the cleanup, code-changed, and independent review lines of `skills/poteto-mode/SKILL.md` "Non-negotiables." "Gates and approval" still decides when a gate needs review.
