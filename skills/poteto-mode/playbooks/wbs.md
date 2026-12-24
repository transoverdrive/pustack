### WBS

**A WBS manages the order, durations, and dates of several Epics that run in parallel. The deliverable is the WBS document and the HTML made from it. Do not implement.**

`<wbs>` is `python3 <package>/skills/poteto-mode/scripts/wbs/wbs.py`. Do not copy it into the project. It needs Python 3.9 or later.

## When to make one

- Make one when the user asks for a WBS or an overall schedule.
- When there are two or more Epics, and several sessions work in parallel or there is a target date to meet, propose it once and wait for the answer.
- Do not make one for a single CR, a single Epic, or work that simply runs in order. The dependency graph of the existing plan is enough.
- If a WBS already exists, do not make a new one. If the request is to register it, follow "Registering as Issues"; otherwise follow "Changing and replanning."

## Making the first one

1. **Settle the scope.** If the purpose, what is in, what is out, or the completion criteria are undecided, settle only that part with `playbooks/requirements.md`. Write anything the documents mention but nobody has decided to include as "To decide."
2. **Fill the template.** Copy `templates/planning/wbs.md` to the plan location AGENTS sets. If the project uses only Issues and has no such location, ask the user. Take the stages, the lanes, and what each lane alone edits from the project's flow and folder structure. Confirm approvals per day, sessions at once, and days off with the user.
3. **Split the work.** One task has one result, and whether it is finished can be checked. Fill in the name, stage, features, result, tasks that must finish first, duration, and approval. For features, write what the user gets or the Epic's name. Check these separately because they are easy to miss.
   - Waiting outside the code, such as consoles, accounts, keys, and reviews by outside parties such as app stores
   - Redeploying and loading initial data
   - Tests that join several lanes, fixing defects, and testing again
   - Rules that appear only in policy documents and in no task. If requirements have IDs, fill in `requirements` and `requirement_id` in the settings so that `check` finds the missing ones, and write excluded requirements by ID in the scope section
4. **Look at the order before shortening the schedule.** Check whether fixing the formats that several lanes share (APIs, data structures) first lets them proceed without waiting for each other. Do not count anything built on test responses that follow the fixed format as finished until the real connection is checked, and make that check a task too.
5. **Compute.** Use `<wbs> plan <document>` to see the schedule and the finish date when conditions slip. If it passes the target date, ask the user which to change: scope, order, approvals, or sessions. Do not shorten durations without evidence to hit a date.
6. **Write and check.** Run `<wbs> plan <document> --write`, and write the day and criteria for judging again in the schedule section. Then run `<wbs> html <document>` and `<wbs> check <document>`. If `check` fails, fix the cause and repeat.
7. **Review.** Independent review follows `references/common/review.md` "When to review." Have the reviewer look for missing tasks, wrong prerequisites, lanes that edit the same files, and durations with weak evidence.
8. **Get approval and stop.** Show the document and the HTML, and get the scope, schedule, and assumptions approved. This approval does not cover implementation or registering Issues.

## Registering as Issues

Only for projects that use Issues. Show the list to register, get approval, and register it under `references/common/planning.md` "Work management."

- By default one feature is one Epic and one task is one child Issue. If the project's Issue rules differ, follow them. Several small tasks can share one Issue.
- When the actual numbers arrive, write them in the Issue column of the task table as `#12`, and write `owner/name` in the `repo` setting. Connect the prerequisites between Issues on GitHub too. Leave the task IDs in the "After" column as they are. Then run `html` and `check` again.
- Do not delete the WBS after registering. **Delete it only when the user asks.**

After registering, each kind of content has one source.

| Content | Source |
|---|---|
| A task's scope, completion criteria, and progress | The Issue. The result column in the WBS is a one-line summary |
| Durations, prerequisites, dates, stages, lanes | The WBS document |
| The overview screen | The HTML. Make it again instead of editing it |

In projects without Issues, the Epic master holds the scope and completion criteria, and the record the project names holds the progress.

## Changing and replanning

- **Write durations only in the task table.** To change one, edit the table first and compute again. Do not keep a separate adjustment used only for the computation. Leave only the current estimate in the table, and do not write why it changed unless a decision record is needed.
- **To replan midway,** give the day to restart from, the finished tasks, and the tasks under way, as in `<wbs> plan <document> --from 2027-01-07 --done P1,D1 --started A1`. Look at the result first, and write it with `--write` once the user confirms. If Issues are connected, `--issues` reads which tasks were closed as completed. It reads only Issues in the repository named in `repo`, so give tasks that point to another repository with `--done`. Give tasks under way yourself with `--started`. Working days from the start date in the table to the day before `--from` count as worked, so if a task actually began on a different day, give the date too, as in `--started A1=2027-01-05`. Progress written with `--write` carries over to the next computation, so give only what is new. Whenever something is new, always give `--from`.
- **If the Issue of a finished task was reopened,** a computation with `--issues` stops. Put the task in `--started` if it is being done again, or in `--done` if it really is finished. If several tasks share one Issue and it is still open, give the finished ones with `--done` every time you compute.
- **If a task takes longer than planned,** the computation stops. First check that the start date is right; if it is not, give the actual date with `--started`. If it is, note that the duration in the table is the whole time since the task began, so set it to the days the error says are used up plus the days left.
- **When every task is finished,** do not compute again. Record that in the Issues or wherever the project keeps progress, and if there are Issues, refresh only the page with `html --issues`.
- **If prerequisites change,** update the connections between Issues too. Write to GitHub only after approval.
- **To refresh only the progress,** run `<wbs> html <document> --issues`. It writes nothing to GitHub. The page shows when the states were read.
- Every time the document changes, make the `html` again and get `check` to pass.

The computed result is the earliest schedule found from the current estimates. It is neither proven to be the earliest possible nor a promise, so report it that way. On the day set for judging again, compare the criteria with what actually happened and report.

**Reply:** the paths of the document and the HTML, the finish date and its assumptions, the finish dates when conditions slip, what needs a decision, the check results, and what could not be checked.
