# design-system

**Creates the design system (DS) definition (tokens, contracts, registry, DS decision log), aligns it with an existing DS, and changes the shared DS. Also judges whether to share a component or keep it local. `recon` owns judging the existing DS and choosing the base DS.**

## Minimum inputs

- Draft: the screen index, the UI code to use as evidence, and `recon`'s judgment on the existing DS and decisions on the base DS and per-platform application
- Alignment: the screen index and the canon per surface
- Change or sharing judgment: the intended change, candidates passed on by `realize` or others, or an approved DS change request. When changing the shared DS, the current canon

## Steps

Draft, alignment, and change go through the same six steps. Draft and alignment do not change a DS in use, so write the DS definition and then judge it. A change alters a DS in use, so write only the request, get it approved, and then make the change.

1. **Judge.** Compare the DS status at the time of the request with `recon` step 4; if it is a status that step returns, return it the same way. Otherwise decide by the request. If several candidates were passed on, decide them one by one.
   - What is to be created or shared is already covered by an existing token, variant, or registered item: decide to use that. If every candidate falls here, return and finish.
   - Deciding whether to create a new shared component or variant, or to share a local composition: confirm the screens that use it in the repository and the screen index, and choose between sharing and keeping local with `references/ds-governance.md` "Promoting and keeping local." To share, plan to put the judgment and its grounds in the change request and go to **change**. To keep local, write the judgment in the DS decision log; if two or more screens use it, write the local reference in the shared item references of "Spec" in those screens' definitions; then go to 5. For a screen that has no "Spec" yet, write this as a next action for `realize`.
   - Applying an approved DS change request: check the affected scope and overlapping requests again as "Change" in 3 describes, and go to 6. If there are overlapping requests, first get the conflict decided as in 5; if the affected scope has grown beyond what the request states, write the added scope in the request and get it approved again in 5.
   - Any other change to a shared token, contract, or canon: **change**.
   - Creating the DS definition for the first time (**draft**), or matching the DS definition to the code without changing a DS already in use (**alignment**): decide which of the two by comparing the current state, not `recon`'s record, with the `recon` step 4 table. Do not count a draft approval that was reopened and is stale as an approval.
2. **Check inputs.**
   - Draft and alignment: if the screen index or the UI code to use as evidence for the draft is missing, return that scope as `MISSING_INPUT` and name the owner (`flow` or `realize`). If AGENTS has no location for the DS definition, do not stop; choose one and write there.
   - Draft: take the evidence screens from `recon`'s record, or, if there is none, from the `recon` step 4 table. If the extend, replace, or new judgment or the decisions on the base DS and per-platform application are found neither in the records nor in a reconfirmation by the requester, return to `recon` steps 5–7. For a replace, leave the existing definition and code as they are until the new DS's draft is approved, and write in the new location.
   - Change: if there is neither an approved draft nor a linked DS canonical source, go to draft. If the canonical source exists but there is no DS definition aligned with the canon, do alignment first.
3. **Gather evidence.**
   - DS decisions made earlier: gather them once, at the draft, or at the first alignment of a product that started from alignment without a draft.
     - Find every decision written down while there was no DS definition (for a replace, no definition of the new DS) in the Epics/CRs (including earlier ones) and the work record location AGENTS sets. For a replace, also gather records that are still valid from the existing DS's tokens "Direction and tone" and "Required assets" and from its DS decision log.
     - For a decision that stayed only in a report and cannot be found, fill it in from that report if the requester provides it, or from a reconfirmation by the person who decided; if neither exists, return that scope as `MISSING_INPUT`. If direction, tone, banned wording, required assets, or keeping something local was never decided, write that there is none and proceed. Mark decisions whose approval you could not confirm as items that need approval again.
   - Rules: for a draft, derive the rules actually used on the evidence screens; for alignment, compare the existing canon with what the screens in the screen index actually use. If alignment finds places where a screen departs from the DS, do not fix them; write the list and the impact as a next action for `realize`. If an external DS was adopted, record only actual use, variations, support differences, and code and theme connections.
   - Change: find the affected components and screens as `references/ds-governance.md` "Layers" describes. Also look in open Epics/CRs and the AGENTS work record location for open requests that touch the same registry item or token.
