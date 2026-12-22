---
name: principle-build-the-lever
description: "Apply to work with real repetition or savings: edits, migrations, analyses, checks. Use existing tools first; when the gain outweighs the cost of building and maintaining one, build the tool that does it or proves it (codemod, script, generator, or a skill your subagents follow) instead of working by hand. The tool is the artifact a reviewer can rerun."
disable-model-invocation: true
---

# Build the Lever

When the work has real repetition or savings, use an existing tool first; if there is none, build the tool that does it (a codemod, script, generator, or rerunnable check) instead of doing it by hand. The bar is real repetition or savings, not triviality. Skip the tool when building, verifying, and maintaining it costs more than it saves.

- Do the first unit by hand, then build the tool and prove it by rerunning it on that unit. Make it safe to rerun.
- A deterministic tool beats fan-out. When you do fan out, write the recipe, the verification contract, and the fences as one skill the delegates read and cannot edit.
- Building a tool produces a file. In that case, no script, codemod, generator, or delegate skill in the diff means you didn't apply it. Commit it when the work outlives the session.
- Build the smallest script that does or proves the job, never a framework.
