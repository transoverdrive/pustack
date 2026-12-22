# handoff

**Checks that the definitions of the screens to hand off are sufficient for implementation, fills the gaps, gets developer handoff (G5) approved, and owns the criteria for required assets. `realize` owns screens and specs, and `skills/poteto-mode/SKILL.md` owns the implementation that connects the handed-off screen code to the shipping app.**

## Minimum inputs

- The screens to hand off with their screen definitions and UI code
- The screen index
- The Epic/CR, or, if there is none, the purpose, scope, and acceptance criteria confirmed from the request and the screen definitions
- If any: data sources, permissions, and error contracts, a performance budget, a brand guide
- If only preparing required assets was requested, the target surfaces and assets instead of the above

## Steps

1. **Check inputs.** If only preparing required assets was requested, do only step 3 and the judgment in step 5; the remaining completion conditions are `N/A`. Otherwise check each screen for the items below, and if something is missing, return that screen to the playbook named. Leave out of the handoff any screen that `realize` passed to `poteto-mode` in "Surface check" as a UI change in shipping code, and write the reason.
   - No screen definition, or its plan part is empty: `decide`.
   - "Spec" or "State matrix" is empty, or "DS version pins" differs from the version the screen code actually uses: `realize`. If the screen was already judged, reopen its `realize` completion conditions. If G4 is not in the definition, judge "Spec" and "State matrix" by those items in `realize` "Done"; for a screen that has passed G4, do not judge the contents again (if you learn of a place where the facts differ from the approved screen code, return it to `realize`). If there is no approved DS yet, hand off with the version pin still "provisional." If the DS is approved but the screen was not converted: `realize`.
   - "Copy keys and error mapping" is empty, or some copy is not settled: `ux-copy`. Do not send back copy or tone that `ux-copy` already returned as open; write it in the open items of the handoff record. If settling copy changed a screen that was already judged, reopen its `realize` completion conditions.
   - The display or behavior of approved screen code (what G4 approved, when G4 is in the definition) changed after approval: reopen that screen's `realize` completion conditions and return it to `realize`. If it is already committed, compare with that commit.
   - The screen or its intended navigation location is missing from the screen index: `flow`.
2. **Fill in connection details.** Fill in the screen definition in the form of the "Implementation part" of `templates/screen.md` so that implementation can move the screen code as it is and connect real data and actions (`references/surfaces.md` "UI code screen gallery," "Mock isolation").
   - The connection points in "Code connections." Settle them from the repository's existing structure; if you cannot, write the candidates as open.
   - In the mock boundary of "Implementation notes," fill in any data whose real source is missing. If the real source does not exist yet, write it as an unconnected remainder.
   - The perf constraints and metric table in "Implementation notes." If the project requires numeric budgets but a value is missing, write it as open and continue the handoff.
3. **Required assets.** If any of these holds, write the specification and status in the DS definition's tokens "Required assets" (the section of that name in `templates/tokens.md`) as "Required assets" below describes: the product or surface is new, this work changes required assets, or preparing required assets was requested. Otherwise `N/A`.
4. **Handoff record.** Write it in the record location in `SKILL.md` "Return." Do not copy what is in the screen definitions; link to its location.
   - DS version at handoff: the product DS and the surface canon
   - Approved screens: the commit of the approved screen code. If it is not committed, commit it and write the commit. If there is no approved screen code, write "none." Keep captures of a screen only for surfaces that cannot be run again later.
   - Implementation conditions: move the screen code to the product path without rewriting it. Keep gallery registrations and fixtures in the isolated path and point them at the moved code. If shared components or the token source also move, update the canon locations written in the DS definition and AGENTS in the same change. If a changed shipped screen is not approved yet, do not merge it into the release branch before approval.
   - Requirement mapping: "Requirement mapping" below
   - Accessibility checklist: the criteria that apply to the screen with their `skills/ux-accessibility/SKILL.md` results, and the criteria to check again after real data and actions are connected. For a web surface with no declared target level, `N/A`.
   - Actual state of screen assets: for each image and icon the screen uses, one of final, temporary, or missing, with its source and terms of use, and, for a logo, the result of comparing it with the brand guide. For the primary image of a web landing or brand page, also write the crop to use, the area where text will sit, and how contrast is secured (such as an overlay).
   - Open items and unconnected remainders: content, owner (role), when it will be resolved, affected scope
5. **Judgment and approval.** Judge "Done" as `SKILL.md` "Gates and approval" describes. If G5 is in the definition, request G5 with the list of screen definitions to hand off (with each screen's DS version pin), the DS version at handoff, the requirement mapping, and the open items and unconnected remainders.

### Requirement mapping

For each item the implementation plan receives, write where its source is. If there is no Epic/CR, take those cells from the request, and find approvals in the record location in `SKILL.md` "Return."

| Item | Source |
|---|---|
| What | Screens and navigation locations in the screen index, purpose and skeleton in the screen definitions |
| Why | Purpose and success criteria of the Epic/CR, purpose in the screen definitions |
| Scope | Inclusions and exclusions of the Epic/CR, each screen's shipping surface and state matrix |
| Acceptance criteria | Acceptance in "Spec" of the screen definitions, screen implementation conformance (`skills/poteto-mode/playbooks/ui-conformance.md`) |
| Decisions | Approvals in the Epic/CR, the DS decision log, the decisions section of the screen definitions |
| Open items | Open items and unconnected remainders in the handoff record, `absent` in the data connections of the screen definitions |
| Technical handoff | Code connections and implementation notes in the screen definitions, asset status (required assets in tokens, screen assets in the handoff record) |

### Required assets

- **Specification.** Confirm the source, size, format, and safe area in the official documents of the target surface's store, OS, browser, and the services that show link previews, and write them with the document and date checked. Do not fill them in from memory. An asset the target surface does not have is `N/A`. For example, the web has a place for a tab icon, so a favicon is not `N/A`; if it is not made, it is "not created" by user decision.
- **Brand assets.** Compare existing logos and brand assets with the guide's clear space, background, minimum size, and variation rules where they are actually used. If they do not match, the completion condition that records the result ("Required assets" if it is in the scope of step 3, "Handoff record" for a logo used on a screen) is `FAIL`; return it to `realize` if the screen code is the cause, or to the asset owner (the user if unknown) if the original asset is the cause. If the user or a project document confirms that the product has never had a guide, this comparison is `N/A`. Where you could not confirm whether a guide exists or the right to use an asset, write it as open with the input needed at handoff; in pre-release asset inspection it is `NOT RUN`. Do not make logos or icons.
- **Inspection criteria.** The file matches the specification, and the asset is recognizable and not clipped where it is actually used (home screen, right after launch, link preview, browser tab). Do not write "inspected" from looking at the file alone.

## Done

The completion conditions are the items below.

- Screen definitions: "Spec" and "State matrix," copy that is settled or written as open with "Copy keys and error mapping," "Code connections," "Implementation notes," and "DS version pins"
- Screen index: the intended navigation location of each screen
- Required assets: specification and status, and the guide comparison result for those assets. `N/A` if not in the scope of step 3
- Handoff record: the items in step 4. Remaining open items do not block completion if they have an owner and a time for resolution.

**Return:** in addition to the items in `SKILL.md` "Return," the locations of the handed-off screen definitions and the handoff record, the screens returned to other playbooks with reasons, and the status of the G5 request.
