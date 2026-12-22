# Full CR

> Field names and placement follow the project form AGENTS links. Do not reduce project-specific required content, and complete this one document whether there is one execution unit or several.

## Requirements portion (filled by requirements)

### Purpose and symptoms
What the problem is and why change it. For a bug, the observed symptoms. Write the target and the problem concretely.

### Scope and non-goals
What changes, what does not and why. Write the boundaries clearly.

### Acceptance criteria
Completion conditions that can be judged true or false by observation. Move undecided values to open items instead of inventing them.

### Classification rationale
The rationale for CR and Full (`references/common/planning.md` "Common classification") and the risks that need their own design (shared contracts, data transition, authority, migration of several consumers, operational risk, and so on).

### Source living documents
Locations and items of the policies, shared contracts, DS, surface standards, screen definitions, and higher-level product documents relied on. Read only "Check source documents" in `skills/poteto-mode/playbooks/requirements.md`, and write sources, current behavior, post-change behavior, and open items.

### Decisions and open items
What was decided and on what evidence; for open items, the content, owner, when they will be resolved, and the affected scope.

## Technical portion (filled by the planning owner)

### Technical cause and approach
The cause (for a bug, the confirmed cause) and the chosen approach. If a design was used, give its location. If the cause is not confirmed, leave it as an investigation result and do not write it as settled.

### Changes and consumers
Execution units (one or several) and, for each, the change locations, production locations, direct consumers, and prerequisites. Connect items 1–5 of `references/common/planning.md` "Writing plan units" for each unit.

### Tests and regressions
Normal, boundary, counterexample, and failure cases; existing and planned checks; checks that prevent regression; whether live and performance observation apply. Mark planned items as "planned."

### Transition and recovery
The order of moving consumers and how to roll back. Connect consumer transition to cleanup of the old path.

### Living documents this task updates
The living documents and items that change, and the update owner or where to return the update. When no update is needed, write `none` with the reason. Update criteria follow `references/common/planning.md` "Work management."

### Evidence and completion conditions
Evidence that shows completion, and closure authority. Point to actual acceptance and required checks.
