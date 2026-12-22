# Direction

Criteria for deriving and comparing UX directions. This is a method, not a norm; on the axes a brand guide settles, follow the guide.

## Sources of direction and the baseline

- Derive palette, contrast, and rhythm from the brief's subject matter, the environment of use, and the users.
- Values commonly used in the same industry or category, and values a recommendation tool produced, are the **baseline**. Confirm its source (the product or tool, and when it was checked), and do not adopt it without grounds.
- Each option writes how it differs from the baseline, or why it stays the same. With 3 options, at least 1 deliberately departs from the baseline. This is a default, not a duty.
- When researching reference apps, write the questions to answer first, compare the same task from start to finish across several apps, and then look deeply only at the ones you need. Stop when no new patterns turn up. Write as convention only what you saw repeatedly, and sort it into what to follow, what to consider, and what to avoid. Numbers such as revenue are not evidence that a screen is right.

## Thesis

- Write each option's thesis in three parts: a visual argument (what impression it creates, by what visual means), a content plan (what it shows, in what order and weight), and an interaction argument (how operation and transitions should feel). Do not stop at adjectives; write it as token roles or screen behavior.
- For web landing and brand pages, the content plan writes one job per section (one of explaining, proving, deepening, or converting), one primary visual, and one key message or action. The content plan for product work screens and native apps follows only the criteria in the previous bullet.
- Check questions: Does the thesis come from the brief's subject matter, environment, and users? Does it explain the difference from the baseline? If you swap the product name for its closest competitor, does it stop making sense (if it still makes sense, it is the industry default)? Can it be checked on a screen with real copy and data?

## Comparison criteria

- Before comparing, separate mandatory constraints from trade-off criteria, and judge the current version, if there is one, by the same criteria. With arena, reuse the rubric set beforehand.
- Write what the winner gives up. When comparing behavioral alternatives, explain the actual differences in order, unit of processing, entry point, and point of no return. A visual comparison of the same behavior is valid too.
- Put proof of difference in the approval request in this order: declaration of the comparison axes → comparison of layout trees and grids → captures made with the same real copy and data → differences and the reason for the choice.
- Do the blind comparison with option names and explanations of intent removed, in a fresh context separate from the author (`references/common/review.md` "What reviewers receive"), before the user chooses. Show the result alongside the approval or choice request; it does not replace the user's choice.
- For an option that draws on an external original, set out the expression to take, the expression to change, the reasons for rejection, and the original (repository, version, theme name), and check the sketch against the original.
- Do not create new selection tools, weights, or fixed numbers of candidates.

## Entry points for exploring direction

- **Hallmark:** from the [index](https://github.com/Nutlope/hallmark/blob/main/skills/hallmark/references/themes/index.json) of 50 themes, narrow down only to candidates that fit the brief, brand, and surface. In the chosen theme's original text, read the parts that explain the candidate among tokens, Type, Surfaces, Range, Controls, Motion, Voice, Do-nots, and Build hint.
- **huashu-design (mobile):** in the [huashu-design repository](https://github.com/alchaincyf/huashu-design), look at the 12 App descriptions in `references/design-styles.md`, the comparison sheet `assets/style-specimens/sheet-app.jpg`, and the matching specimens in `assets/style-specimens/app/`. 08 Command Palette suits desktop and keyboard use, so do not use it as a default option for phones.
- Use example images only as references for color balance, typefaces, surfaces, hierarchy, and visual composition. Settle page composition, the hero, section order, and control roles by the target task and the UX criteria.
- Do not use web CSS, Latin fonts, motion, or copy as they are on native surfaces or for Korean; adapt them to the platform, locale, performance, accessibility, and the existing brand and DS. If a material's rules conflict with the project's criteria, the project's criteria win.
- Do not promote a material to a UX criterion or the product DS. Do not copy originals, indexes, images, HTML, or code.
- Do not draw at random, redraw, avoid recently used items, or rotate assignments. Do not drop candidates by use count or similarity to the previous work, and do not assign themes to industries mechanically. Nothing must be used every time or read in full.
- If a material cannot be accessed, return which one and the alternative direction, and do not block deriving a direction altogether.

## Looking up material by question

While realizing an approved direction, read only the items that fit the concrete questions that remain, and do not set a new direction. The bans on copying and promoting and the handling of inaccessible material in "Entry points for exploring direction" apply here too.

| Question | What to read, and its limits |
|---|---|
| In-app expression | The related mechanism and its specimen in `references/app-paradigms.md` of the huashu repository. This is expression seen in stores, not verification of real flows and gestures |
| A particular app's language, messaging, dense shopping | In that app's DESIGN document in [Meliwat](https://github.com/Meliwat/awesome-ios-design-md/tree/main/design-md), content hierarchy, component relationships, and token candidates. Not an official DS or measurements |
| Comparing real placement and density | The related screen index, per-app notes, and original screens in [ui-craft](https://github.com/Achref23illi/ui-craft/blob/master/refs/INDEX.md). If the material does not give a screen's date or version, write that it is unknown, and state that behavior is inferred. Do not take fixed numbers |
| Screen composition and expression | In [Best-Flutter](https://github.com/mitesh77/Best-Flutter-UI-Templates/tree/master/best_flutter_ui_templates/lib), Fitness (asymmetric cards, number and ring metrics), Hotel (photos, prices, ratings, dates, filters), Course (list → detail), and Introduction Animation (onboarding). Completeness of the feature code is a separate matter |
| Realization by state, theme, and width | In [Now in Android](https://github.com/android/nowinandroid), Catalog (selected and disabled variants), Theme (semantic roles, light/dark), adaptive navigation, and the feed, offline, image loading, and failure examples. Do not turn dynamic color, dark, or platform support into product duties |
| Consistency of content expression | Photos, artwork, body text, typefaces, transitions, and shared styles in [Wonderous](https://github.com/gskinnerTeam/flutter-wonderous-app/tree/main/lib/ui). Its several landmarks are variations on one direction |
| Dense web apps, Korean mobile expression | TASTE's dense web app screens ([app.json](https://github.com/Leonxlnx/taste-skill/blob/12af471f627f866411b4bd785b19646d3672784c/skills/taste-skill/library/app.json) and `references/app-screens.md` in the same commit; the latest version does not have them), and [K-style](https://github.com/vmc-inner-circle/k-style-ui-ux/tree/main/plugins/k-style-ui-ux/core/foundation/palettes)'s Korean mobile expression, palettes, and Korean text rendering examples. Do not extend web observations to native measurements |
| Typeface and color combinations | Typeface and color combinations with reasons in [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/src/ui-ux-pro-max/data), and color seeds with reasons in [Impeccable](https://github.com/pbakaus/impeccable/blob/main/crates/context/src/palette_data.rs) |
| Implementing an approved web effect | The matching recipe, media conditions, and fallback in [MotionSites](https://github.com/Motionsites-AI/claude-skill/blob/main/plugins/motionsites-web-builder/skills/motionsites-web-builder/references/techniques/INDEX.md). Do not bring in its number of effects or default effects |
| Baseline for a named brand or site | One document that fits the question, to start with, from [XIAS](https://github.com/plugin87/ux-ui-agent-skills/blob/main/design-systems/library.json) or [awesome-design-md](https://github.com/VoltAgent/awesome-design-md/tree/main/design-md). Distinguish observation, estimation, and recommendation, and surface and date, and confirm important judgments on the original site |
