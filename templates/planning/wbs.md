# WBS

> This document is the source for the schedule, durations, and prerequisites. The HTML beside it is made from here; do not edit it. `skills/poteto-mode/playbooks/wbs.md` explains how to make it.
>
> The script reads the `<!-- wbs:... -->` marks and the column order of the tables under them, so do not change those. Section titles, column names, and explanations can change. The rows below are examples.

## 1. Scope and completion criteria

Write only the overall scope and completion criteria. The requirements and completion criteria of each Epic and task belong in its Issue or the Epic master.

- **In:** what is being built
- **Out:** what is not being done and why. Include the IDs of excluded requirements
- **Completion criteria:** write them so they can be judged true or false
- **To decide:** what is undecided, who decides, and by when

## 2. Settings

In `days_off` write weekdays (`sat, sun`) or dates (`2027-01-01`) off, in `first` the tasks to start first, and in `repo` the Issue repository as `owner/name`. Fill in `requirements` (the relative path from this document to the requirements document) and `requirement_id` (a regular expression for requirement IDs, such as `REQ-\d+`) together to find requirements that appear nowhere in this document. Leave unused values empty.

<!-- wbs:settings -->

| Setting | Value |
|---|---|
| title | Example WBS |
| goal | What works by when |
| lang | en |
| start | 2027-01-04 |
| approvals_per_day | 3 |
| sessions | 4 |
| days_off | sat, sun |
| first |  |
| repo |  |
| requirements |  |
| requirement_id |  |

## 3. Lanes

A task ID is 1 to 3 capital letters and a number (`B1`, `API12`), and the letters are the lane. Split lanes so that no two edit the same files. For a lane that uses no session, such as what the user does in a console, write `0` in the last column.

<!-- wbs:lanes -->

| Lane | Work | Edits alone | Tasks at once | Sessions per task |
|---|---|---|---|---|
| P | External setup | External consoles | 2 | 0 |
| D | Requirements and design | `docs/` | 2 | 1 |
| B | Backend | `backend/` | 2 | 1 |
| A | App | `app/` | 2 | 1 |

## 4. Stages

<!-- wbs:stages -->

| Stage | Condition for moving on |
|---|---|
| Prepare | The user settles the scope and policies |
| Design | The user approves the API format |
| Build | The tests of the lane that built it pass |
| Test | The completion criteria in section 1 pass |

## 5. Tasks

Durations are current estimates in steps of 0.5 days. To change one, edit this table and compute the schedule again. If a task needs approval, write who approves it in the approval column; otherwise leave it empty. Write the Issue column as `#12` or an `https://` URL. The table can be split by lane; put `<!-- wbs:tasks -->` before each table.

<!-- wbs:tasks -->

| ID | Name | Stage | Features | Result | After | Duration | Approval | Issue |
|---|---|---|---|---|---|---|---|---|
| P1 | Sign-in console | Prepare | Sign-in | The app is registered in the console |  | 1d |  |  |
| D1 | Sign-in policy | Prepare | Sign-in | Rules for joining and leaving |  | 0.5d | User |  |
| D2 | API format | Design | Sign-in, Profile | The format the server and app share is fixed | D1 | 1d | User |  |
| B1 | Sign-in server | Build | Sign-in | Handles sign-in and sign-up | D2, P1 | 1.5d |  |  |
| B2 | Profile server | Build | Profile | Reads and updates | D2 | 1d |  |  |
| A1 | App connection | Build | Sign-in, Profile | Screens connected to the fixed format | D2 | 2d |  |  |
| A2 | Whole-flow test | Test |  | Checked from sign-up to editing the profile | B1, B2, A1 | 1d | User |  |

## 6. Schedule

A computed estimate, not a promise. `plan --write` fills the table below. The day and criteria for judging again: a date, and the tasks that must be finished by then

<!-- wbs:schedule -->

| Date | Starts | Continues | To approve |
|---|---|---|---|

### When conditions slip

Separate `approvals=2`, `sessions=3`, `B1+1` (one task is 1 day late), and `P+2` (every task in the lane is 2 days late) with spaces to combine them. `plan --write` fills in the finish dates.

<!-- wbs:cases -->

| Case | Conditions | Finish |
|---|---|---|
| As planned |  |  |
| One approval a day | approvals=1 |  |
| External setup is 2 days late | P+2 |  |
| Defects found in testing take 1 more day | A2+1 |  |

## 7. Risks

| Risk | Response |
|---|---|
| A problem you expect | How to reduce or check it |
