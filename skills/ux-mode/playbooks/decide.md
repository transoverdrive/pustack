# decide

**Settles the design requirements (the workstream's direction, and each screen's requirements and skeleton) before screens are built, gets G1 approved, and owns the plan part of the screen definition (`templates/screen.md`). `flow` owns the screen index, `sketch` the lo-fi sketch, and `realize` realizing the screen (hi-fi UI code).**

## Minimum inputs

- Purpose and success criteria
- Data sources (`absent` for areas that have none)
- If any: constraints and non-goals, existing direction, brand guide, `recon`'s base DS and platform application decisions

## Steps

1. **Check inputs.** If the purpose or success criteria are missing, return that part to `skills/poteto-mode/playbooks/requirements.md`. If G0 is not in the definition, check in AGENTS the target screens' shipping surface; when a judgment relies on the base DS or per-platform application, that the DS status is declared as `none`, `building`, or `in use`; and for a change on top of an approved DS, that the status is `in use` with its canonical source linked or `building` with an approved draft. If not, return `MISSING_INPUT`.
2. **Targets and direction.** The targets are the screens in the request or Epic/CR (including candidates to build first as evidence for a new DS draft) and any screen whose decisions section holds a plan change written by a later playbook. Choose the direction and each screen's authoring mode as "Direction and G1" describes.
3. **Plan part.** For a screen whose requirements and skeleton are written in full (new or skeleton change, or a condensed screen being checked in full), fill in the plan part of `templates/screen.md` as below. For condensed, fill in only the changed fields; for reverse-documented, fill it in as read from the implementation.

   | Field | What to write | Criteria |
   |---|---|---|
   | Purpose | One job sentence (who, what, why) | The purpose in the request or Epic/CR |
   | UX constraints | Constraints that apply to this screen and their sources | The request or Epic/CR, AGENTS's surface and DS decisions |
   | Skeleton | Information architecture, key actions, entry and exit | `references/flow-ia.md` "Screen skeleton," the relevant sections of `references/ux-principles.md`. When choosing close and back, an overlay, or a list style, that section of `flow-ia.md`. When naming titles, actions, or fields, `skills/ux-copy/references/copy.md` "Action labels and terms," and "Politeness and tone" too if the product's tone is set |
   | State candidates | Reachable states and the conditions for reaching them | `references/states.md` "State candidates" |
   | Data connections | A source field or `absent` for each dynamic area | `references/flow-ia.md` "Data connections" |
   | Per-platform application in the decisions section | Differences by surface and reasons for departing from conventions | `references/ds-governance.md` "Operating across platforms," `references/ux-principles.md` "Platform conventions and departures" |

   When G1 is in the definition, `sketch` fills in the "Lo-fi sketch" field for new or skeleton-change screens. If the screen deals with price, consent, signup and cancellation, declining, permissions, or loss warnings, check the skeleton and constraints with `references/anti-slop.md` "Deceptive pattern review." For a chat screen, check the skeleton and state candidates with `references/chat.md`; for a screen where values are entered and submitted, with `references/form.md`; for a screen for sign-in, signup, verification codes, password reset, consent at signup, or account deletion, with `references/account.md`; for a screen for price display, cart, order form, payment, payment result, subscription, or order cancellation and refund, with `references/purchase.md`; for a list or table screen where items are scanned, searched, or filtered, with `references/list.md`; and for a screen for settings, a notification permission request, push notifications, or the notification list, with `references/settings.md` (all recommendations), and list as open any product decisions named there that have not been made.
4. **Judgment and approval.** Judge "Done" as `SKILL.md` "Gates and approval" describes. If G1 is in the definition, there is a direction or screen that needs it, and `decide` finished last among the playbooks G1 bundles, request G1 under `SKILL.md` "Gates and approval," attaching the direction and its grounds, each target screen's authoring mode, the plan part of each screen that needs G1, and, when a new DS draft is needed, the candidate screens to build first as its evidence and why. If provisional colors or typography were fixed for the comparison, say that they are not what G1 approves and name where they will be set (G3 if the definition contains it, otherwise the step that actually sets them). Whoever requested it, after G1 is approved write any newly set or reapproved direction and thesis at the top of the DS definition's tokens (`templates/tokens.md` "Direction and tone"), and write where the approval is recorded and its date in the screen's `Grounds for the plan part` field and in the "Approval" field of the DS decision log entry that records the direction comparison. When the user chooses a direction candidate without G1, write that direction, its thesis, and the choice in the same places in tokens and the DS decision log. The reverse-documented judgment goes in the `Grounds for the plan part` field after the reviewer judgment, whether or not G1 applies.

## Direction and G1

