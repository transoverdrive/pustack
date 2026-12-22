# Epic master

> Field names and placement follow the project form AGENTS links. Do not reduce project-specific required content.

## Requirements portion (filled by requirements)

### Identification and state
Location and current state of the canonical management source. For documents give the file and section; for registered Issues give the actual ID and URL. Mark a draft written before registration as unregistered.

### Purpose
Whose problem, what problem, and why solve it now. If conditional premise checks were done, point to the premises, evidence, and assumptions.

### Scope and non-goals
What is in (In), what is out (Out) and why, what is deferred and the conditions for revisiting. Write boundaries as result units.

### Overall acceptance criteria
Observable conditions for considering the whole Epic done. Write them so they can be judged true or false, and move undecided values to open items.

### Classification rationale and result units
The rationale for Epic and for Full/Lightweight (`references/common/planning.md` "Common classification"), and the result units and boundaries to be accepted independently. Explain with result units, transitions, and recovery, not file counts or duration.

### Source living documents
Locations and items of the service policies, shared contracts, DS, surface standards, screen definitions, and higher-level product documents relied on. Read only "Check source documents" in `skills/poteto-mode/playbooks/requirements.md`, and write sources, current behavior, post-change behavior, and open items.

### Decisions and open items
What was decided and on what evidence; for open items, the content, owner, when they will be resolved, and the affected scope.

## Technical portion (filled by the planning owner)

The depth and extent of the technical portion follow `references/common/planning.md` "Authoring responsibilities by path."

### Technical overview and boundaries
Systems and boundaries that change. If a design was used, give its location. There must be no decision beyond the requirements portion's scope; if there is, return it to requirements.

### Child plans and dependencies
Location, order, and waiting relationships of the plan for each child result. Point to actual documents, sections, and items, and mark those not yet written as "planned."

### Integration verification
What to check after combining the child units, and how. Include only the live and performance observations that actually apply.

### Transition and recovery
The order of moving consumers and how to roll back. Connect consumer transition to cleanup of the old path.

### Living documents this task updates
The living documents and items this Epic changes, and the update owner or where to return the update. When no update is needed, write `none` with the reason. Update criteria follow `references/common/planning.md` "Work management."

### Exit conditions and references
Conditions and authority for closing the Epic, and related documents and PRs. Point to actual acceptance, required checks, and closure authority; do not close on merge, CI, or board state alone.