4. **Write the definition.** For a draft or alignment, do "Writing the draft or alignment" below. For a change, write only the request, with the fields in `references/ds-governance.md` "DS change requests." Write the request in the record location in `SKILL.md` "Return"; do not create a file per request.
5. **Judgment and approval.** Judge the matching subsection of "Done" as `SKILL.md` "Gates and approval" describes.
   - Draft and alignment: if G3 is in the definition, request G3 with the DS definition and the declared type ramp step cap. If G3 is not in the definition, get the user's approval of a draft with the same contents, and close an alignment by judgment. Both a draft approval request and a G3 request for an alignment that newly sets or changes the DS definition location or the DS status also include the DS definition location and the DS status and link values to write in AGENTS (`integrations/project-contract.md` "UX and Design System (DS)").
   - Change: get the user's approval before applying it. Do not defer this approval to G4. If the candidates passed on produced several requests, submit them together at once, and get an approval or rejection for each request. If another request touches the same registry item or token, adjust the rest to the request approved first, and get the user to decide the conflict before applying.
   - Keeping local: close it by judgment; no separate approval is needed.
   - Change and keeping local alike: if there is no approved change to apply (everything was kept local, or every change request was rejected), do only "Wrap-up" in 6.
6. **Apply.** Do this after finishing 5.
   - Draft and alignment: if the requested approval was rejected, restore every definition written as "awaiting approval" to the previous definition and stop. If approved, do "Applying changes" for the definitions written as "awaiting approval" and remove the mark, then judge the application item in "Done" and fill in the "Approval" field of the DS decision log. Once approved, or once an alignment is closed by judgment, request an AGENTS update if this is a draft or if the alignment newly set where to keep the DS definition. If a product whose status is `building` met the adoption conditions in the alignment, request an update to `in use`. Hold completion of the DS as a whole until the update is applied. `realize` converts screens to DS code.
   - Change: do "Applying changes" below and judge the application item in "Done."
   - Wrap-up: if the candidates came from `realize`, return the result to `realize` (to step 7 if passed on in step 7, or to step 3 if passed on while building). `realize` requests G4. If this was a direct request and it is this playbook's turn to request G4, attach the G4 contents in `realize` "Gate requests."

If at any step you notice a defect in the direction, a change in the screen inventory, or a need to change the base DS choice or the common or per-platform policy, follow `realize` "Late findings." If a draft or alignment shows a defect in the key UX or flow, reopen G2 when it is in the definition; otherwise return the defect and its affected scope.

### Writing the draft or alignment

1. Write `tokens.md` at the DS definition location in the form of `templates/tokens.md`, by the criteria in `references/tokens.md`. Find the base DS's values as `references/base-ds.md` "Reference materials by system" describes. If a new draft adopted a default DS by platform, set color tokens as "Colors of the default DS" in the same document describes. In an extracted draft and in alignment, keep the existing screens' theme and the existing DS's colors. Write each gathered decision in its field if the template has one ("Direction and tone," "Required assets"), and otherwise in the DS decision log.
2. Write a contract for each component with `templates/contracts.md` and register it in `templates/registry.md` form.
   - For a draft, find the components to share from the local references in "Spec" of the screen definitions and from the screen code, and select them with `references/ds-governance.md` "Promoting and keeping local." For an alignment, register every shared component in each surface's canon regardless of how many screens use it (if an external DS was adopted, only those actually used). Keep other code that several screens use together, or similar code repeated per screen, as candidates for a sharing judgment, and continue to step 1 after closing the alignment.
   - For layers, `uses`, and `used_in`, follow `references/ds-governance.md` "Layers"; for common contracts and per-platform counterparts, "Operating across platforms" in the same document; for registry status and DS versions, "Lifecycle and versions"; for keyboard, focus, role, and label, `skills/ux-accessibility/references/a11y.md` "Name, role, value," "Labels and text alternatives," and "Keyboard, focus, and modals" (read its two opening paragraphs too).
   - For a draft, create the shared components and token source from the evidence screens' code; if those screens already use some, link them as the canon. Do not merge the components and token source you created into the release branch before the draft is approved.
