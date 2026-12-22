---
name: architect
description: "Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in. Use for /architect, 'architect this', 'design this', or non-trivial work where jumping to code would lock in the wrong shape."
disable-model-invocation: true
---

# Architect

Paths under `references/common/` in this file are relative to the directory directly above `skills/` in this file's resolved real path. Start from a valid design when one exists. Only when writing the design into the project's canonical sources or changing product files do you need the completed scope in the applicable AGENTS, or a setup completion result whose scope and evidence are confirmed in the current request; if neither exists or the work is out of that scope, use `setup-pustack` to fill only the missing setup.

Before writing code, trace every system the change touches, then sketch two different shapes for it (types, signatures, module boundaries) and pick the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Redesign instead of patching if workarounds repeat.

For a large or contested design, run the **arena** skill instead of sketching alone.

When a decision outside technical shape comes up, classify its kind with `references/common/decision-layers.md` and return only that decision to its owner.
