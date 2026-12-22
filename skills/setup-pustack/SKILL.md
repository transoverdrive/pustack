---
name: setup-pustack
description: "Set up a pustack project's AGENTS.md and model and reasoning budget. Use for /setup-pustack, explicit requests to set up, change settings, or explain setup, or when product work in a scope without completed setup needs setup filled in. Within the AGENTS scope marked as set up, do not read or start this skill without an explicit request. Do not use for product work itself."
---

# Setup pustack

Paths under `references/common/`, `integrations/`, and `docs/harness/` in this file are relative to the directory directly above `skills/` in this file's resolved real path.

## How it runs and shortcut entries

| Request | Order |
|---|---|
| Bare `/setup-pustack`, new adoption, full setup | 1 → 2 → 3 → 4 → 5. Do not first ask the user to choose a route |
| AGENTS preparation only, or product work in a scope without a completion record | 1 → 2 → 3 → 5. Do not add model questions |
| Setting or changing only the model and reasoning budget | 1 → 4, then report only the model results and stop. No AGENTS preparation, verification-skill offer, or readiness judgment |

For a partial request, perform only the stages it needs. Reuse valid settings and approvals you already have, and do not re-ask or overwrite declarations that are already satisfied. When a stage lacks inputs, authority, or tools, return that dependent scope and its conditions for resuming, and continue the independent stages. Without write approval, carry the work through investigation and an update proposal.

When only an explanation is requested, answer from the relevant sections and do not write settings or state.

## 1. Check host, package, and needed dependencies

Do this read-only, and do not install or repair anything automatically. Do not make the presence of every external tool a common completion condition.

- Confirm the directory directly above `skills/` in this file's resolved real path as the package root. Check by resolved real paths that `skills/`, `references/`, `integrations/`, `templates/`, `docs/harness/`, `agents/`, and `vendor/egm/` open and belong to the same package as this skill. If the root cannot be identified, return only the scope that depends on those assets as `BLOCKED`.
- Check only the external tools that this request's features need. Without formal verification, do not check Java or TLC wholesale.
- Reuse valid results from the same session that have not changed. When something has changed, recheck only what it affects. Report what opened, what is missing, and what cannot run because of it.

## Project setup preparation

AGENTS links declarations to the canonical sources that own them. Do not copy common methods, detailed policies, DS values, or template bodies into it. Short project-specific settings may be owned by AGENTS. Whether a separate test guide is required follows `references/common/testing.md` "Ownership boundaries."

### 2. Survey and compare current state

Confirm the target project root and work subscope, the original product request that led to this preparation, and the scope of write approval. Do not write operating conditions that apply only to this request in AGENTS (`references/common/planning.md` "Work management"). Check the target's AGENTS and the applicable parent and child instructions.

Read AGENTS and the instructions it links, the files the host passes in, and existing plan documents, Issue forms, policies, test settings, CI, DS, screen definitions, the stacks and commands of shipping surfaces, and UI code galleries. Also look for live verification methods (`verify-*` or an existing harness) and formal verification skills. Compare against project-contract "Declarations in AGENTS.md" and separate what is satisfied, what can be drafted from repository facts, what needs the user's choice, and what conflicts. Do not count a verification skill that does not exist yet as an existing method.

### 3. Write or improve AGENTS through dialogue

Present what the repository confirms, such as the stack, command and CI locations, and release surfaces, as a draft with its evidence. Link where commands are defined instead of copying their bodies. Compare static checks with the table in `references/common/testing.md` "Static checks." If a required check has no tool, ask whether to adopt it later or not use it; do not install it during setup. Either way, record the exception and the reason (adoption planned or not used) in AGENTS. If adoption is planned, report it as follow-up work. When it is unclear whether something is a fact or a choice, treat it as a choice and ask. Ask about open choices with the question tool the current harness provides, or in conversation if there is none.

- Instruction links: if only host files exist without AGENTS, setup is not complete; write AGENTS within the approved scope. Ask whether to move or link existing instructions only when needed. Even when AGENTS exists, check the host instruction files' link targets, their own instructions, and conflicts. Add a link within the approved scope only when the current harness's project-instruction loading and the applicable AGENTS require it, and keep their existing host-specific instructions. When direct reading is enough, do not require a new link file.
- Canonical designation: among several candidates, drafts, or retired material, ask which is the current canonical source.
- Compare the applicable declarations in "Declarations in AGENTS.md," ask only about unmet choices, and apply the answers. Undecided matters for individual tasks are returned with their dependent scope under "Judging setup completion."
- For `none`, DS status, UX location, and specialist procedures, check the requirements of the matching declaration paragraph and decide only the missing elements.
- For the UX declarations of scope that has a UI, draft the locations found in the repository, and where there are none, propose where to create them (for UI code galleries, a development-only path left out of the production build and navigation). Setup does not create folders, screen definitions, or galleries.
- Decide the scope of authority for writes, Git, deployment, external transfer, cost, and deletion, and the priority among instructions and policies and how conflicts are resolved.
- Optional model declaration: to keep per-host model and effort values in the project AGENTS too, write them within the approved scope to match `docs/harness/model-selection.md` "Values in project AGENTS." Do not require this as a mandatory declaration.
- Language server (optional): when the project has code, find the language server for each stack in the `references/common/testing.md` "Static checks" table, check the current host's support, plugin, and executable, then confirm it works with a real reference query. If it is missing or does not work, show what is missing and the install command, install only what is approved, and check again. In AGENTS, write only which server to use, such as `Language server: Python → Pyright`. Whether it is installed, its version, and its path differ by computer and host, so leave them out of AGENTS and put them only in the report. Declining, or a host without support, does not block setup completion.

