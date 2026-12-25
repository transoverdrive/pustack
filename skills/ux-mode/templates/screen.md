# Screen definition: <screen_id> <name>

> Keep this at `<screen_id>.md` in the screen definition location (AGENTS declaration). If AGENTS links a form, its field names and locations apply. Always rewrite it to the current state. `decide` writes the plan part, and `sketch` writes its "Lo-fi sketch" field. Other later playbooks do not overwrite the plan part; they write what should change in the decisions section.

## Plan part

### Purpose

<one job sentence: who, what, why>

### UX constraints

<constraints `decide` confirmed and their sources>

### Skeleton

- Information architecture: <sections, priority, grouping>
- Key actions: <primary and secondary actions. Placement too, if a requirement set it or there is no sketch>
- Entry and exit: <paths in and paths out>
- State candidates: <reachable candidates and the conditions for reaching them>
- Lo-fi sketch: <the black-and-white wireframe `sketch` adopted. Link to this screen in the board (`<path to the board in the sketch location>#<screen_id>`), one link per screen size. Required for new and skeleton-change screens whose definition contains G1>

### Data connections

| Area | Source and field | Notes |
|---|---|---|
| <dynamic area> | <actual field or `absent`> | <format, conditions> |

## Implementation part

> `realize` fills this in. `skills/ux-copy/SKILL.md` fills in copy keys and error mapping, and `handoff` completes connection points and perf constraints.

### Spec

- Shared item references: <for each shared item used, its registry ID; or, for a local composition two or more screens use, its location, why it was kept local, the screens that use it, and the recheck condition>
- Layout tokens: <names of the tokens used for spacing, size, grid, and breakpoints. Mark provisional tokens>
- Base DS value sources: <source and version of values taken from `systems/` materials or official documentation. Blank if none>
- Motion: <transition and feedback motion with the tokens used, and what replaces it under reduced motion. "None" if the screen has no motion>
- Edges: <boundary conditions such as long text, the largest values and very many items the data contract allows, enlarged text, supported widths and window changes, and failed images, and what is shown then>
- Acceptance: <observable conditions for judging that this screen was done right>

### State matrix

| State | Condition for reaching it | Display and possible actions | Transitions | Recovery path | Grounds |
|---|---|---|---|---|---|
| <state> | <condition in the data, permission, or error contract> | <what is shown and what can be done> | <states it comes from and goes to> | <the way back after failure or interruption> | <in the state candidates / added by `realize`, and why> |

States not applied: <states that were candidates but are not reached, with the reason>

### Copy keys and error mapping

| Element or state | Copy key | Error code | Notes |
|---|---|---|---|
| <screen element or state> | <key in the product copy file; if there is no copy file, a proposed key and the copy> | <the corresponding code in the error contract; blank if none> | <length limit, truncation, open items> |

### Code connections

| Surface | UI code location | Connection point |
|---|---|---|
| <surface ID> | <path of the screen code. When it moves to the product at release, change it to that path> | <the product path to move the screen code to (blank if it is already in the product path), and, for each piece of data and action, where to supply it (hooks, services, stores, view model, repository, and so on)> |

### Implementation notes

- Mock boundary: <fixture location and its data, and the real source to connect instead in the shipping app>
- Perf constraints: <qualitative constraints (font subsets, image specifications, deferred rendering of long lists, motion cap, target device class)>

| Metric | Target | Source | Measured by |
|---|---|---|---|
| <metric> | <value> | <location of the product input> | <who measures with what> |

If the project does not require numeric budgets, write `N/A` with the reason instead of the table.

### DS version pins

- Product DS: <the version this screen is based on now. For a screen built before DS approval, "provisional" until it is converted>
- Surface canon: <for each surface, the canon it is based on and its version>

## Decisions

- Authoring mode and grounds: <new or skeleton change / condensed / reverse-documented (with condensed if it was condensed later), and why. `playbooks/decide.md` "Direction and G1">
- Grounds for the plan part: <G1 approval or reverse-documented judgment, its Epic/CR, date>
- Reasons for rejecting skeletons and the sketches that competed to the end: <the sketch itself or its path, and reasons for rejection>
- Per-platform application and departures from conventions: <surface, difference, reason>
- Accepted deviations: <content, reason, where the approval is recorded>
- Open items: <content, owner (role), when it will be resolved, affected scope>
