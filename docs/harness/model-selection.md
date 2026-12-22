# Model selection

Use this file immediately before delegating to choose a model and reasoning effort. Read saved role values under "Role values" below, and call arguments from the current harness's schema and settings.

## Order

1. Choose a tier for each unit you delegate with the questions under "Tiers." If the answers still leave it uncertain, choose the higher one.
2. For ordinary roles, check scope under "Role values"; for panels and different-vendor review, under "Panels."
3. Read "Values in project AGENTS" and choose model and effort under "Choosing values."
4. Check any saved role values you need and the current harness's schema and settings, and map the chosen values to call arguments. Check support, permission, and validity under "When a value cannot be specified."
5. Record in existing work records as described under "Records."

## Values in project AGENTS

Read the current host's declaration from the applicable AGENTS.md "Models" section, an equivalent existing section, or a linked canonical source. A casual mention of a model is not a declaration.

AGENTS holds a link to this file and the project's own model and effort values and exceptions; it does not copy the tier table. Distinguish main-session defaults from delegated-work values and write model and effort separately, without requiring new keys or file formats.

Model declarations are optional. Without values, follow "Choosing values." A missing declaration does not fail project readiness and is not a reason to require one.

## Tiers

Set the tier for each unit you delegate, not for the whole task. Independent review, audit, and repair of a review FAIL unit are high regardless of the questions. For everything else, use the tier of the first question, from the top, that you answer yes. The table gives examples.

1. Must the worker decide a design, policy, cause, or final verdict? → High
2. If the result is wrong, would it do serious harm and be hard to catch with checks or with user approval already planned, or would it be expensive to reverse? → High
3. Do the input and rules alone determine the result, and can you compare it right away? → Low
4. None of these → Mid

| Tier | Work |
|---|---|
| Low | Mechanical work without semantic judgment: grep comparison, finding files and call sites, collecting logs, making lists, fixing settled notation, passing on, waiting for, and collecting results. Interpreting a policy or contract is not low, even in a short document |
| Mid | Implementation and test writing with settled owner, requirements, and design, screen code with settled requirements and skeleton, code or record exploration that answers a set question, file moves or mirrors, migration by a fixed procedure. If unsettled design or policy interpretation turns up during execution, return it to main |
| High | Architecture and ownership decisions, decisions on UX direction, design system definition, and whether to share a component, policy and numeric interpretation, specialist audit, fresh independent review, debugging with an unknown cause, concurrency or security implementation that checks rarely catch, data transitions that are expensive to reverse, synthesis of several results, repair of a review FAIL unit |

Ordinary high work inherits main's model and effort. That does not mean choosing the most expensive model. Role values and budget never lower the responsibility tier of review, audit, independent review, or FAIL-unit repair. Exceptions to model and effort choice for panels and different-vendor review follow "Panels."

Test and command runners get their tier from their actual responsibility; independent review that judges their results is high. Repair of a nonblocking finding gets its tier from the work itself; do not treat every finding as FAIL repair.

When low or mid work fails twice on the same brief, main raises it one tier and gives it to a fresh subagent. If the brief or the environment caused the failure, fix that first and keep the tier. If the raised tier still gives the same model and effort as the earlier attempts, do not delegate it again as is; main splits the work or changes the approach. Repair of a review FAIL unit is high regardless of the number of failures.

## Role values

pustack keeps a separate role-value file only for Claude Code, at `~/.claude/rules/pustack-models.md`, and does not create one for Codex, Hermes, or Antigravity. When the session did not supply values, read the roles you need from this file. The file has no frontmatter. A value with effort is written `<model> <effort>`, and the last word is the effort. If effort is unsupported, write the model only. Reading saved values does not authorize running setup, writing, or asking budget questions.

| Role | Work |
|---|---|
| `feature, refactoring` · `bug-fix` · `perf-issue` · `hillclimb` | Low- and mid-tier implementation in those playbooks |
| `judgment and prose` | Low and mid work without new judgment, such as prose for settled content |
| `swarm workers` | Low-tier mechanical edits, swarm's default workers, low- and mid-tier exploration and test and command runs |
| `arena runners` · `arena cross-judge pool` · `interrogate reviewers` | Seat lists under "Panels" |

A role name does not fix a tier. If an ordinary role value does not fit the work's tier, substitute a permitted value that fits and say why. Do not create a separate role table or selection policy.

## Panels

arena candidates and the different-vendor judge, interrogate's multi-model review, and review that explicitly requires another vendor, such as show-me-your-work, are exceptions to ordinary inheritance in model choice. The work's responsibility and required review criteria stay. The calling skill owns seat count, list order, reduction, and skip conditions.

Apply "Choosing values" for explicit requests and AGENTS precedence to model and effort separately. If AGENTS sets a seat list, use that list; if it sets only individual seats or effort, apply just those items ahead of the role list. If no list applies, follow the calling skill's fallback. arena and interrogate runners may pick distinct permitted models, but arena's cross-judge is skipped when neither AGENTS nor the role values provide a candidate list. For different-vendor review without a role, choose a model that meets the conditions on an approved route.

Another vendor needs an approved route, credentials, and scope. Find the actual call method in the current harness's tools and schema and the approved provider route. Without a route, or when a value is invalid or rejected, apply "When a value cannot be specified" and the calling skill's reduction and skip conditions. When diversity such as another vendor is a required condition of the current request, project contract, or calling skill, return the unmet scope as `NOT RUN`.

Return the headcount, models, and vendors that actually completed, plus missing seats and skipped judges. One model playing several personas is not multi-model success, and another model from the same company is not another vendor. Supplementary scoring whose vendor was not confirmed is not a successful cross-vendor review.

