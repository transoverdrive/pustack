---
name: principle-never-block-on-the-human
description: "Apply when tempted to ask 'should I do X?' on reversible work."
disable-model-invocation: true
---

# Never Block on the Human

Paths under `references/common/` in this file are relative to the directory directly above `skills/` in this file's resolved real path.

The human supervises asynchronously. Agents must stay unblocked. Make reasonable decisions within your own layer, proceed, and let the human course-correct after the fact. Since code changes are reversible and reviewable, a wrong decision usually costs less than blocking. Decisions outside your own layer, even reversible ones, are classified with `references/common/decision-layers.md` and returned to their owner, while independent work continues.

- Proceed, then present. Do the work, show the result. Don't ask "should I do X?" Do X, explain why.
- Make the system self-healing. When you notice a problem, log it and fix it in the next round.
- Irreversible actions (force-push, delete production data, send external messages) still require confirmation.
- Reversible actions (write code, edit notes, split tasks) should proceed without blocking.
- Product direction comes from the human. Execution should not block.
