# Set up pustack

In this page you connect pustack to the current host, prepare the project AGENTS.md and pick which models pustack uses, and run your first task. Setup is one command plus a short conversation.

## Connect the package

Connect this package to the current host as the [user guide's setup section](../harness/user-guide.md) describes. This package is a modified copy of upstream pstack, so the upstream `/add-plugin pstack` and the Claude Code marketplace install do not install it. That section also covers each host's invocation syntax.

## Set up the project and pick your models

Run:

```text
/setup-pustack
```

[`/setup-pustack`](../../skills/setup-pustack/SKILL.md) prepares the project AGENTS.md and settles the models pustack uses. A standalone, new, or full setup is one flow: (1) check the host, package, and needed dependencies, (2) survey the current state, (3) write or improve AGENTS through dialogue, (4) configure models for the host, and (5) offer verification skills and check final readiness. It does not ask you to pick a route first. When you ask only to improve AGENTS, or product work lacks setup in a scope with no completion record, it runs 1→2→3→5 without the model step. When you ask only for models, it runs 1→4, returns only the model result, and ends. The models-only route skips the verification offers, AGENTS writes, and the overall readiness judgment.

The model step detects the models you have access to, asks for a reasoning budget (only on hosts that support effort), shows you each role (code delegates, prose with settled content, the review panels), and asks what you want. Answer the questions. In Claude Code it writes `~/.claude/rules/pustack-models.md`, a small rule every pustack skill reads. Other hosts don't have this file.

There is no fixed default model. Without a role value, each task's model and reasoning level are chosen per [model selection](../harness/model-selection.md) "Tiers" and "Choosing values." No role runs above `xhigh`. The `large`, `medium`, and `small` budgets cap the reasoning level of newly chosen values at `xhigh`, `high`, and `medium`, and the smaller ones spend fewer tokens.

You only override what you care about. A role with no line in the rule is chosen per "Choosing values." To go back to that, delete the role's line. A rerun of `/setup-pustack` keeps the current values and has you pick only the roles you want to change. When the existing rule is valid and has no line to update, it summarizes the rule and asks once whether to change it.

Set a role to `inherit-parent` or `auto` and the subagent inherits your parent chat model. Both values mean the same thing, and neither is a model slug. How the host actually passes the model down is covered in [model selection](../harness/model-selection.md) "Choosing values." For a panel role the value is a list, and one subagent runs per entry, so the list length sets the panel size. Setup also configures `swarm workers`, the default model for every `/swarm` worker unless a race names a model for each arm.

## Accept the verification offers, or don't

Unless you asked for models only, at the end of setup `/setup-pustack` looks for a way to prove app behavior in your project, either a `verify-*` skill or an existing harness. If it finds neither, it offers once to generate one with [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md).

Say yes and it writes `verify-<app>` in the project skill location the harness and AGENTS set, a project-local skill that teaches agents to drive your app the way a user does. It proves the skill works once before handing it over. Say no and setup moves on. You can run `/create-verification-skill` yourself any time. [Verify and ship](./06-verify-and-ship.md#create-a-project-verification-skill) covers it in depth.

If you're new to pustack, say yes. An agent that can check its own work keeps going until the check passes. An agent that can't hands every result back to you to check by hand. Of everything in this guide, the verification skill pays off the most.

Then setup offers once to generate a formal verification skill with [`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md), unless the project already has one. Tests check the cases someone thought to write. A formal verification skill checks one key property of your code, such as "a job never runs twice at once", in every case within a stated scope. Say yes when your code has concurrency, retries, a state machine, or a parser, where a bug is costly and tests rarely reach the case that breaks. Otherwise say no, and run it later if that changes. [Verify and ship](./06-verify-and-ship.md#prove-a-property-with-a-formal-verification-skill) covers it.

An existing or new verification skill is linked into the verification settings in AGENTS. Once the required settings are applied and the check after the last change is done, setup writes `Setup state: complete` under the `pustack execution link` heading in AGENTS and rereads it. Later skills, new sessions, and workers don't reread setup within the completed scope. Only an explicit setup, a settings change, or a request to explain setup reopens it. If writing is impossible, the state is reported as not applied, and a models-only request doesn't change the state.

After setup, start a new chat. The model rule applies to new sessions.

## Keep the cost in check

pustack spends extra tokens on subagents and review panels. That's the price of the rigor. To spend fewer:

- Rerun `/setup-pustack` and pick a smaller reasoning budget or cheaper models. A strong model in the main chat with cheaper, faster models in the code roles is a good split.
- Set a role to `auto` or `inherit-parent` so it runs on the chat's own model.
- Shorten a panel list. Each entry runs one subagent.
- Save `/poteto-mode` for work that needs rigor. A small, obvious edit doesn't.

Role values and the budget apply only to low- and mid-tier work and panel seats. Other high-tier work, and review, audit, and FAIL repair, inherit the main chat's model and are not lowered by the budget ([model selection](../harness/model-selection.md) "Tiers").

## Run your first task

Pick something real but small, and describe it the way you'd describe it to a colleague:

```text
/poteto-mode add a --json flag to this command. text output stays byte-identical. verify both.
```

Watch the todo list. Its first items are the matched playbook's steps copied in, the Feature playbook for this prompt.

From here you can type normal follow-ups. A plain invocation attaches the skill to one message, and it fades as the chat moves on. To keep `/poteto-mode` on for the whole chat, start with the host's feature that keeps a skill on, if it has one; otherwise start each new task with `/poteto-mode`.

Next: [Route work through `/poteto-mode`](./02-poteto-mode.md).