Apply only confirmed facts and settled choices to AGENTS, minimally and within the approved scope. Without approval, return the update proposal and the remaining choices. If you wrote anything, actually reread AGENTS and the owning documents it declares, and compare them with project-contract. Review of the change itself follows the common C3 suited to its impact. If a project-owned document is missing required content or the documents disagree, include in the update proposal the minimal change directly needed for setup. Do not route around it by creating another canonical source.

## Model configuration

### 4. Configure models for the host and current state

`docs/harness/model-selection.md` sets tiers, roles, AGENTS values, and inheritance order. Permitted call values come from the current harness's schema; the storage location, format, and read timing of pustack role values come from model-selection "Role values." Model and effort for ordinary roles and panel seats follow that file's "Choosing values" and "Panels."

First decide the route with the capability table in 4.1. Read an existing file in 4.2 only on a route where values can be specified and stored. If the existing file is valid and has no line to update, summarize it and ask once whether to keep or change it. If kept, skip 4.3 through 4.5. An explicit request to change models does not get the keep question again.

#### 4.1. Find usable models

| Independent axis | Condition | Action |
|---|---|---|
| Model specification supported/allowed | Not possible or not allowed | Do not require value choices, and skip 4.2 through 4.5. Report inheritance and limits in 4.6 |
| Model specification supported/allowed | Possible | Find permitted call values in the current harness's model list and schema. If they cannot be found, ask only for those values. Do not write values you have not confirmed |
| Role storage location | Values can be specified, but there is no storage location | Skip 4.2 through 4.5 and store nothing. Report how AGENTS declarations map to permitted call arguments in 4.6 |
| Role storage location | The location exists, but the file does not | Start with empty roles; the file can be created within the approved scope in 4.5 |
| effort | Not supported | Do not ask about budget, compute caps, or compare effort. Keep the existing budget line |
| effort | Supported | Apply the budget cap only to new choices. Do not automatically lower stored higher values |

`inherit-parent` and `auto` are not call model names; they mark a request for inheritance. Their actual mapping and effort choice follow model-selection "Choosing values." Hold only the scope that lacks model input.

#### 4.2. Read current state

If a file exists at the storage location in model-selection "Role values," read it and treat its `# budget` line and role values as the current choices. Otherwise start with no role values (following model-selection "Choosing values" and "Panels"). Lines for roles not in 4.5's role list (`hardest tasks`, `architect runners`, and so on) belong to retired roles; drop them. Only on the effort-supported route, put `# budget: unlimited` → `large` into the update proposal. Leave every other value as is, since it is the user's choice. Report the lines dropped or changed. The actual write happens in 4.5.

#### 4.3. Budget, application, confirmation

**(a) Ask the budget.** Only on the capability table's effort-supported route, use the question tool to show these three choices exactly. Also report any recorded budget.

- `large — xhigh reasoning`
- `medium — high reasoning`
- `small — medium reasoning`

**(b) Keep current values.** On the effort-supported route, the cap for new choices is large=xhigh, medium=high, small=medium. Do not lower stored higher values; report them in (c). Keep `inherit-parent`, `auto`, and empty roles. When there is no file and role values are empty, show the product AGENTS' per-host tier or task values (if any) as proposals in (c). Store them only when the user accepts them in (c).

**(c) Show the roles and confirm.** Show every role with its value. Label a role with no value "no value (follows model selection)," and a value that cannot be found "choice required." Ask whether to accept as is or change specific roles. The choices are the values found in 4.1, `inherit-parent`, `auto`, and "no value (follows model selection)." Keep current values by default and select only the roles to change.

- Explain that ordinary role values are used for low and mid tier work, and panel role lists within the exception scope of model-selection "Panels." How project declarations apply follows "Choosing values."
- Values of panel roles (`arena runners`, `interrogate reviewers`) are lists. Unless a project declaration replaces the list, its length is the default seat count, and inherited entries count too. The actual headcount and reduction conditions follow the calling skill.
- `arena cross-judge pool` is also a list, but arena launches only one judge. Only values from a different vendor than the parent are tried, in list order, so write them in the order you want. `inherit-parent` and `auto` entries never judge.
- `swarm workers` is the value every swarm worker uses, unless a race or comparison assigns a different model per arm.

#### 4.4. Validate

Every actual model value written must be a permitted value confirmed in 4.1. On the effort-supported route, check the cap for new choices and that nothing exceeds xhigh. `inherit-parent` and `auto` pass. If a choice cannot be used, stop and ask again.

#### 4.5. Write

