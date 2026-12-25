# Project setup criteria

## Declarations in AGENTS.md

### Reference documents

**Required.** Declare a canonical location or `none` for each of higher-level product documents, service policies, and shared architecture/spec contracts. When a canonical source exists, also give its decision owner and the sections or items to cite. When there is no service policy, name where confirmed decisions are recorded.

### Recording and handling change requests

**Required.** Declare where change requests, such as feature additions, bug fixes, and document fixes, and their progress are recorded. For document-based management give the storage path and naming rules; for GitHub Issues give the repository, types, states, relationships, and ownership criteria. Also link where the forms in use are.

Link the project procedure that decides which stages a change request goes through among requirements, design, implementation, verification, and review. Conditions for skipping stages and the rules for state transitions and approval must also be findable in that procedure. Apply the common classification in `references/common/planning.md`, and declare project-specific exceptions and term mappings to another system in AGENTS, if any.

When both documents and Issues are used, set the canonical source and synchronization direction for each of requirements, plans, and progress.

### Verification criteria and execution environment

**Required.** Declare where to find the project's verification criteria, execution commands, environment, when they apply, and exceptions. Linking existing code, settings, CI, or harnesses is fine. When the project has code, also declare where the static check commands for each stack are defined. For a check required by `references/common/testing.md` "Static checks" that the project does not use or has not adopted yet, record the exception and the reason. You may also declare which language server to use for each stack, but not whether it is installed, its version, or its path. A separate test guide, a particular verification skill, a language server, or model and effort declarations are not conditions for common setup completion.

### UX and Design System (DS)

**Required.** Declare the DS status as one of `none`, `building`, `in use`, or `not applicable`. For `building`, link the draft location and scope of use; for `in use`, link the canonical location, surface standards, and change-management criteria. Declare `in use` only when the project's adoption and approval conditions are met.

Use `not applicable`, with a reason, for scope that has no UI or does not deal with UI. If the scope of `not applicable` differs from the completion record, also give that scope. It does not replace an existing `building` or `in use` declaration. When UI work arises, update it to one of the other three states.

For scope that has a UI (scope whose DS status is not `not applicable`), also declare the following. If a folder or gallery does not exist yet, write where it will be created.

- **DS definition location:** the folder that holds tokens, contracts, the registry, and the DS decision log. Write it separately from the location of token and component code. ux-mode sets the file names; if a document is already maintained elsewhere, write that path. If there is none yet, set it when starting a DS draft or the first alignment.
- **Screen definition location:** the folder that holds the screen index and screen definitions. ux-mode sets the names of the files under it (screen index, screen definitions), so do not write them separately.
- **Sketch location (optional):** the one folder where every session keeps its lo-fi sketches and the gallery that lists them (`index.html`), from the first draft. If it is not declared, it is `sketches/` in the screen definition location. When sessions work at the same time in separate worktrees, write a path that leads all of them to the same folder.
- **Surface and command settings:** for each shipping surface, the stack, where the run, build, preview, and test commands and the capture method are defined, and the entry locations of the UI code screen gallery and the UI code component gallery. For the detailed items, follow `skills/ux-mode/references/surfaces.md` "Surface and command settings." For an undecided surface, write undecided and the decision owner; for a surface with no code yet, write only the stack.
- **Platform baseline values:** the canonical location of values the product set, such as touch targets and minimum font size. If they are not set, write `undecided`.
- **Web accessibility target level (optional):** only a project that must meet web accessibility writes the WCAG level (A, AA, AAA). If it is not declared, it is not mandatory, and setup does not report it as missing or ask for a value.

Do not require these declarations for work that only fixes product copy.

### Specialist procedures and authority

**Conditional.** When the project defines additional specialist procedures, declare their triggers, execution stage, prerequisites and responsible skill, reference documents, and inputs. Also link the required results, judgments, and approvals, the next owner, and the return and resumption conditions on failure. To state that there are none, write `no additional specialist procedure`.

When the project sets additional authority scope and approval conditions for writing, Git, deployment, external transfer, cost, or deletion, link those criteria. A declaration in AGENTS does not widen the user's request, existing approval, or host permissions.

## Judging setup completion

Setup is complete when every required declaration is in AGENTS.md and the linked current criteria have actually been checked. Conditional declarations are also included before completion when their condition holds. A DS draft under `building` has its scope of use checked and is kept distinct from the current canonical source. Undecided figures, scenarios, approvals, or specialist judgments for individual tasks do not block setup completion. In the UX declarations, folders and galleries for which only the location to create them is set, and surfaces, stacks, commands, and platform baseline values written as `undecided`, do not block setup completion. Hold only the work that needs those values.

When a required declaration or link is missing or incomplete, return `Setup preparation required`; when a contradiction between required criteria cannot be resolved, return `Conflict`. State the remaining items, missing elements, where to fill them, the decision owner, and resumption conditions. Do not guess undecided values to fill them in as complete.

Even after setup is complete, when an individual task lacks inputs, judgments, or authority, return only that scope as `Partial hold` and continue independent scope. When the original request can proceed, report `Ready`. Setup preparation, read-only investigation, help, prose editing, and scratch work outside the repository are not blocked by incomplete setup. Product work that creates or changes product code, canonical documents, plans or Issues, or UX artifacts proceeds after setup is complete.

## Setup completion record

After setup is complete, leave the following record in AGENTS.md within approved scope. Its heading is `pustack execution link`, the only H2 with that name outside code fences. A request only about models, or only for an explanation, does not create or change the record.

```markdown
## pustack execution link

- Setup state: complete
- Applied scope: <project root and the subscopes included or excluded>.
- Actual package: <real path of the pustack used for this setup>.
- Instructions checked: <real path of each applicable instruction file>.
- Checked at: <date, and where in existing records the check result is kept>.

Within this completed scope, ordinary work, new sessions, and workers do not automatically reread setup or project-contract. Setting changes go to AGENTS and the document that owns the setting, and do not reset the completed state. This record does not replace the current task's approval, required checks, specialist judgments, or action authority.
```

Record only the scope and values actually checked. Placeholders or a "checked" phrase alone do not count as complete. When there is no existing work record to keep the check result, keep it in the report only. Without write permission, return the draft record and its unapplied status. When required setup is actually met and only writing the record is impossible, also leave a check result matching `setup-pustack` "Completion result without a written record" in the existing report. Keep an unwritten record distinct from incomplete setup. `setup-pustack` owns the order of writing and rereading.

The completion record applies only to the scope written in it. Projects outside that scope are set up separately, without resetting the existing completed scope. After completion, ordinary skills, new sessions, and workers do not reread this file. When settings change, update AGENTS and the document that owns the setting together. Each task carries out its own actual execution, verification, and specialist judgment.
