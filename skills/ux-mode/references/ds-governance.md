# DS operation

Criteria for applying a settled DS per platform, and for its layers, lifecycle, changes, promotion, and compliance checks. `base-ds.md` sets handling an existing DS and choosing the base DS, and `tokens.md` sets how token roles map to values.

## Operating across platforms

- Manage task results, the meaning of information and actions, states and errors, and recovery contracts in common. For navigation and back, sheets and dialogs, keyboards and pickers, system UI such as permissions and sharing, and typefaces, layout, and motion, state the variations that fit the actual platform and product contract. This is not a list of variations every product must have.
- Do not change the common scope the product set. Connect values and behavior that must differ per platform as applications of the same role. Do not equalize or convert units, and do not copy Apple's or Material's default brand as it is.
- For tokens, map semantic roles to each surface's canon and theme values. For components, hold the common purpose, inputs and results, and meaning of states in a contract, and connect per-platform interaction, expression, code, and support range to the same contract and registry item. Do not assume the two platforms' code is the same. Do not create separate per-platform rulebooks or exhaustive component specifications. This restriction applies to the product's own DS, not to the base DS reference materials (`base-ds.md` "Reference materials by system").
- Judge against a base DS's reference materials only when the product adopted that DS and recorded it in the DS decision log. Deviating from the values of a system that was not adopted is not a defect.
- Reuse approved platform differences as normal application. Do not update automatically because a new version of the OS, SDK, base DS, or implementation package came out.
- Fine: components with the same meaning match each platform's criteria in approved iOS and Android variations. Counterexamples: judging something wrong only because it looks different on the two OSes. Allowing lost input or a different task result as a "platform difference." Treating Material's whole appearance as mandatory on Android.

## Layers

| Layer | Meaning | Defined in |
|---|---|---|
| Token | A named value and its role | `tokens.md` |
| Component | UI several screens use together. Some stand alone; others are composites that bundle other shared components (e.g. a search bar, a common screen frame) | Contract, registry |
| Screen | The result of using the DS. Not registered in the DS | Screen definition |

- Use is allowed only in the direction screen → component → token. A screen may use tokens directly. For the layers within tokens, follow `tokens.md` "Token layers and existing structure."
- There is no separate pattern or template layer. Treat a composition or frame that several screens use as a composite component, and a single screen's skeleton in its screen definition. If an existing or external DS has such a layer, use that structure as it is.
- A composite writes the shared components it uses inside in registry `uses`. `used_in` holds only the screens that use the item directly.
- To find the affected scope, start from the item to change, follow the composites that have it in `uses` to the end, and add up the `used_in` screens of the item and every composite found. For a token, follow the tokens that reference it to the end, find in the code the components and screens that use it or any token found, and continue from the components found as in the previous sentence.

## Lifecycle and versions

- Manage the product DS with semver, and each surface's canon with that canon's own version.
- Create new registry items as `active`. Change an item you decide to stop sharing to `deprecated`.
- Apply semver to the product DS's number as follows: removal or a change of meaning is MAJOR, additions and deprecated marks are MINOR, and adjusting a value without changing its meaning is PATCH.
- For a deprecated item, keep the list of affected screens and the replacement order in the DS decision log, and remove it after the retention period the project sets. If there is no period, you may propose keeping it for 2 minor versions; do not judge by a period that was not adopted.

## DS change requests

- Fields: id (a label that identifies the request within the record location), the requesting workstream and screen (for DS work that has none, the target canon and where it is used), reason, result of reviewing existing variants, proposed type (new, variant, token, retirement), target surfaces and common meaning, affected screens and consumers (for new items and variants, evidence that two or more screens use them), the result of checking for conflicts with open requests, open items (per request), decision, and the DS version it was applied in.
- For a common change, find the affected scope on every surface as "Layers" describes. When changing only one surface, verify only that surface once you have confirmed the shared source is not affected.
- If a defect repeated across screens comes from a common rule or part, pass it on as a change candidate for that token, contract, or canon. Fix local placement and copy problems on that screen.

## Promoting and keeping local

- Do not create or change a shared component for a single screen. If one screen uses it, keep it local. The same goes for a DS draft. Count among the screens that use it those that are in the screen index and have been decided to use the component.
- If no shared component fits, the screen may use a local composition that combines tokens, shared components, and the platform's basic elements.
- If two or more screens use it, share it when all of the following hold. If any does not, keep it local and write the reason and the condition for looking at it again. If the project set its own criteria, follow those.
  - Its purpose and behavior are the same on every screen. If only the look is the same, share tokens, not a component.
  - The differences between screens can be expressed as variants or inputs, with no condition that exists only for a particular screen.
  - When one is fixed, it is right for the others to be fixed with it.
  - Its look and behavior are not still changing.
- A use count (e.g. 3 or more) is a suggestion for finding candidates; do not use it as grounds for a judgment unless the project adopted it as a criterion.

## UI code component gallery

- It shows the variants and states of shared components and token samples as screens in the shipping stack. Do not use a separate gallery tool such as Storybook. If there is none, `design-system` creates it when it is first needed; when applying a change, add only the items handled this time. Follow the AGENTS surface and command settings for its location (`surfaces.md` "Surface and command settings"); if it is not set there, create it in the isolated path of `surfaces.md` "Sandbox" and request an AGENTS update with the location and how to open it.
- Token samples show every semantic token in use, grouped by family, with its name, value, and role (colors with their contrast pairs). Shared components are shown as variants × states.
- Build the list from the registry rather than writing it separately, and do not show items that are not in the gallery yet. Keep its list and entry screen separate from the UI code screen gallery (`surfaces.md` "UI code screen gallery").
- Do not put gallery-only displays or controls in component code. Put the UI for choosing variants, states, and themes on the gallery screen.

## Means of checking compliance

- Catch values outside the tokens and unregistered shared components with the product's existing check tools (lint and the like). In tokens "Means of checking compliance," write rule candidates to add to that tool and what each rule catches and misses.
- Candidate categories: color literals; spacing, font size, and radius numbers that do not go through tokens; arbitrary values in utility classes; and imports from the shared location of components that are not in the shared registry.
- The product decides the actual rules, tools, and exceptions and links them in AGENTS's verification settings. ux-mode does not change the product's lint settings directly.
- If the existing checks have a concrete gap, consider RN `no-color-literals`, Tailwind `no-arbitrary-value`, and ESLint `no-restricted-syntax` as candidates to compare. The product adopts one after checking it against the installed versions, legitimate exceptions, and examples of violations.
- Static analysis can miss styles that are only settled at run time, such as values that go through variables, state, or theme functions. How much conditional styling is caught differs by rule.
