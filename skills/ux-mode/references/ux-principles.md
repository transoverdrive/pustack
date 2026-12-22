# UX principles

Criteria for judging screen composition. When writing about effects, distinguish observed behavior from hypotheses about people's understanding and performance, and do not assert them without research grounds.

## Platform conventions and departures

- Default to the conventions of the target surface's platform. Depart from them only when the task gives a reason.
- `flow-ia.md` sets the conventions for navigation, modals, and back themselves. This section judges only whether a departure is acceptable.
- Fine: each surface follows its system back and tab placement, and where it departs there is a task reason. Counterexample: moving one platform's convention to another surface without a reason.
- Observe: compare the target surface's system components and gestures with the screen's behavior.

## Self-evidence and scanning

- Check that a first-time user can tell without explanation what this screen is, what they can do now, and what the next action is. Elements that can be operated should look operable, and elements that cannot should not.
- Write titles and labels so that they can be told apart by scanning only their beginnings (word order follows the locale), and repeat the same kind of information in the same place and alignment so users can scan for what they need. Avoid compositions where the task only moves forward after reading long body text.
- Do not cover structural problems with explanatory copy or coach marks. Guidance on new concepts or risky actions is fine.
- Fine: the user starts the task from the screen title and primary action alone. List items are laid out in the same order and can be compared. Counterexamples: cards that can be pressed and decorative cards look the same. Several items start with the same words and cannot be told apart from their beginnings. A hidden feature is announced only by a coach mark.
- Observe: on a screen with only titles, labels, and the primary action left (a lo-fi sketch or a capture), check whether the starting point of the task can be found and whether the same kind of information repeats its place and alignment. Write people's understanding as a hypothesis.

## Cognitive load and choice

- Look at comparability, categorization, task difficulty, and uncertainty of preference rather than the number of options. Group by meaning, and disclose rarely used advanced settings progressively. Do not hide what expert flows and decisions need.
- Do not prescribe cutting options automatically. Do not use 7±2 as a cap on the number of menus or tabs.
- Put a choice before later input when the choice changes that input's meaning or whether that input is needed. If "Not applicable" or "Don't know yet" is a real possible answer, let the user choose it; if it is not set whether the product accepts that answer, return it as a product decision.
- Fine: distinguishable groups and a comparison summary. Counterexample: hiding conditions needed for comparison so the user has to remember the previous screen; asking for the type at the very end, so that values already entered become useless or have to be entered again.
- Observe: compare information dependencies and back-and-forth movement with the screens.

## Grouping and emphasis

- Check that proximity, common region, and similarity group items that are actually related. Review emphasis by its relationship with the surroundings, and do not take a single accent color as proof of emphasis.
- Fine: the relationship between label, input, and help text is clear. Counterexample: unrelated items look like one group, or an error and the primary action compete for attention.
- Observe: compare the semantic relationships of items (such as labels connected to inputs) with the grouping in rendered captures.

## Placement and reach

- With the actual input method (touch, pointer, keyboard), look at the distance to the target and the movement in a series of operations. For target size and units, use `ux-accessibility` results.
- Fine: movement between consecutive operations is short and within reach. Counterexample: size criteria are met, but each repeated operation travels far back and forth.
- Observe: operate the approved task with the surface's actual input method and look at the movement. Do not assert that the effect is the same for every device and user.

## Choosing controls

- Choose among Switch/Checkbox, Radio/Checkbox, Tabs/Segmented control, Chip/Badge, Placeholder/Label, and typing a date/Picker by comparing the number of selections, meaning, intermediate states, when the choice takes effect, relationship to content, operability, and the input task.
- Do not fix "a Switch applies immediately and a Checkbox applies on submit" or "Tabs switch panels and a Segmented control switches modes" as definitions for every product. Follow the product DS contract and platform conventions first.
- For labels, roles, and keyboard behavior, use the product DS contract and `ux-accessibility` results.
- Fine: meaning and operation agree on the product and platform. Counterexamples: setting a role from appearance alone; having only a placeholder, so the field's meaning disappears after input.
- Observe: compare the meaning set by the product DS contract and platform documents with the screen's actual behavior (when it takes effect, intermediate states).

## System support

- Ask whether system support such as approved autofill and defaults takes over complexity the user would otherwise handle.
- Do not newly set policy, data meaning, cost, or permissions, and do not hide the user's key choices. If a default that is not in the requirements is needed, return it as a service policy decision.
- Fine: an approved default pre-fills a common choice and the user can change it right away. Counterexamples: preselecting a paid option that is not in the requirements. Automatic processing that skips a key choice.
- Observe: compare the canonical requirements and policy with the screen's defaults and automatic processing.
