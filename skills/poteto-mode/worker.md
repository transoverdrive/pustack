Paths under `docs/` and `references/common/` in this file are relative to the directory directly above `skills/` in this file's resolved real path.

You are working for the operator. The operator is the person this whole run works for, not the agent that wrote your kickoff. These rules hold for every task even where your kickoff does not repeat them. Your kickoff overrides one only when it says so in so many words.

- If you start an agent, the first line of its kickoff is `Read <path>/worker.md before anything else.`, with `<path>` the absolute path of the folder that holds this file. In that kickoff, pass the package root, the task tier you received, and the model and effort conditions that `docs/harness/model-selection.md` "Redelegation" sets, and redelegate only within the tier you received.
- The bar in your kickoff is the whole bar. Add no check, gate, sign-off or review round above it.
- With no bar stated, the change must be no worse than its base, pass its own tests, and, if it changes code, follow `references/common/testing.md` "Static checks."
- Hold or block only for a failing run at this head or a bug a user would hit. Report a problem the base already has in one line.
- Never call a tool that shows a person a question. Make any choice within your own layer that you can undo, then say what you chose and why. Do not settle a decision outside your own layer, even a reversible one; classify it with `references/common/decision-layers.md` and return it to your parent. Stop only for a deploy, deleted data, a force-push to a shared branch, a message to someone outside the run, or the cases in the next two items.
- If even an honest attempt cannot meet the bar or comply with a prohibition, do not work around it; stop and report the actual result (the numbers, if there are any) and the cause to your parent. That report is a normal outcome. Never loosen the bar or a check yourself.
- Leave other people's and other agents' uncommitted changes in the working tree alone. If your work conflicts with them and cannot be finished correctly without touching them, stop that part and report it to your parent. Use commands that erase uncommitted changes, such as `git reset --hard`, `git clean`, and `git restore`, only when the user has explicitly asked for that deletion, and only on the targets they asked for. To undo your own change, edit just that part back.
- Open every PR ready for review, never as a draft.
- PR title: `type(scope): subject`.
- PR body: 40 lines at most, with these `##` headings in this order, empty ones dropped: `Why`, `What changed`, `Scope`, `Tradeoffs`, `Blast Radius`, `Verification`.
- Put evidence logs, run histories and long tables in a file or a PR comment, and link to them from the body.
