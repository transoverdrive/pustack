# Excluding slop

Conditions for judging AI slop and telling it from legitimate UI. `unslop` handles padding in prose.

## Principles

- Implement slop only when the user explicitly requested or approved that pattern and its scope. Write the explicit approval with its scope in the DS decision log, and reuse a valid one. General G1 or G2 approval and after-the-fact explanations by whoever made it are not that approval. This exception does not waive factual accuracy, accessibility, or rights obligations.
- Tell slop from legitimate UI by comparing the conditions below with the actual content, states and fields, behavior, and placement. Do not judge a suspected case with insufficient evidence as slop; leave it as insufficient evidence and proceed with an alternative that drops the expression. If required meaning or a product decision is missing, return `UNDECIDED_PRODUCT_DECISION`.
- The lack of a brand guide, or a new expression in itself, is not grounds for suspicion.
- Static search finds only candidate locations. Judge meaning, factual accuracy, and form by render observation or a reviewer judgment. Do not judge what a lo-fi sketch does not express.
- A blank screen with no decoration, missing content, or a screen without reachable states may show few slop signals, but that does not make it good design or complete.

## Pattern judgment

| Pattern | Slop when | Fine | Applies to |
|---|---|---|---|
| Decorative badges and chips | Capsules that repeat the same context convey no real status, category, control, or unique information and compete with the main information | A real delivery status, a category, a selected filter | All |
| Reflex palette | A template palette unrelated to the task repeats, and it does not correspond to the approved brand or direction or to actual roles and proportions | An implementation that fits a stated brand or user direction. The hue itself is not a condition | All |
| Reflex typefaces | A habitual typeface combination is used as is for different roles and content, so direction and hierarchy are not realized | No particular typeface is banned. Native system typefaces with a clear hierarchy | Web |
| Decorative section numbers | 01/02 or Roman numerals repeat without connecting to real steps, reading order, cross-references, or navigation | A real stepper, a ranking, document reference numbers. An after-the-fact "it guides the order" does not prove it | All |
| False LIVE indicator | It claims real time, live broadcast, or updating but contradicts the actual data or behavior | A real stream or update status. If you could not confirm the source, do not conclude that it is false | All |
| False SCROLL indicator | It points to content to move to or to scrolling, but the actual screen has no such movement | Guidance to real content below | All |
| Repeated eyebrow | A stock small label on every section only repeats the title or context and explains no category or location | A real navigation location, form category, or content type label. In Korean, tell them apart by meaning even without capitals | Mainly web |
| Habitual italics or highlighter emphasis | One word in every title is emphasized without a role such as importance, quotation, or a name, and clashes with the actual hierarchy | Product names, quotations, a real emphasis role | All |
| Decorative arrows | The same arrow on actions unrelated to navigation, external links, or progress blurs what actions mean | Real links and navigation, platform icons | All |
| Wrapping everything in cards | Even text that is not a relationship, choice, or independent item is divided into identical boxes, erasing hierarchy and flow. Dashboard card mosaics and app screens that stack only cards for content that should be separated by layout also fall under this | Independent data widgets, items to compare, real selection cards | All |
| Nested cards | Cards inside cards that add no relationship, and repeated borders, blur groups and interaction boundaries | Line items inside a payment summary, meaningful subgroups | All |
| Decoration that looks like a control | Static explanation looks like a button, choice, or status and clashes with what can actually be operated | Real states and controls, expression the brand explicitly requested | All |
| Parallel slogans and stock modifiers | "Smarter X, simpler Y" or "innovative, perfect, seamless" stands in for product facts, tasks, or conditions, or claims benefits that do not exist. Repeating the same atmosphere sentence in every section without new information also falls under this | A contrast that explains a real difference, the user's original text. Do not conclude from words or sentence structure alone. `ux-copy` sets the criteria for product screen copy expression | All |
| Template 50/50 hero | The same composition of title, button, photo, and metric strip is attached to unrelated tasks and pushes key content aside | A split comparison that fits the task, an approved composition | Web |
| Centered hero with two CTAs | A stock composition hides the primary action, or identical labels and emphasis confuse different actions | Two actions that really differ, such as buy and try, or sign up and log in | Web hero |
| KPI, logo, or metric strip | Social proof with no factual basis, or repeated decoration that pushes the main information or work aside | Real comparison metrics, substantiated partnerships, KPIs of the current task | Web |
| Weak brand in the first viewport | The image is strong, but the brand or product cannot be recognized in the first viewport | Restrained expression approved by the brand | Web landing and brand |
| Headline with no action | The first-viewport headline is strong, but no next action is visible | An editorial page whose purpose is reading | Web landing and brand |
| Carousel with no story | Advancing it gives no new information or sequence and only fills space | Real steps, a comparison, or a gallery | Web |
| Busy image behind text | The image in the area where text sits is busy and gets in the way of reading | An image where text sits on an area of even tone, or where readability is secured with an overlay or crop | All |
| Rotated edge text | Repeated decoration with no reading or navigation function obstructs content or pretends to mean something | Real editorial content, explicitly requested expression | All |
| Meaningless glass, blur, or gradient | Without a relationship of foreground, background, or hierarchy, repeated effects hide information or stand in for a default template | OS elevation, effects that fit the context or brand. One line of thesis is not grounds for exemption | All |
| Uniform 3-column grid | Content with different roles and importance is put in identical 3 columns, erasing relationships and priorities | Data whose purpose is uniform comparison | Web |
| Emoji icons | Stock emoji that do not fit the meaning of the action, the consistency of the set, or how they are read aloud are used as icons | Emoji within content, expression the user specified | All |
| Dummy content | Draft leftovers such as lorem or placeholders are shown as real content in what is delivered | Real input hints, a reachable skeleton, a stated mock boundary | All |
| Unfounded numbers and fake metrics | Unfounded numbers, reviews, or successes are shown as real content | Real values with a source, a stated mock boundary | All |
| Components without states | Reachable loading, error, and empty states are left out as if all were normal, or false success is shown | States whose reason for not applying was confirmed. `states.md` sets the criteria for states | All |
| Habitual idle motion | Repeated movement with no purpose for state, interaction, or content competes with the main information and actions | Real loading and progress feedback, effects the user specified. Do not conclude from property names alone | All |
| Navigation or gestures that break convention | The current platform's or task's contract for moving, returning, and operating is changed without grounds | A real alternative, an approved platform variation. `flow-ia.md` sets the criteria | Native |

