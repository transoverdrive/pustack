### Requirements

1. Run only the checks whose condition applies.

   | Condition | Check or action |
   |---|---|
   | A new feature or product proposal that does not connect to an approved higher-level item, or whose problem or acceptance criteria are undecided | Confirm the target users, evidence of demand, current alternatives, and the smallest first version, and separate observed evidence from assumptions |
   | An Epic's scope, first version, or responsibility boundary is undecided, or a scope review was requested | Decide with the user what is in, out, or deferred, and the conditions for revisiting |
   | The change alters observable behavior | Run "Check source documents" below |
   | A priority judgment was requested | Investigate cost and dependencies, and record the user's conclusion and rationale in the higher-level product document. If there is no document or no write permission, return a draft |

2. Confirm missing purpose, scope, and acceptance criteria. When the request's terms differ from existing policies, APIs, types, or decisions, compare them with examples and counterexamples and return conflicts to the decision owner. Investigate facts from documents and source; ask questions that need an earlier answer only after receiving it.
3. Decide Epic/CR and Full/Lightweight, with rationale, using `references/common/planning.md` "Common classification." Fill the requirements part of the management source by that file's "Authoring responsibilities by path," "Default templates," and "Work management," and by the actual forms AGENTS links. Without write permission, return a draft. For open items write the content, owner, when they will be resolved, and the affected scope; put out-of-scope items under non-goals.
4. Review before confirming or handing off, under `references/common/review.md` "When to review." Epic master requirements are an additional review condition. Return product and policy decisions to their owners.
5. Hand the scope that does not depend on mandatory open items, and the canonical-source location, to the next owner. If only requirements confirmation or classification was requested, report the result and the next owner and stop.

   | Remaining work | Next owner |
   |---|---|
   | Choosing UX direction | `skills/ux-mode/SKILL.md` |
   | Deciding technical shape | `skills/architect/SKILL.md` |
   | The order and dates of several Epics running in parallel | `skills/poteto-mode/playbooks/wbs.md`. Its "When to make one" decides whether to make one |
   | Execution plan for an Epic or Full CR whose shape is settled | `skills/poteto-mode/playbooks/multi-phase-plan.md`. Pass on the planning depth decided |
   | Implementing a Lightweight CR | The relevant implementation playbook. If only a plan was requested, multi-phase-plan's abbreviated branch |

**Reply:** where it was recorded, or the unapplied draft and reason; type, depth, and rationale; remaining decisions with owner, timing, and affected scope; the next owner.

### Check source documents

Find the evidence for the changed behavior in the policies, contracts, and decisions AGENTS links; decisions approved in the current request also count as evidence. Record current behavior and approved post-change behavior separately, with sources. When policy is `none`, check the decision store AGENTS names. Reuse existing valid checks, and skip this for repairs that do not decide new behavior.

When a project with service policy `none` gets a new policy decision approved, record it in the decision store AGENTS names. Without permission to record it, return the draft and its unapplied status.

When evidence is ambiguous or missing, find the decision owner with `references/common/decision-layers.md` "Classifying decisions and owners" and return it. Record it as open and hold only the dependent work. When the investigation scope was limited, return that scope and the unconfirmed parts together.
