### Visual parity

**You own pixel-exact equivalence. The baseline is the spec. You do not touch it.** Equivalence is verified by image diff, not by eye.

1. Establish the baseline first, before any migration: a visual regression harness that screenshots the current component across its states, plus the target when matching two implementations. No baseline, no parity claim. A blocking prerequisite, not a follow-up.
2. Anti-shortcut clauses, stated and held: no harness modifications, no baseline tampering, no component restructuring to make a diff pass. If the baseline looks wrong, stop and ask, don't edit it.
3. Migrate one component at a time. Parallelize with one owner per component, each preparing only a patch in its own output location without editing the checkout (the **separate-before-serializing-shared-state** principle skill). Shared primitives migrate first as a blocking phase. Apply the patches one at a time, and apply the next only after step 4's diff is zero.
4. Verify each component against its baseline via image diff on the matching surface via the control skill. A nonzero diff is a fail. Investigate the pixel delta. Repeat per component until the diff is zero (the host's recurring-run feature).
5. Run **Opening a PR** per component or per safe batch.

When `playbooks/ui-conformance.md` borrows this diff, compare the baseline image with the current render once (skip steps 1, 3, and 5 and the repetition in step 4) and send the result to that playbook.

**Reply:** components migrated, the diff result for each, the baseline harness location, what's left.