- **Direction** is the decision on visual impression, the order and weight of content, and how interaction feels, which a workstream's screens follow together (`references/direction.md` "Thesis"). There is one per workstream, and an existing direction is judged with `recon` "Reuse."
  - When G1 is in the definition, a direction is needed even if every screen is reverse-documented or condensed. Reuse it, get it approved again at G1, or, if there is none or it is rejected, set it through "Direction comparison."
  - Without G1, do not set or change the direction. Use a reusable direction or the agreement in the request or Epic/CR. If the request asks to compare directions or for candidates, if the reusable direction and the agreement differ, or if neither exists and the request deals with direction, make candidates through "Direction comparison" and return them with a recommendation as `UNDECIDED_PRODUCT_DECISION` (once the user chooses, use that agreement). If neither exists and the request does not deal with direction, just write "no direction."
  - If the base DS or platform policy must change, return to `recon` "Recheck."
- **Authoring mode** (per screen)
  - New or skeleton change (a new screen, or a skeleton that changes or is set differently from the implementation): write it in full, and get G1 if it is in the definition.
  - Condensed (a plan part exists and the skeleton stays): apply only the changes settled in the Epic/CR body (or the request if there is none). If G1 is in the definition but there is neither a reusable G1 approval nor a reverse-documented judgment, check the screen in full and get G1. Changed requirements do not break reuse.
  - Reverse-documented (implemented without a plan part, and the skeleton stays): write it down as implemented, and close it with a reviewer judgment instead of G1.
- **G1 is met** when the direction and every screen that needs G1 are approved (or reused). While the direction is pending, everything is unmet; while a screen is pending, only that screen is.
- For a screen that `flow` adds or whose skeleton changed in a later playbook, get G1 for that screen only. This is not partial approval, and it does not make an already approved G2 or G3 stale (if the screen index changed, see `realize` "Late findings").

## Direction comparison

Do this only when setting a new direction or producing candidates. Use `references/direction.md` and the original text of the materials actually chosen from its "Entry points for exploring direction," the opening paragraphs of `references/craft.md` and the sections that match the comparison axes, `references/anti-slop.md` "Principles" and "Exploring legitimate expression," and `skills/principle-exhaust-the-design-space/SKILL.md`. When options are built in independent runs and compared, use `skills/arena/SKILL.md`. Before making comparison captures, check the target surface's devices, viewport, and capture method in the AGENTS surface and command settings. If any of them is missing or `undecided`, ask for that update, return the comparison capture scope as `MISSING_INPUT`, and make no comparison captures until they are set. Use comparison captures and direction option files only to ask for approval or a choice, and delete them once the choice is made (after its approval if a gate that approves that choice is in the definition).

- The default proposal is 3 options on 2 structural axes (among typography, density, color, grid, and navigation) and 2 further comparison rounds. "Keep the current implementation's visual grammar" can be one of the options.
- Write a baseline and a thesis for each option, and compare them with the same data under `references/direction.md` "Comparison criteria." Check each option with `references/anti-slop.md` "Pattern judgment."
- Where a superficial variation or placeholder does not meet the adopted comparison criteria, fix that part and compare again. Do not add options, and do not block on a cap that was not adopted.
- If the criteria are not met within the adopted number of rounds, or comparing again needs a product decision, return `UNDECIDED_PRODUCT_DECISION`.
- In the DS decision log (`templates/ds-decisions.md`), write the options and reasons for rejection, the baseline and its source, external originals with what was taken and what was changed, the adopted number of options, axes, and rounds with reasons, and a comparison summary that includes the blind comparison.

## Done

The completion conditions are the items below.

- Direction: set as "Direction and G1" describes, with grounds. If reused, the validity of reuse (this workstream's `recon` completion-condition result, if there is one); if approved again, the source of the existing direction and its current scope; if newly set or if candidates came from "Direction comparison," the options and comparison axes, a comparison based on the same data, the thesis of the recommended option (the chosen one, once chosen), the baseline, the choice and open items, the blind comparison record, and the anti-slop results; if an agreement was carried over, its source and scope; if left open without a comparison, why, and a recommendation; if no direction, the grounds that the request does not deal with direction.
- Authoring mode: each screen's authoring mode and grounds are in its decisions section. For condensed, check that the skeleton did not change, that the changes are settled requirements, that they were applied, and that the reused G1 approval is valid. A reviewer judges a condensed screen that does not get G1 again in work where G1 is in the definition. For reverse-documented, check that it matches the current implementation, that it is marked as reverse-documented, and that nothing absent from the code was made up. Screens whose requirements and skeleton were written or checked in full are judged by the two items below.
- Requirements: one job sentence, every dynamic area connected to a field or `absent`, and a record of the UX constraints confirmed.
- Skeleton: the skeleton portion of the screen definition, open items, and reasons for rejection.

**Return:** in addition to the items in `SKILL.md` "Return," the direction (reused, approved again, newly set, agreement carried over, open, or no direction), each screen's authoring mode, the list of `absent` areas, and the status of the G1 request.