Only when the current request and approval allow writing the role-value file, use only the storage location and format set by model-selection "Role values." Do not invent a new location or settings format. Without approval, do not change the file; return the update proposal and the authority needed. Write the comment lines, the `# budget` line when effort is supported, and one line per role that has a value, using the same role names as poteto-mode. Change only this file's pustack lines (comments, `# budget`, role lines) and leave any other lines the user added. Do not change host settings files outside the storage location, `AGENTS.md`, or host instruction files. Shape (format details such as frontmatter follow model-selection "Role values"):

```
# pustack models per role. Records ordinary role values and panel seat lists.
# Value choice, inheritance, and panel exceptions follow docs/harness/model-selection.md.
# Deleting a line sends that value to the canonical source's next candidate. Panel headcount and skip conditions follow the calling skill.
# budget: large (xhigh)
<role>: <value>
```

When effort is not supported, do not create or update the example's `# budget: large (xhigh)` line; keep the existing budget line and write only model values. The role names are `feature, refactoring`, `bug-fix`, `perf-issue`, `hillclimb`, `judgment and prose`, `swarm workers`, `arena runners`, `arena cross-judge pool`, and `interrogate reviewers`. Panel role values are comma-separated lists.

#### 4.6. Report

If you wrote the file, actually reread it to confirm the approved changes and that the user's lines were kept, and report the storage location and when it is actually read. Distinguish the stages skipped because of the capability table, with their reasons. Report, without changing them, existing values you only read that are not among the current permitted values. Distinguish requested values, omitted call arguments, the host's default delegation settings, and actually observed values; return inheritance mismatches and unmet required conditions under model-selection "When a value cannot be specified." For a model-only request, do not create or change setup state; return the model results, what was stored or not or the update proposal, inheritance, `UNVERIFIED` items, and remaining inputs, and stop.

## 5. Verification-skill offer and final readiness

### Verification-skill offer and linking

This applies only to the default full flow and to AGENTS preparation requests. Reuse the existing live verification methods, harnesses, and formal verification skills found in stage 2.

Read `references/common/testing.md` "Creating and maintaining project verification skills" and apply its conditions, approval, one-offer-per-request rule, and reuse-of-refusal contract. For an approved creation or maintenance, read the actual skill file in the package that it names. If it cannot run, return the draft, remaining decisions, and conditions for resuming. Within the approved scope, link the actual location and conditions of use of existing verification skills or harnesses, and of skills whose creation completed, in AGENTS' own verification settings. Do not copy the body of a verification method. Without approval to write the link, return only the update proposal, and do not write the path of a skill that does not exist yet into AGENTS.

### Recheck after the final change and report

On the new-adoption and AGENTS-preparation routes, after applying the required settings and finishing the final check below, record `Setup state: complete` under that scope's `pustack execution link` heading in AGENTS. The wording follows `integrations/project-contract.md` "Setup completion record," written within the approved scope. Actually reread AGENTS to confirm the state, the scope, and that existing user content was kept. If applying the required settings or the final check is incomplete, failed, or interrupted, do not record completion. If writing is impossible, report the state update proposal and that it was not applied. If only writing the record is impossible, include the completion check result below in the existing report. Do not reset an existing completed state through ordinary work, a new session, or a worker run.

If stage 3 or this stage wrote files, **after the final change is done**, actually reread AGENTS and the documents it declares by location. Check against project-contract "Declarations in AGENTS.md" and "Judging setup completion" that they match the approved content and the original product request. Without writes, judge from the current actual files. Items already checked in the same session are rechecked only for the affected portion, and review of the change itself follows the common C3 suited to its impact.

Report whether setup is complete and how far the original request can proceed, per project-contract "Judging setup completion." Judge against the original product request if there is one, otherwise against settings that let product work start, and do not block this setup request itself. If only an update proposal was returned and required settings are still missing from the current files, also mark `Setup preparation required`, and mark unresolved conflicts `Conflict`. Do not judge overall readiness as failed only because a model declaration, role-value file, verification skill, or optional tool is absent.

Report together what was filled and its evidence, the model configuration result (if stage 4 ran) or that the model stage was skipped, the verification-skill result, remaining decisions, held dependent scope and its conditions for resuming, independent work and read-only investigation that can continue, and the next action, then stop. Do not create a new settings format, fixed keys, a manifest, a standing checker, a readiness certificate, or a separate dependency record file.

### Completion result without a written record

When the required settings have been applied to and confirmed in the actual files and only writing the completion record is impossible, leave in the existing report the actual package, AGENTS, and linked canonical source paths, the scope and content checked with evidence, and why the record was not written. An unapplied settings proposal or a parent's bare claim of confirmation is not a completion result.

In the current request and session, reuse only the checked scope whose actual target, current instructions, and settings still match. Pass this result to a worker in its kickoff. If another main session receives only this result and there is no completion record, setup checks the current settings. Do not create a separate certificate file.

## Do not

- Move automatically from setup into product implementation, planning, UX production, or deployment. Resuming the original request is continued, within the approved scope, by the skill that received it, using the AGENTS completion record and the linked canonical sources.
- Overwrite host settings files wholesale.