3. Give every token and component a source value from the template. `screen` also covers screens that are in the screen index and have been decided to use the item. Connect `adopted-ds` to actual use in a screen or code, and for values taken from a base DS's `systems/` materials or official documentation, write the source and version in the source value (`adopted-ds:<base name and version>`).
4. Write tokens "Means of checking compliance" and create or fix the gallery as `references/ds-governance.md` "Means of checking compliance" and "UI code component gallery" describe. Write decisions in the DS decision log (`templates/ds-decisions.md`).

When an alignment needs to newly set or change a shared token, contract, or canon, follow the rules below. Copying what is already in the canon into the DS definition does not count.

- If G3 is in the definition, write the changed definition marked "awaiting approval" along with its difference from the current canon, and leave canon values and code unchanged. Treat G3 approval as the approval of this change.
- If G3 is not in the definition, do not write it; keep it as a candidate and continue to step 1 after closing the alignment.

### Applying changes

Apply only the scope of the approved request.

1. Update the changed tokens, contracts, registry items, and canon, the means of checking compliance, and the gallery by the criteria in "Writing the draft or alignment," raise the DS version, and add an entry to the DS decision log.
2. Among the affected components and screens, move to the new version those in UI code and DS component code ux-mode made; for those in other shipping code, only check whether they were converted. For a promotion, this includes the places that used the local composition.
3. Bring into line with reality the `uses` and `used_in` of registry items you touched or whose direct users changed, and the "DS version pins" in the definitions of screens that now use the new version.
4. Among screens moved to the new version, or whose display or behavior this application changed, reopen the completion conditions of those that already had a `realize` judgment ("Rejudging" in `SKILL.md`) and write them as next actions. Do not mark G2 or G3 already passed as stale; if G4 is in the definition, those screens are rejudged at G4.

## Done

The completion conditions are the items below, and machine is among the judges.

### Draft and alignment

Judge items "awaiting approval" by the conditions below too. For canon compliance, however, check that the difference from the current canon is written down, and check the gallery after application, under "Change requests and application."

- Token layers and reference direction, or a mapping table of the existing structure
- If provisional, how the five default semantic roles were merged, replaced, or omitted, and the mapping and reason for any added accent
- Contract fields complete, and common contracts and per-platform counterparts connected to actual use and variations
- Sources for every token and component, and `uses` for composite components
- Canon compliance and recorded version for each surface
- Means of checking compliance: rule candidates and their limits, and the adopted rules or the reason for not adopting
- The variants and states of registry items and token samples open in the UI code component gallery as `references/ds-governance.md` "UI code component gallery" describes
- The gathered decisions, the returned scope, and items that need approval again

### Change requests and application

- Sharing judgment (if made): actual-use grounds and the judgment, and, if kept local, its record
- Change request: judge only how well the fields, impact, conflicts with open requests, open items, and approval request are written.
- Application: the approved request and its DS decision log entry, affected components and screens with versions and conflicts applied, remaining callers in shipping code, the "Draft and alignment" items that match the changed parts, and the DS version pins of screens that now use the new version. If there is no approved request and nothing changed, application is `N/A`. A change made without approval is `FAIL`.

**Return:** in addition to the items in `SKILL.md` "Return," the status of approval requests, AGENTS update requests and whether they were applied, items that need approval again, and remaining callers in shipping code.