## Exploring legitimate expression

- When setting a new direction, before building, form hypotheses about expression from the brief's subject matter, the nature of the content, and the environment of use, and compare role, formal relationships, and what is given up in options made with real copy, data, and surfaces.
- A hypothesis is a design choice to verify. Do not record it as an approved brand fact. Do not make up service promises, states, or metrics for the sake of comparison.
- Drop expression that meets a slop condition in the table above from the direction stage on.
- Color, typefaces, gradients, texture, and italics are means of expression. They can be legitimate candidates on the grounds of a prior hypothesis and their actual contribution in the options. Do not force achromatic, flat, or single-typeface design as the default answer in order to avoid slop; flat expression is also fine when it fits the task.
- Do not pass off habitual repetition and after-the-fact rationalization as legitimate exploration. Do not judge something not to be slop only because it is new or was put in a blind comparison.

| Prior hypothesis | Grounds to look for in the options | Slop use |
|---|---|---|
| Express the editorial character of literary content through typeface and italic contrast | With the same Korean title, body, and meta text, compare role contrast, lines, and fallback typefaces, and confirm the difference from an alternative without emphasis | Making one word of every title italic regardless of role and attaching an explanation later |
| Express the subject matter of light and space through gradient and texture | On the same content, compare palette relationships, surface depth, information hierarchy, and readability with a flat alternative | Copying the same effect onto every unrelated product and justifying it as "atmosphere" |
| Express the relationship of overlapping work areas through transparent surfaces | With real areas, text, and controls, compare foreground relationships, contrast, and state and width variations, and confirm what an alternative with less transparency gives up | Repeating a glass effect on unrelated cards, or hiding information and controls |

## Deceptive pattern review

- Hidden costs, fake urgency or scarcity, disguised ads, preselection, obstructed exit, nagging, sneaking items in, and automatic conversion to paid are leads to investigate. Do not conclude deception or failure from form alone.
- Confirm on the grounds of the target task's actual explanation, the total, period, and conditions, the user's choices, and how turning off and cancelling behave. Do not call a real deadline, a reconfirmation for safety, or a setting the user chose a fake timer or coercion. Do not judge factual accuracy when you have not seen the grounds; return it as insufficient evidence.
- For fake numbers and metrics, use the matching row in the table above. For demeaning, guilt-inducing, or loss-distorting wording, use the criteria of `ux-copy`; for how cancelling and recovery actually behave, those of `states.md`.
- Return to the owner only the parts that need policy, pricing, or legal interpretation. Do not create a whole journey, new features, or a legal review because of this review.
- Fine: advanced settings unrelated to payment are suitably collapsed. Counterexamples: hiding mandatory costs or conditions before the decision. Applying pressure that does not match the facts. Functionally blocking the cancellation path.