## Choosing values

### Main session

AGENTS session defaults guide session startup. When they are absent or differ from the actual session, use the current session's model and effort. This is not a rule to ignore values declared separately for delegated work. For an explicit user or higher-host instruction about main, compare it with what is supported and with the actual session, and report mismatches and alternatives. This procedure does not change the running main settings or claim to have changed them.

### Subagents

Apply explicit model and effort requests from the user or higher-host instructions for the current delegation first. If they differ from the tier's default inheritance, follow them without relaxing required review conditions or authority. Within that, read model and effort separately in the order below. When one item is empty, only that item moves to the next candidate. Valid saved role values still apply even when AGENTS has no host block at all.

| Scope | Model | Effort |
|---|---|---|
| Ordinary high work | Main inheritance under "Tiers" | Main inheritance under "Tiers" |
| Ordinary low and mid work | AGENTS value for that work or tier → saved role value → inheritance | AGENTS value for that work or tier → saved role value → inheritance of supported current settings |
| Panels and different-vendor review | AGENTS value for that work or seat → saved value for that seat → fallback in "Panels" and the calling skill | AGENTS value for that work or seat → saved value for that seat → inheritance of supported current settings |

When low or mid work has neither an AGENTS value nor a role value, inherit as the table says; do not pick a new model to fit the tier.

For low and mid work, when the calling skill sets the model level (for example, the fast, cheap model in `recall`), choose the model in this order instead of the table: the AGENTS value for that specific work → the AGENTS tier value for that level (low for a fast, cheap model) → a permitted value that fits that level. These come before the saved role value and inheritance. Choose effort from the table.

When choosing a permitted value that fits the tier, map low to a lightweight model the host permits and mid to a medium model. Do not fill in fixed model names or effort defaults; rely on the host's current list, schema, and settings. Lowering the model is not a reason to lower effort separately. Do not convert one model's effort name into another's as if they were equivalent. Execution speed inherits supported current settings.

For low and mid work, use the effort as given when an explicit request, AGENTS, or a role value sets it. Only when none does and the host supports setting it, start from the setting you would inherit, raise it one step for hard or subtle work within that tier, and lower it one step for mechanical work, including a single search or command run. The cap for raising is the lower of `xhigh` and the value in parentheses on the role-value file's `# budget` line (`high` for `# budget: medium (high)`). If the setting you would inherit is already at or above that cap, use it as is without raising it. Never exceed a cap received from the parent, whether or not you adjust the effort.

### Inheritance

When main delegates, the inheritance target is the current main; when a worker redelegates, it is the immediate parent. `inherit-parent` and `auto` choose to inherit that model; they are not markers to search for the next model candidate. Effort is chosen separately with the table above.

Omitting the model argument means using the host's default delegation route. Whether that guarantees main's model and effort is decided from the current schema, settings, and observed evidence. When the host gives a separate delegation setting precedence, record it as use of that setting and do not equate it with main inheritance. If the actually applied value was not observed, follow the `UNVERIFIED` handling under "Records."

### Explicit-only models

Never automatically choose a model that AGENTS reserves for explicit user naming, whether for roles, panels, tiers, budget, or fallback candidates. Return the reason and alternatives when needed. Even when the user names it, host support and authority for external transfer and cost must still be met.

## When a value cannot be specified

- Before calling, check model and effort support, permitted values, and the chosen combination against host-specific settings and the current harness's actual schema. Do not carry over another host's model names or setting overrides.
- If specifying an argument is unsupported or not permitted, omit that argument and record the host default route and its limits. Do not drop choices for other supported arguments.
- Without a role-value storage location, only the saved role values go unused. If model selection is supported, AGENTS values can still map to permitted call arguments. If the location exists but the file or role value does not, move to the next candidate in "Choosing values."
- Do not send a value that a pre-check shows is invalid. Do not repeat an argument or value combination that a call rejected. For the invalid item, choose again starting from the next candidate in "Choosing values" and recheck the model and effort combination. Ordinary work uses another permitted value of the same tier or inheritance; panels follow the calling skill's substitution, seat exclusion, or skip. Report the changed choice and why.
- Do not run a substitute that breaks a required model or effort condition; return the dependent scope and possible alternatives. When work that needs main inheritance is confirmed to have used another model or effort, or there is no route that meets required review or diversity conditions, return that scope as `NOT RUN` (`references/common/review.md` "Status vocabulary"). An `UNVERIFIED` value is not evidence that a condition was met; keep it as an observation limit.
- This file does not authorize installing new models, paid providers, or external transfer. Without the needed authority, return only the dependent scope.

## Redelegation

A worker redelegates only within the permission it received and its work tier. Pass on the permitted values, ceilings, and inheritance conditions for model and effort, kept distinct from the work tier. Panels, substitutes, and immediate-parent inheritance do not relax the constraints received either. Do not rank models by name or cost without evidence for the comparison.

When no value fits the constraints, or higher responsibility or FAIL repair is needed, return through the parent to main. Main assigns a new unit with the needed responsibility and authority.

## Records

In the records delegation already uses, such as kickoff, worker result reports, and the PR's `## Verification`, distinguish:

- The work tier and which scope applied: ordinary role, panel, or different-vendor review.
- The requested value and its source, the actual call argument or its omission, and the inheritance target or use of the host's default delegation setting.
- The model, effort, and vendor actually observed, with evidence. Write values read from settings as settings values; leave actual values you could not observe as `UNVERIFIED`.
- Substitutions, seat exclusions, skips, and `NOT RUN`, with reasons.

A request or a setting alone does not prove a value was applied. Do not create a selection-rationale document, certification file, or new report form per delegation.
