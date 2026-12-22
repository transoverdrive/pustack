# recon

**Checks the current criteria of a new product or surface, sets the mode and base DS, and owns the judgment on reusing existing decisions. Does not edit product code or AGENTS.**

## Minimum inputs

Read access to the repository.

## Steps

1. **Reuse.** Look for this product's and surface's decisions in the DS decision log, earlier Epics/CRs, and the approvals in the work record location AGENTS sets, and judge them with "Reuse" below.
2. **Inventory.** Investigate tokens, components, screens, routes, visual grammar, and design debt. Look at tokens through `references/tokens.md` "Token layers and existing structure" and "Canon per surface." Use `skills/how/SKILL.md` to trace code structure and behavior, and `skills/why/SKILL.md` for the reasons behind existing decisions. The inventory is working material; do not keep it as a file.
3. **Surfaces.** For each surface, compare the AGENTS surface and command settings (`references/surfaces.md` "Surface and command settings") with what you observe in the repository. Return a missing value, or one that differs from observation, as an update request with the observed evidence and a proposed value. The declared stack of a surface that has no code yet is not subject to an update request. If the surface holds code in a stack other than the declared one, that is `CANON_CONFLICT`. This conflict blocks only from `realize` on, where code is created; earlier playbooks proceed and write it in the resumption conditions. If the shipping surface is neither declared nor decided, that is `UNDECIDED_PRODUCT_DECISION`.
4. **DS status and mode.**
   - The canonical DS status is the AGENTS declaration. Do not read a missing declaration as `none`. If the status is undeclared or `not applicable`, request a declaration of `none`, `building`, or `in use` based on the observed state, and return the mode judgment and the scope that depends on it as `MISSING_INPUT`.
   - If the declaration says `in use` but the linked canonical source cannot be observed, request an update of AGENTS's DS status and canonical location based on the observed state, and return the mode judgment and the scope that depends on it as `MISSING_INPUT`. Having only chosen or installed an external DS does not count as a canonical link.
   - The conditions in the table below decide the mode, and each mode sets the `design-system` method.

     | Mode | Condition | `design-system` |
     |---|---|---|
     | `greenfield` | No existing screens. DS is `none`, or `building` with no approved draft | New draft (from screens built first) |
     | `brownfield-no-ds` | Existing screens. DS is `none`, or `building` with no approved draft | Draft extracted from the existing screens |
     | `brownfield-with-ds` | DS is `in use` with its canonical source linked (whether its base is in-house or external), or `building` with an approved draft | Alignment with the existing DS. If replace was approved and the new DS's draft is not approved yet, new draft (from screens built first) |

5. **Existing DS and base choice.** For decisions not reused in step 1, use `references/base-ds.md` "Judging the existing DS" to decide extend, replace, or new and the adoption method, "Choosing the base DS" to decide the base DS, and `references/ds-governance.md` "Operating across platforms" to decide the policy for common and per-platform application. If the conditions in `references/base-ds.md` "Default DS by platform" are met, propose that default first. When comparing external base DS candidates, read "Design system selection sources" in the same document and the needed sections of the chosen candidates' official sources.
6. **Record.** Write the mode with its grounds and the `design-system` method in the record location in `SKILL.md` "Return." In the DS decision log (`templates/ds-decisions.md`), write the extend, replace, or new judgment with its grounds, the base DS, adoption method, and policy for common and per-platform application, the reasons for choosing and rejecting, and the official sources and versions. Also write the items that `references/base-ds.md` "Default DS by platform" tells you to record in the log.
7. **Approval.** A replace judgment, choosing a new or external base DS (including proposing a default DS by platform), and setting or changing the per-platform application policy need the user's approval. The request points to the reasons for choosing and rejecting and the official sources recorded in step 6 (including the reason if another DS was chosen instead of the default). After getting the needed approval, fill in the "Approval" field of the DS decision log entry from step 6 and judge "Done" as `SKILL.md` "Gates and approval" describes.

### Reuse

Reuse an existing decision or approval only when all of the following hold; otherwise follow the approval step of the playbook that uses that decision.

- It is for the same product and the same surface.
- The approved scope includes the current work scope.
- The DS major version is the same.
- No reason to recheck that decision has arisen since the approval.
- Where the approval is recorded (Epic/CR or the like) and its date can be confirmed in the DS decision log, the decisions section of the document concerned, or the record location in `SKILL.md` "Return."

When the only grounds are an approval from before pustack was adopted, accept it only after confirming its document, date, and scope in the original and meeting the remaining conditions. If accepted, write that document and date in the DS decision log.

### Recheck

When a later playbook (including `decide`) returns that the base DS choice or the common or per-platform application policy must change, redo steps 5–7 and judge "Done" again.

## Done

The completion conditions are the items below.

- Inventory of screens and the DS
- Mode judgment with its grounds
- Extend, replace, or new judgment on the existing DS with its grounds
- Base DS choice and per-platform application decisions, or their valid reuse
- AGENTS surface and command settings confirmed by observation for each surface. Judge this by the observation results and update requests.
- Validity of reused approvals ("Reuse")

**Return:** in addition to the items in `SKILL.md` "Return," AGENTS update requests (item, observed evidence, proposed value) and the status of approval requests.
