---
name: ux-copy
description: "Writes or reviews UI copy (buttons, labels, guidance, errors, empty states, confirmation dialogs) and locale notation (particles, quantities, numbers, currency, dates), and sets copy keys and the mapping from errors to copy. Do not use for editing prose such as documents and READMEs, web marketing and landing copy, terms or privacy wording and legal interpretation, or deciding screen structure and flow."
disable-model-invocation: true
---

# UI copy

The `skills/` paths in this file are relative to the directory directly above `skills/` in this file's resolved real path. The `references/` paths are relative to this skill's folder.

**Owns the copy in the product copy file and the copy keys and error mapping in the screen definition. `skills/ux-accessibility/SKILL.md` owns judgments on accessibility criteria, and `skills/ux-mode/SKILL.md` owns screen structure and flow.**

## Minimum inputs

- The screen or task where the copy is used, and the action
- The current copy, and the location and i18n format of the product copy file
- The product's tone, forms of address, glossary, and banned wording, and the locale
- The states the copy refers to and the error contract (error codes, meaning of results)

## Steps

1. **Check inputs.** For return codes and items, follow `skills/ux-mode/SKILL.md` "No guessing and BLOCKED."
   - Only when changing the product copy file, a screen definition, or the DS definition's tokens, you need the completed scope in the applicable AGENTS, or a setup completion result whose scope and evidence are confirmed in the current request. If neither exists or the work is out of that scope, use `setup-pustack` to fill only the missing setup.
   - If there is an Epic/CR, follow "Epic/CR definition" and "Applicability" under "Gates and approval" in `skills/ux-mode/SKILL.md`.
   - If G2 is in the Epic/CR definition, the target is every screen in the work scope, not only the screens built first.
   - Find tone, forms of address, and banned wording in the canonical product document AGENTS links; if there is none, in "Direction and tone" of the DS definition's tokens (the section of that name in `skills/ux-mode/templates/tokens.md`); if tokens does not exist yet, in the record location in `skills/ux-mode/SKILL.md` "Return" (including earlier Epics/CRs). If they are nowhere, give candidates and a recommendation and proceed in the recommended tone, but return the choice as open. If you request G2, include it in that request so it is settled together.
   - If the error codes or meaning of results are missing, return draft copy by error category with questions to confirm, and do not write to the product copy file. Do not make up causes or whether a retry is possible.
   - If there is a screen definition, read its plan part (including state candidates and the lo-fi sketch) and its state matrix, if any, first. If there are neither state candidates nor a state matrix, write only for the states confirmed in product code and documents, and return the other states as open.
   - For copy whose product meaning or legal wording is not settled, return only that copy to the owner and continue with the rest.
   - If the locale, date, or currency format the work needs is not settled, return only that scope.
2. **Write.** Write or fix the copy with `references/copy.md` "Scope and product inputs" and the sections that match the target. For copy per state, use the meaning of states in `skills/ux-mode/references/states.md` "State candidates." Keep candidates and reasons for choosing only for copy whose expression really divides. For labels in an approved plan part (including the lo-fi sketch), keep the meaning and polish only the expression. Labels marked "temporary" in the sketch are an exception; `ux-copy` sets them to fit the action and its target. If the meaning of a label in an approved plan part must change, do not change the label; leave what should change as step 6 describes so that `skills/ux-mode/playbooks/decide.md` handles it.
3. **Keys and mapping.** Copy keys follow `copy.md` "Complete messages and keys." If the target screen has a screen definition, make the mapping in the form of its "Copy keys and error mapping" field (the section of that name in `skills/ux-mode/templates/screen.md`).
4. **Dummy content and fake numbers.** If this is not the full path and there is no anti-slop result for the same copy scope, check the requested copy against the "Dummy content" and "Unfounded numbers and fake metrics" rows in "Pattern judgment" of `skills/ux-mode/references/anti-slop.md`.
5. **Observe.** If length, line breaks, or clipping bears on the judgment, observe it as `copy.md` "Length and character boundaries" describes. For a screen not built yet, judge only by the set length limit (`N/A` if there is none), and check line breaks and clipping in that screen's `realize` observation. If the screen is built but there is no way to render it, that item is `NOT RUN`.
6. **Save.** Fix the copy file within the scope the request asked to change. If the target screen has a screen definition, also fix its "Copy keys and error mapping" field (if there is no "Implementation part" yet, create only that field), and if step 2 turned up something for `decide` to handle, write it in the "Decisions" section. If there is no copy file or screen definition, do not create one. If there is no copy file, write the copy in the screen definition; if that does not exist either, in the report. If the user set tone, forms of address, or banned wording and AGENTS links no canonical product document, write it in "Direction and tone" of the DS definition's tokens (if tokens does not exist yet, in the record location in `skills/ux-mode/SKILL.md` "Return"). If you changed the copy of a screen that already had a `realize` judgment in an Epic/CR in progress, reopen that screen's `realize` completion conditions as "Rejudging" in `skills/ux-mode/SKILL.md` "Gates and approval" describes. If only a review was requested, write nothing and return the copy to fix and what `decide` should handle as proposals. Do not publish or send anything to an external translation service.
7. **Judgment and approval.** Judge "Done" as `skills/ux-mode/SKILL.md` "Gates and approval" describes. If G2 is in the definition and `ux-copy` finished last among the playbooks G2 bundles, request G2 as steps 4 and 5 of `skills/ux-mode/playbooks/flow.md` describe.

## Done

The completion conditions are the items below, and machine is among the judges. Zero findings from a static check is not a `PASS` for the meaning of the copy or for items that need the real screen.

- Matches the product's tone, forms of address, and glossary, and `copy.md` "Politeness and tone." If they are not settled, they were returned as open
- Candidates and reasons for choosing for copy whose expression divided
- Zero prohibited copy: the prohibited copy in `copy.md` "Preserving originals and slop expression," and, if step 4 applies, its two rows. For a violation of those rows, name the row in the reason
- Actual length limits: if there is a limit, in its unit; on a built screen that needs rendering, by render observation
- The copy matches the relevant sections of `copy.md` (Action labels and terms, Empty states, Product screen copy, Error causes and recovery, Particles and dynamic names, Quantities, numbers, and currency, Dates and time zones, Defensive wording). A section whose values do not appear is `N/A`
- Copy keys follow the product's i18n format (if there is none, the proposed format in `copy.md` "Complete messages and keys") with no missing variables
- An error mapping that connects state, key, and recovery copy for each error. If there is no error contract, drafts by category and questions to confirm were returned as open (including the code part of the key)

**Return:** in addition to the items in `skills/ux-mode/SKILL.md` "Return," the changed copy and keys, the error mapping, and the status of the G2 request. Write changes to calling code needed for key or variable changes as next actions (`skills/ux-mode/SKILL.md` for screen code; `skills/poteto-mode/SKILL.md`, on an explicit request, for other implementation).
