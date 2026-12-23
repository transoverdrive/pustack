# Form

Criteria for the quality of form in sketches and screens. `tokens.md` sets values and roles, and `anti-slop.md` sets pattern bans.

Do not fill positive evidence with only "no slop" or "nothing broken." Compare the screen's actual elements with an alternative on the same data or a valid reference screen, and write the grounds and what is given up. If there is no material, write that the evidence is insufficient, and do not make up scores as if quality had been measured.

## Typography

- With the same real copy, check that the size, weight, width, and contrast of display, body, and meta text show their roles. Check that the character of the typeface combination fits the direction, and that the hierarchy survives with Korean fallback typefaces and enlarged text.
- Fine: a system typeface or a single family with a clear hierarchy. Do not judge quality by the number of families or the name of a typeface.

## Realizing color

- Compare with the actual render whether the chosen palette's neutral surfaces, text, and accent are distinguishable on the screen and whether proportion, temperature, and states relate consistently.
- Fine: several accent colors, intended temperature contrast, chart series colors. Do not create blanket criteria for the number or ratio of colors.
- Judge color roles and canon compliance under DS alignment, and contrast by `ux-accessibility` results. Do not use the same fact twice as grounds for FAIL.

## Layout, density, and rhythm

- Check that the actual order of information corresponds to the repetition and variation of alignment, grouping, and white space, and that the focus of important groups is distinct from visual rest.
- Fine: several focal points on a dashboard, a uniform comparison table. Do not require one focal point or variation per screen.

## Surfaces and effects

- Check that shadow, elevation, texture, and borders show foreground and background, groups, and levels of interaction, and create the depth relationships of the approved direction.
- Fine: OS elevation, intentional flat design. Do not require a number of effects or the use of shadow.

## Repetition and finish

- Check that the same role uses the same visual grammar and that different importance differs as much as needed, and that baselines, alignment, edges, and image sets line up at actual size.
- In a custom-built app bar, check that the visible left edge of the back or home icon lines up with the body content margin. Extend the touch area invisibly, and do not let its width read as padding that pushes the icon inward. Tighten the spacing between adjacent icons by their visible shapes too, but keep their touch areas from overlapping. `ux-accessibility` sets the size of the touch area.
- When a custom-built app bar centers its title, check that the title sits at the center of the full screen width, not of the space left between the buttons on each side, and that it stays in the same place when the buttons change. Shorten a long title before it overlaps the buttons, following `skills/ux-copy/references/copy.md` "Length and character boundaries."
- Fine: uniform items in comparison and repetitive work, the default layout of a standard OS app bar, a left-aligned title. Do not require the variety of making every item different.

## Images, icons, and data

- Look at how images relate to body text and the primary action, and at how recognizable and consistent as a set the icons are (size, stroke, fill). For onboarding, empty state, and success artwork, compare whether line, lighting, and palette form one set, and whether halos appear on the actual background or the artwork competes for focus with the primary action and content.
- For charts, KPIs, and tables, check that the expression fits the task (comparison, trend, proportion) and that axes, units, periods, filters, denominators, totals, and annotations agree with one another, and look for misleading impressions. The meaning of the data, its calculation, precision, and rounding follow the product contract. Do not make blanket rules such as starting every axis at 0, banning pie charts, or forcing displayed values to add up.
- On web brand, place, editorial, and lifestyle product pages, check that there is at least one real image carrying the story. Consider real scenes before abstract gradients or fake 3D objects.
- For an image that will carry text, check that it is chosen or cropped to have an area of even tone, and that readability is secured with an overlay or similar means when needed. Areas with many signs, logos, or text clash with UI text. When several scenes are needed, use multiple images rather than one collage, and do not use photos or scene images with UI frames, splits, or cards drawn into them. Product screenshots do not fall under this.
- Fine: photos in content, platform icon sets, intentionally typography- or illustration-led brand pages. Generating images and logos is outside these criteria. This covers only judging how to choose and crop received images.

## Motion and adaptation

- Check that transition and feedback motion responds to actual input and state, and that meaning survives cancellation and reduced motion. Use the project's canonical values for motion duration and easing. The more frequent an action, the more you reduce or drop its motion, and a dragged element carries on the velocity at the moment of release. Judge movement by watching it move, not from still captures.
- For an element that can be pressed or dragged, check that feedback appears the moment it is pressed, and that while dragged it keeps the point where it was grabbed and follows the finger or pointer. Check that input that grabs again or reverses a moving element is not blocked until the animation ends, and that when grabbed again or reversed it continues from where it is now visible without jumping. Background blocking by a modal is set by `flow-ia.md` "Overlays and notifications," and state and input handling during processing by `states.md` "Processing and feedback."
- Check that things leave in the direction they came in. Check that a menu, Popover, or Sheet that an element opened appears from that element's side. Where the platform's convention differs, follow the convention.
- When a label, number, or status changes or late content comes in, check that the element the user was reading or about to press does not shift unexpectedly. Movement expected from the user's own action, such as expanding a section, is fine. Even when the user caused the change, a different button landing where they were about to press is a counterexample.
- Check that important information and actions and the current work are kept during window changes that are actually supported, such as rotation, split windows, and folding. Do not conclude from fixed-size captures alone that they are preserved during the transition.
- At actual widths, enlarged text, and locales, check that line breaks do not split amounts from their units or break up the sense groups of Korean text, that important columns in inner scroll areas can be found, and that text remains when fonts are delayed, fail, or substitute weights. `ux-copy` sets the meaning of notation.
- If haptics or sound are used, check that they are a supporting signal that matches the visual state and the actual result, that they happen together with the screen change of the action or result that caused them without noticeable delay, that they are used only at meaningful moments such as completion, error, or commit, that they are never the only feedback, and that they follow supported devices and user settings.
- Fine: static screens, intended truncation. Do not require particular durations, spring values, libraries, or numbers of motions, the use of haptics, or a global nowrap or keep-all.

## Web landing and brand pages

Applies only to web landing and brand pages. Product work screens and native apps start with actual work content and do not apply this section.

- **First viewport:** Check that the brand or product is the clearest thing in the first viewport and that there is one visual focal point. If the first viewport still works the same with the image removed, the image is not doing work. If the brand disappears when navigation is covered, the hierarchy is weak.
- **Section order:** The default flow is first viewport (brand, promise, action, primary visual) → evidence (one feature, offer, or proof) → detail (atmosphere, workflow, story) → final action. If you use a different order, write the grounds from the brief or task.
- **Full-bleed hero:** When the brief requires a full-bleed hero, check that the hero itself fills edge to edge without page margins, a frame, or a shared max width, and that width is constrained only for the text and button column. Place text on a calm area of the image.
- **First-viewport height:** A sticky or fixed header is included in the first-viewport height. Check at representative desktop and mobile sizes that the header and hero content fit inside the first viewport. For a `100svh` hero, subtract the header height or overlay the header on top of the hero.
- **Headline:** Check that it is around two to three lines on desktop, readable at a glance on mobile, and does not overpower the brand on a brand page.
- **Text over images:** Check that contrast and pressable areas are secured. Judgment follows `ux-accessibility` results.
- **Landing motion:** Check that motion supports hierarchy or atmosphere, is recognizable in a short recording, does not stutter on mobile, and is consistent within the page. Remove motion that is purely decorative.
- Fine: a boxed hero approved by the brand, a landing page whose primary visual is a product screenshot, a different section order fitted to the task, a static landing page with no motion. Do not require a number of motions or a library.
