# Decision kinds and authority

Decision layers are kinds of decisions, not stages of work. Do not apply this classification to a repair that restores already-established behavior. If the repair requires deciding behavior that no existing requirement covers, classify only that decision.

## Classifying decisions and owners

When one request mixes several decisions, split them. For each decision, ask the questions below from the top and stop at the first one that clearly applies.

Observable behavior includes screens, responses, stored and retained data, and values passed to other systems. A shared format is what another system or task consumes, such as field names, types, and paths.

| Question | Decision kind | Decision owner | Handling and return path |
|---|---|---|---|
| 1. Does it introduce or change a rule for how work is done, such as verification criteria, deployment authority, or model selection? | Work rule | Owner of that instruction | Check authority and the change procedure in AGENTS and the relevant pustack instruction |
| 2. With observable behavior and shared formats unchanged, and no new product-behavior rule left for later tasks, does it choose a technical shape such as types, signatures, or module boundaries? | Internal architecture/spec decision | Agent | [architect skill](../../skills/architect/SKILL.md) |
| 3. With observable behavior and shared formats unchanged, and no new product-behavior rule left for later tasks, does it choose execution units, order, or verification methods? | Development plan | Agent | The current implementation playbook's execution and verification plan. A request to write a plan follows the depth branch in the [multi-phase-plan playbook](../../skills/poteto-mode/playbooks/multi-phase-plan.md) |
| 4. Is the meaning of product behavior and data unchanged, with only how users see or operate it different? | UX | Approver designated by the project or ux-mode | ux-mode skill |
| 5. Is the meaning of the data unchanged, with only the format consumed by another system or task different? | Shared architecture/spec contract | User or approver designated by the project | Design it in the [architect skill](../../skills/architect/SKILL.md) after approval |
| 6. Does it decide what to build across tasks and what to do first? | Product direction | User | Premise, scope, and priority checks in the [requirements playbook](../../skills/poteto-mode/playbooks/requirements.md) |
| 7. Is it a product-behavior rule that other tasks must follow after this task ends? | Service policy | User and project-designated specialist owners | Return it to the decision owner and specialist procedure that AGENTS designates |
| 8. Does it decide this task's scope and completion criteria? | Feature requirements | User | [requirements playbook](../../skills/poteto-mode/playbooks/requirements.md) |

If a question cannot be answered with confidence, move to the next. If the kind is still unclear at the end, treat it as service policy and return it to its owner. Find project-specific owners and evidence in the declarations AGENTS links. Follow each path's skill or playbook for its execution conditions and procedure.

Service policy constrains UX and technical design. UX and architecture/spec constrain each other.

## Decision authority and returning open decisions

- Reuse valid existing decisions and approvals. Return only the parts that must change or are still undecided to their owner.
- Within existing approval, the agent decides reversible internal design and development plans and proceeds. User decision points and action authority that the project or pustack sets separately, such as uncertain TDD applicability, still apply.
- When returning, state the decision needed, its owner, the dependent scope, and the condition for resuming. A worker returns to its parent.
- Hold only the scope that depends on an open decision and continue independent work. A "do not stop" instruction does not grant authority over decisions that were not delegated.
- When a task applied this classification, its report distinguishes what was decided directly from what was returned, and to whom.

Do not add a separate work stage, dependency ledger, or classification-checking script for this.

## Choices that look like implementation discretion but are not

The following need a new choice when no existing decision covers them.

- Choosing a default to supply when a value is missing. Service policy.
- Choosing whether a missing value leaves the output empty or raises an error. Service policy.
- Choosing a duration or limit that the requirements do not give. Service policy.
- Choosing whether to pass the same absent meaning to another system or task as null or as an omitted field. Shared contract.
