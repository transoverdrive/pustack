# Sources and terms of use

External sources of the three skills `ux-mode`, `ux-copy`, and `ux-accessibility`, and of `skills/poteto-mode/playbooks/ui-conformance.md`. Used only when writing or changing them, not read at run time.

- Rows without their own date were consulted on 2026-12-14 (the "Repositories whose methods were borrowed" section uses the date at the head of that section). On that day the listed sections were opened and compared with the skill text.
- **Treatment:** `copy` copied as is, `rewrite` meaning rewritten, `structure` only the structure used, `quote` short quotation, `external-tool` opened or run from outside without being included in the distribution. The bundled shadcn/ui and Base UI documents are `copy`. Files under `references/systems/hig/`, and some under `material/`, are summaries that also contain wording taken from or close to the original.
- Procedures, record locations, judging methods, anti-slop patterns, and craft's questions about form that are not in these tables are working rules this skill set, and they claim no external facts.
- When you change a criterion, also update the version and consulted date of its row.

## Terms of use

| Label | Meaning |
|---|---|
| W3C Document License, W3C/WAI | Copying with attribution is allowed, but distributing modified versions is restricted. Only paraphrases and links are used |
| Apple | No reuse permission is stated, and the site terms restrict copying and translation. The original belongs to Apple Inc. and is not covered by the MIT License. Only paraphrases and links are used, except `references/systems/hig/`, which also contains wording close to the original (see `NOTICE.md` at the package root) |
| Android | Documents CC BY 2.5, code samples Apache-2.0 (except where noted) |
| Google terms | Help pages. No separate reuse permission was found |
| NN/G | All Rights Reserved. Only short quotations and links are allowed |
| OGL v3.0 | May be reused with attribution (except where noted) |
| Unicode | Data and software are under Unicode License v3. For documents, only paraphrases and links are used |
| Not checked | The terms of use were not opened. Only paraphrases and links are used; check them before copying anything |

## Accessibility

| File and section | Source | URL | Version or update date | Terms of use | Treatment |
|---|---|---|---|---|---|
| all of a11y.md, ux-accessibility step 2 | WCAG 2.2, each SC, the glossary, §5.2 | <https://www.w3.org/TR/WCAG22/> | Recommendation 2024-12-12 | W3C Document License | rewrite |
| a11y.md name, role, value | APG Read Me First "No ARIA is better than Bad ARIA" | <https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/> | Update date not shown | W3C/WAI | rewrite |
| a11y.md name, role, value | APG Disclosure, Button "Keyboard Interaction" | <https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/> , <https://www.w3.org/WAI/ARIA/apg/patterns/button/> | Update date not shown | W3C/WAI | rewrite |
| a11y.md keyboard, focus, and modals | APG Dialog (Modal) | <https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/> | Update date not shown | W3C/WAI | rewrite |
| a11y.md keyboard, focus, and modals | Understanding 2.4.11 | <https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html> | 2026-06-15 | W3C/WAI | rewrite |
| a11y.md contrast | Understanding 1.4.3, 1.4.11 | <https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html> , <https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html> | Both 2026-11-16 | W3C/WAI | rewrite |
| a11y.md form errors | Understanding 3.3.1, 3.3.2 | <https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html> , <https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html> | Both 2026-11-02 | W3C/WAI | rewrite |
| a11y.md motion, status messages | Understanding 2.3.3, 4.1.3 | <https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html> , <https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html> | 2025-09-16, 2026-10-04 | W3C/WAI | rewrite |
| a11y.md contrast, form errors (native) | WCAG2ICT, SC 1.4.3, 1.4.4, 2.5.8, 3.3.1–3.3.3 | <https://www.w3.org/TR/wcag2ict-22/> | Group Note 2025-12-11 | W3C Document License | rewrite |
| ux-accessibility step 4 | WAI Easy Checks introduction, Selecting Tools | <https://www.w3.org/WAI/test-evaluate/preliminary/> , <https://www.w3.org/WAI/test-evaluate/tools/selecting/> | 2023-08-09, 2024-05-13 | W3C/WAI | rewrite |
| a11y.md Apple surfaces, contrast, touch | Apple HIG Accessibility | <https://developer.apple.com/design/human-interface-guidelines/accessibility> | Change log 2025-06-09 | Apple | rewrite |
| a11y.md touch | Apple HIG Buttons | <https://developer.apple.com/design/human-interface-guidelines/buttons> | 2025-12-16 | Apple | rewrite |
| a11y.md touch, enlarged text | Apple HIG Typography | <https://developer.apple.com/design/human-interface-guidelines/typography> | 2025-12-16 | Apple | rewrite |
| a11y.md Apple surfaces | Apple HIG VoiceOver | <https://developer.apple.com/design/human-interface-guidelines/voiceover> | 2025-03-07 | Apple | rewrite |
| a11y.md contrast | Apple HIG Dark Mode | <https://developer.apple.com/design/human-interface-guidelines/dark-mode> | 2024-08-06 | Apple | rewrite |
| a11y.md form errors | Apple HIG Entering data, Text fields | <https://developer.apple.com/design/human-interface-guidelines/entering-data> , <https://developer.apple.com/design/human-interface-guidelines/text-fields> | 2023-06-21, 2023-06-05 | Apple | rewrite |
| a11y.md contrast, enlarged text, motion | App Store Connect Help: Sufficient Contrast, Larger Text, Reduced Motion evaluation criteria | <https://developer.apple.com/help/app-store-connect/manage-app-accessibility/sufficient-contrast-evaluation-criteria> (the others start with `larger-text-` and `reduced-motion-`) | Update date not shown | Apple | rewrite |
| a11y.md touch, contrast | Android Make apps more accessible | <https://developer.android.com/guide/topics/ui/accessibility/apps> | 2026-12-09 | Android | rewrite |
| a11y.md touch (minimum text) | Android Design, Accessibility | <https://developer.android.com/design/ui/mobile/guides/foundations/accessibility> | 2026-11-30 | Android | rewrite |
| a11y.md contrast, touch | Android Core app quality "Accessibility" | <https://developer.android.com/docs/quality-guidelines/core-app-quality> | 2026-12-02 | Android | rewrite |
| a11y.md Android surfaces | Android Test your app's accessibility | <https://developer.android.com/guide/topics/ui/accessibility/testing> | 2026-10-23 | Android | rewrite |
| a11y.md form errors, status messages | Compose Semantics "Error components" and the live region section | <https://developer.android.com/develop/ui/compose/accessibility/semantics> | 2026-12-09 | Android | rewrite |
| a11y.md form errors | AccessibilityNodeInfo `setError`, `setContentInvalid` | <https://developer.android.com/reference/android/view/accessibility/AccessibilityNodeInfo> | 2026-12-04 | Android | rewrite |
| a11y.md enlarged text | Android 14 Features "Non-linear font scaling to 200%" | <https://developer.android.com/about/versions/14/features> | 2026-12-04 | Android | rewrite |
| a11y.md contrast, touch, enlarged text | Android Accessibility Help: Color contrast, Touch target size, Text scaling | <https://support.google.com/accessibility/android/answer/7158390> , <https://support.google.com/accessibility/android/answer/7101858> , <https://support.google.com/accessibility/android/answer/12159181> | Update date not shown | Google terms | rewrite |
| a11y.md motion | Android Help "Remove animations" | <https://support.google.com/accessibility/android/answer/11183305> | Update date not shown | Google terms | rewrite |
| a11y.md contrast (transparency and contrast settings) | Apple HIG Materials "Liquid Glass" (the appearance of materials can differ with the reduce transparency and increase contrast settings). The condition for increase contrast is in the HIG Accessibility row above | <https://developer.apple.com/design/human-interface-guidelines/materials> | Change log 2025-09-09 | Apple | rewrite |
| a11y.md contrast (web settings) | MDN `prefers-reduced-transparency`, `prefers-contrast` | <https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-transparency> , <https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-contrast> | Consulted 2026-12-18 | MDN (CC BY-SA 2.5) | rewrite |

## Copy and general UX

| File and section | Source | URL | Version or update date | Terms of use | Treatment |
|---|---|---|---|---|---|
| copy.md particles, quantities | National Institute of Korean Language, 한글 맞춤법 articles 41 and 43 with commentary | <https://korean.go.kr/kornorms/regltn/regltnView.do> | Notice 2017-12, in force 2017-03-28 | No terms of use found on the screen opened | rewrite |
| copy.md particles, quantities | 「한글 맞춤법·표준어 규정 해설」, article 41 (PDF p. 101) and article 43 (pp. 103–105) | <https://www.korean.go.kr/attachFile/%ED%95%9C%EA%B8%80%EB%A7%9E%EC%B6%A4%EB%B2%95%20%ED%91%9C%EC%A4%80%EC%96%B4%EA%B7%9C%EC%A0%95%20%ED%95%B4%EC%84%A4.pdf> | Issued 2018-12-21 | Not found in the extracted text | rewrite |
| copy.md particles, quantities (edition) | Korean Law Information Center, 한글 맞춤법 | <https://www.law.go.kr/행정규칙/한글맞춤법> | Current, 2017-03-28 | Not checked | rewrite |
| copy.md particles, quantities (edition) | Article-by-article history of the language norms, first screen sorted by effective date | <https://korean.go.kr/kornorms/history/historyList.do> | Latest entry 2017-03-28 | Same as above | rewrite |
| copy.md complete messages | ICU Formatting Messages "Overview" and "Complex Argument Types" and "Quoting/Escaping" | <https://unicode-org.github.io/icu/userguide/format_parse/messages/> | Update date not shown | Unicode | rewrite |
| copy.md quantities | CLDR 49 Language Plural Rules, ko | <https://www.unicode.org/cldr/charts/49/supplemental/language_plural_rules.html#ko> | CLDR 49, 2026-10-22 | Unicode | rewrite |
| copy.md currency | CLDR 49 territory and currency data, KRW | <https://www.unicode.org/cldr/charts/49/supplemental/detailed_territory_currency_information.html> | CLDR 49 | Unicode | rewrite |
| copy.md numbers and currency | CLDR Number and currency patterns "Types of Number Patterns" | <https://cldr.unicode.org/translation/number-currency-formats/number-and-currency-patterns> | Update date not shown | Unicode | rewrite |
| copy.md percentages | UTS #35 Part 3 number symbols and pattern characters | <https://www.unicode.org/reports/tr35/tr35-numbers.html> | Latest version when consulted | Unicode | rewrite |
| copy.md percentages | ICU Number Skeletons "Examples" and "Unit" | <https://unicode-org.github.io/icu/userguide/format_parse/numbers/skeletons.html> | Update date not shown | Unicode | rewrite |
| copy.md dates and time zones | UTS #35 Part 4 "Using Time Zone Names" | <https://www.unicode.org/reports/tr35/tr35-79/tr35-dates.html> | CLDR 49, 2026-10-21 | Unicode | rewrite |
| copy.md dates and time zones | CLDR Date/Time Patterns | <https://cldr.unicode.org/translation/date-time/date-time-patterns> | Update date not shown | Unicode | rewrite |
| copy.md dates and time zones | W3C Working with Time and Timezones §3.4.1, §3.4.3 | <https://www.w3.org/TR/timezone/> | Group Note Draft, 2026-11-20 | W3C Document License | rewrite |
| copy.md length and character boundaries | UAX #29 §3, GB6–8, GB11 | <https://www.unicode.org/reports/tr29/tr29-49.html> | rev. 49, 2026-09-01 | Unicode | rewrite |
| copy.md labels, tone, errors, empty states | Apple HIG Writing "Getting started" and "Best practices" | <https://developer.apple.com/design/human-interface-guidelines/writing> | 2025-12-16 | Apple | rewrite |
| copy.md scope, labels, tone; ux-principles.md self-evidence | GOV.UK Writing for user interfaces | <https://www.gov.uk/service-manual/design/writing-for-user-interfaces> | 2018-04-16 | OGL v3.0 | rewrite |
| copy.md scope (dashes) | GOV.UK style guide A to Z, date and time ranges | <https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/> | Not checked | Not checked | rewrite |
| copy.md errors, states.md preserving input, review "Finding problems" | GOV.UK Error message | <https://design-system.service.gov.uk/components/error-message/> | Update date not shown | OGL v3.0 | rewrite |
| copy.md politeness and tone | Toss article on its error message system | <https://toss.tech/article/introducing-toss-error-message-system> | Date not checked | Not checked | structure |
| copy.md defensive wording, anti-slop.md deceptive patterns | NN/G Deceptive Patterns | <https://www.nngroup.com/articles/deceptive-patterns/> | 2023-12-01 | NN/G | quote (example), rewrite |
| anti-slop.md deceptive patterns | Deceptive Patterns "Types" | <https://www.deceptive.design/types> | Not shown (©2026) | Attribution required | rewrite |
| ux-principles.md conventions, states.md feedback, review "Finding problems" | NN/G 10 Usability Heuristics #1~#10 | <https://www.nngroup.com/articles/ten-usability-heuristics/> | Reviewed 2024-01-30 | NN/G | rewrite |
| ux-principles.md scanning | NN/G First 2 Words | <https://www.nngroup.com/articles/first-2-words-a-signal-for-scanning/> | 2009-04-06 | NN/G | rewrite |
| ux-principles.md cognitive load | Miller 1956 | <https://psychclassics.yorku.ca/Miller/> | 1956 | Not checked | rewrite |
| ux-principles.md cognitive load | Chernev et al. 2015, moderator sections and "Discussion" | <https://chernev.com/wp-content/uploads/2017/02/ChoiceOverload_JCP_2015.pdf> | JCP 25(2) | © 2014 Society for Consumer Psychology | rewrite |
| ux-principles.md cognitive load | NN/G Progressive Disclosure "Usability Criteria" | <https://www.nngroup.com/articles/progressive-disclosure/> | 2006-12-03 | NN/G | rewrite |
| ux-principles.md grouping | W3C Page Structure | <https://www.w3.org/WAI/WCAG2/supplemental/patterns/o2p03-page-structure/> | Posted 2022-01 | W3C/WAI | rewrite |
| ux-principles.md grouping | W3C White Spacing | <https://www.w3.org/WAI/WCAG2/supplemental/patterns/o3p10-whitespace/> | Posted 2022-01 | W3C/WAI | rewrite |
| ux-principles.md grouping | NN/G Proximity | <https://www.nngroup.com/articles/gestalt-proximity/> | 2020-08-02 | NN/G | rewrite |
| ux-principles.md grouping, self-evidence | NN/G Similarity | <https://www.nngroup.com/articles/gestalt-similarity/> | 2020-09-06 | NN/G | rewrite |
| ux-principles.md grouping | NN/G Common Region | <https://www.nngroup.com/articles/common-region/> | 2020-07-12 | NN/G | rewrite |
| ux-principles.md placement | NN/G Fitts's Law "Applications to UX" | <https://www.nngroup.com/articles/fitts-law/> | 2022-07-31 | NN/G | rewrite |
| ux-principles.md controls | APG Switch | <https://www.w3.org/WAI/ARIA/apg/patterns/switch/> | Not checked | W3C/WAI | rewrite |
| ux-principles.md controls | APG Checkbox | <https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/> | Not checked | W3C/WAI | rewrite |
| ux-principles.md controls | APG Tabs | <https://www.w3.org/WAI/ARIA/apg/patterns/tabs/> | Not checked | W3C/WAI | rewrite |
| ux-principles.md controls | Apple Segmented controls | <https://developer.apple.com/design/human-interface-guidelines/segmented-controls> | 2023-06-21 | Apple | rewrite |
| ux-principles.md controls | Apple Toggles | <https://developer.apple.com/design/human-interface-guidelines/toggles> | 2024-03-29 | Apple | rewrite |
| ux-principles.md controls | GOV.UK Date input | <https://design-system.service.gov.uk/components/date-input/> | Update date not shown | OGL v3.0 | rewrite |
| flow-ia.md close and back | Android Principles of navigation | <https://developer.android.com/guide/navigation/principles> | 2026-11-06 | Android | rewrite |
| flow-ia.md overlays | APG Dialog (Modal) | <https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/> | Not checked | W3C/WAI | rewrite |
| flow-ia.md overlays | APG Tooltip | <https://www.w3.org/WAI/ARIA/apg/patterns/tooltip/> | Work in progress, before consensus | W3C/WAI | rewrite |
| flow-ia.md overlays | Apple Sheets | <https://developer.apple.com/design/human-interface-guidelines/sheets> | 2026-03-24 | Apple | rewrite |
| flow-ia.md overlays | Apple Modality | <https://developer.apple.com/design/human-interface-guidelines/modality> | 2023-12-05 | Apple | rewrite |
| flow-ia.md overlays | Apple Popovers | <https://developer.apple.com/design/human-interface-guidelines/popovers> | Not checked | Apple | rewrite |
| flow-ia.md overlays | Android Bottom sheets | <https://developer.android.com/develop/ui/compose/components/bottom-sheets> | 2026-12-09 | Android | rewrite |
| flow-ia.md overlays | Android Drawer | <https://developer.android.com/develop/ui/compose/components/drawer> | 2026-12-09 | Android | rewrite |
| flow-ia.md list style | NN/G Infinite Scrolling | <https://www.nngroup.com/articles/infinite-scrolling-tips/> | 2022-09-04 | NN/G | rewrite |
| states.md processing and feedback | Apple Progress indicators | <https://developer.apple.com/design/human-interface-guidelines/progress-indicators> | 2023-09-12 | Apple | rewrite |
| states.md processing and feedback | NN/G Skeleton Screens 101 | <https://www.nngroup.com/articles/skeleton-screens/> | 2023-06-04, reviewed 2026-09-02 | NN/G | rewrite |
| states.md processing and feedback | NN/G Response Times | <https://www.nngroup.com/articles/response-times-3-important-limits/> | 1993-01-01, supplemented 2014 | NN/G | rewrite |
| states.md risky actions | WCAG 2.2 SC 3.3.4 | <https://www.w3.org/TR/WCAG22/#error-prevention-legal-financial-data> | 2024-12-12 | W3C Document License | rewrite |
| states.md risky actions | Understanding 3.3.4 | <https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html> | 2025-09-16 | W3C/WAI | rewrite |
| states.md risky actions | NN/G Confirmation Dialogs | <https://www.nngroup.com/articles/confirmation-dialog/> | 2018-02-18, reviewed 2026-08-07 | NN/G | rewrite |
| craft.md motion | Apple Motion | <https://developer.apple.com/design/human-interface-guidelines/motion> | 2025-09-09 | Apple | rewrite |
| craft.md haptics | Apple Playing haptics | <https://developer.apple.com/design/human-interface-guidelines/playing-haptics> | 2024-05-07 | Apple | rewrite |
| craft.md data | Apple Charting data | <https://developer.apple.com/design/human-interface-guidelines/charting-data> | 2022-09-23 | Apple | rewrite |
| craft.md adaptation (line breaks) | W3C Requirements for Hangul Text Layout and Typography §7.1.1 | <https://www.w3.org/TR/klreq/> | Group Note Draft, 2026-03-21 | W3C Document License | rewrite |
| review "Finding problems" | NN/G How to Conduct a Heuristic Evaluation | <https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/> | 2023-06-25 | NN/G | structure |
| review "Finding problems" | NN/G Severity Ratings | <https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/> | 1994-11-01 | NN/G | structure |
| review "Finding problems" | Apple Design principles | <https://developer.apple.com/design/human-interface-guidelines/design-principles> | 2026-06-08 | Apple | rewrite |
| review "Finding problems" | GOV.UK Design Principles #3, #9 | <https://www.gov.uk/guidance/government-design-principles> | Not checked | OGL v3.0 | rewrite |
| states.md processing and feedback | GOV.UK Button "Disabled buttons" | <https://design-system.service.gov.uk/components/button/> | Update date not shown | OGL v3.0 | rewrite |
| chat.md grouping, sending (grouping by person and time gap, keeping the sending and failed marks within a group) | Stream Chat React MessageList, React Native Message list UI | <https://getstream.io/chat/docs/sdk/react/components/core-components/message-list/> , <https://getstream.io/chat/docs/sdk/react-native/ui/components/message-list-ui/> | v14, v10. Consulted 2026-12-24 | Not checked | rewrite |
| chat.md time and read receipts (the convention of marking every message; in a group, read means everyone has read it) | WhatsApp Help "How to check read receipts" | <https://faq.whatsapp.com/665923838265756/> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| chat.md sending (resending from the failed message) | Apple Support "If you can't send or receive messages on your iPhone or iPad" | <https://support.apple.com/en-us/118433> | Update date not checked. Consulted 2026-12-24 | Apple | rewrite |
| form.md questions and layout, input and validation, multiple steps | GOV.UK Text input, Error message, Error summary, Button, Validation, Question pages, Check answers | <https://design-system.service.gov.uk/components/text-input/> , <https://design-system.service.gov.uk/components/error-message/> , <https://design-system.service.gov.uk/components/error-summary/> , <https://design-system.service.gov.uk/components/button/> , <https://design-system.service.gov.uk/patterns/validation/> , <https://design-system.service.gov.uk/patterns/question-pages/> , <https://design-system.service.gov.uk/patterns/check-answers/> | Update date not checked. Consulted 2026-12-24 | OGL v3.0 | rewrite |
| form.md labels, required and optional, layout, when to validate | NN/g Placeholders, Errors in forms, Required fields, Web form design | <https://www.nngroup.com/articles/form-design-placeholders/> , <https://www.nngroup.com/articles/errors-forms-design-guidelines/> , <https://www.nngroup.com/articles/required-fields/> , <https://www.nngroup.com/articles/web-form-design/> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| form.md required and optional, layout, when to validate | Baymard Inline validation, Required and optional, Multi-column forms | <https://baymard.com/blog/inline-form-validation> , <https://baymard.com/blog/required-optional-form-fields> , <https://baymard.com/blog/avoid-multi-column-forms> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| form.md keyboard and autofill, submitting, step indicator | web.dev Sign-in form, Payment and address form | <https://web.dev/articles/sign-in-form-best-practices> , <https://web.dev/articles/payment-and-address-form-best-practices> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| form.md what to ask, autofill | Understanding 3.3.7, 1.3.5 | <https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html> , <https://www.w3.org/WAI/WCAG22/Understanding/identify-input-purpose.html> | Update date not checked. Consulted 2026-12-24 | W3C/WAI | rewrite |
| chat.md AI answers (saying it is an AI, reading an answer from its beginning, example questions) | NN/g AI chatbots | <https://www.nngroup.com/articles/ai-chatbots-design-guidelines/> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| chat.md AI answers (waiting, stopping and failure) | AI SDK Chatbot, Error handling, Stopping streams | <https://ai-sdk.dev/docs/ai-sdk-ui/chatbot> , <https://ai-sdk.dev/docs/ai-sdk-ui/error-handling> , <https://ai-sdk.dev/docs/advanced/stopping-streams> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| chat.md AI answers (waiting, example questions) | assistant-ui Thread | <https://www.assistant-ui.com/docs/ui/thread> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| account.md when to ask, biometric names, deletion | Apple HIG Managing accounts, NN/g Login walls (2014) | <https://developer.apple.com/design/human-interface-guidelines/managing-accounts> , <https://www.nngroup.com/articles/login-walls/> | Update date not checked. Consulted 2026-12-24 | Apple, not checked | rewrite |
| account.md passwords, sign-in and signup, codes, reset | GOV.UK Password input, Passwords, Create accounts, Confirm a phone number, Confirm an email address | <https://design-system.service.gov.uk/components/password-input/> , <https://design-system.service.gov.uk/patterns/passwords/> , <https://design-system.service.gov.uk/patterns/create-accounts/> , <https://design-system.service.gov.uk/patterns/confirm-a-phone-number/> , <https://design-system.service.gov.uk/patterns/confirm-an-email-address/> | Update date not checked. Consulted 2026-12-24 | OGL v3.0 | rewrite |
| account.md passwords, sign-in and signup, passkeys | web.dev Sign-in form, Sign-up form, Passkey checklist | <https://web.dev/articles/sign-in-form-best-practices> , <https://web.dev/articles/sign-up-form-best-practices> , <https://web.dev/articles/passkey-checklist> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| account.md failed sign-in, already signed up, reset | OWASP Authentication, Forgot Password Cheat Sheet | <https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html> , <https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| account.md passwords, codes | NIST SP 800-63B-4 | <https://pages.nist.gov/800-63-4/sp800-63b/authenticators> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| account.md order and size, provider guidelines | Sign-in button guidelines of Google, Apple, Facebook, and Kakao | <https://developers.google.com/identity/branding-guidelines> , <https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple> , <https://developers.facebook.com/docs/facebook-login/userexperience/> , <https://developers.kakao.com/docs/ko/kakaologin/design-guide> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| account.md passkeys | Google Passkeys user journeys, Android Passkeys, FIDO Passkey Central | <https://developers.google.com/identity/passkeys/ux/user-journeys> , <https://developer.android.com/design/ui/mobile/guides/patterns/passkeys> , <https://www.passkeycentral.org/design-guidelines/> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| account.md consent items, what to have confirmed | Personal Information Protection Commission of Korea, 「개인정보 처리 통합 안내서」 (2025-07, read from a copy) | <https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS217&mCode=G010030000&nttId=11352> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| account.md agree to all, order and size | Korea Communications Commission guide (2014), KRDS consent and sign-in | <https://www.kmcc.go.kr/download.do?fileSeq=40076> , <https://www.krds.go.kr/html/site/global/global_03.html> , <https://www.krds.go.kr/html/site/service/service_03_04.html> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| account.md advertising messages | KISA 「불법스팸 방지 안내서」 (2025-12) | <https://t1.kakaocdn.net/rocket/user-guide/latest-kisa-guide-1.pdf> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| account.md deletion | Google Play account deletion requirements, App Review Guidelines 5.1.1 | <https://support.google.com/googleplay/android-developer/answer/13327111> , <https://developer.apple.com/app-store/review/guidelines/> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| purchase.md Korean law (total price, check before payment, conversion to paid, cancelling, withdrawal) | Korean E-Commerce Act, its decree and rule, and the consumer protection guideline (「전자상거래 소비자보호지침」) | <https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=282793> , <https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=292285> , <https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=292707> , <https://www.law.go.kr/LSW/admRulInfoP.do?admRulSeq=2100000265912> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| purchase.md preselection, discounted price, cancelling | Korea Fair Trade Commission, integrated dark pattern guideline (2026-10-06) | <https://www.ftc.go.kr/www/selectBbsNttView.do?key=12&bordCd=3&nttSn=48089> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| purchase.md declined and cancelled, waiting for deposit, preselection, refund | Toss Payments docs: payment window, widget, API, cancellation | <https://docs.tosspayments.com/guides/v2/payment-window/integration> , <https://docs.tosspayments.com/guides/v2/payment-widget/integration> , <https://docs.tosspayments.com/reference> , <https://docs.tosspayments.com/guides/v2/cancel-payment> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| purchase.md guests, card details, button wording | web.dev Payment and address form, GOV.UK Payment card details | <https://web.dev/articles/payment-and-address-form-best-practices> , <https://design-system.service.gov.uk/patterns/payment-card-details/> | Update date not checked. Consulted 2026-12-24 | Not checked (GOV.UK: OGL v3.0) | rewrite |
| purchase.md completion screen | GOV.UK Confirmation pages | <https://design-system.service.gov.uk/patterns/confirmation-pages/> | Update date not checked. Consulted 2026-12-24 | OGL v3.0 | rewrite |
| purchase.md guests, cart, coupons, billing address | Baymard Checkout UX, Checkout form fields | <https://baymard.com/blog/current-state-of-checkout-ux> , <https://baymard.com/blog/checkout-flow-average-form-fields> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| purchase.md declined payment | Stripe Card declines | <https://docs.stripe.com/declines/card.md> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| purchase.md express payment buttons | Apple HIG Apple Pay, Google Pay brand and UX guidelines | <https://developer.apple.com/design/human-interface-guidelines/apple-pay> , <https://developers.google.com/pay/api/web/guides/brand-guidelines> , <https://developers.google.com/pay/api/web/guides/ux-best-practices> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |
| purchase.md subscription, app store refunds | Apple Auto-renewable subscriptions, Apple HIG In-app purchase, Google Play Subscriptions policy, Play Billing subscriptions | <https://developer.apple.com/app-store/subscriptions/> , <https://developer.apple.com/design/human-interface-guidelines/apple-in-app-purchase.md> , <https://support.google.com/googleplay/android-developer/answer/9900533> , <https://developer.android.com/google/play/billing/subscriptions> , <https://developer.android.com/google/play/billing/lifecycle/subscriptions> , <https://developer.android.com/google/play/billing/integrate> , <https://developer.apple.com/app-store/review/guidelines/> | Update date not checked. Consulted 2026-12-24 | Not checked | rewrite |

## Surfaces, tokens, and DS operation

| File and section | Source | URL | Version or update date | Terms of use | Treatment |
|---|---|---|---|---|---|
| surfaces.md general guidance by stack | React Native: Platform-Specific Code, View Style Props, Text Style Props, Switch | <https://reactnative.dev/docs/platform-specific-code> , <https://reactnative.dev/docs/view-style-props> , <https://reactnative.dev/docs/text-style-props> , <https://reactnative.dev/docs/switch> | 2026-12-09 | Not checked | rewrite |
| surfaces.md general guidance by stack | Android: Preview your UI | <https://developer.android.com/develop/ui/compose/tooling/previews> | 2026-12-09 | Android | rewrite |
| surfaces.md general guidance by stack | Apple: Previews in the canvas, Running your app on simulated or physical devices, Device Hub | <https://developer.apple.com/documentation/xcode/interacting-with-previews-in-the-canvas> , <https://developer.apple.com/documentation/xcode/running-your-app-on-simulated-or-physical-devices> , <https://developer.apple.com/documentation/xcode/device-hub> | Not shown | Apple | rewrite |
| surfaces.md sandbox | Expo: Router notation, Core concepts, Protected routes, Tree shaking | <https://docs.expo.dev/router/basics/notation/> , <https://docs.expo.dev/router/basics/core-concepts/> , <https://docs.expo.dev/router/advanced/protected/> , <https://docs.expo.dev/guides/tree-shaking/> | 2026-02-26, 2026-07-28, 2026-12-11, 2026-10-01 | Not checked | rewrite |
| surfaces.md sandbox | Android: Configure build variants | <https://developer.android.com/build/build-variants> | 2026-12-04 | Android | rewrite |
| surfaces.md evidence ladder | axe-core README | <https://github.com/dequelabs/axe-core> | Default branch | MPL-2.0 (managed by the product that runs it) | external-tool |
| surfaces.md evidence ladder | Apple: Performing accessibility audits for your app | <https://developer.apple.com/documentation/accessibility/performing-accessibility-audits-for-your-app> | Not shown (API for iOS 17 and later) | Apple | external-tool |
| surfaces.md evidence ladder | Android: Test your Compose accessibility | <https://developer.android.com/develop/ui/compose/accessibility/testing> | 2026-12-09 (from Compose 1.8.0) | Android | external-tool |
| surfaces.md capture matrix | App Store Connect: Screenshot specifications. 390×844 is 1170×2532 pixels divided by a scale of 3 | <https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/> | Not shown | Apple | rewrite |
| tokens.md token layers and existing structure | Material 3: Design tokens | <https://m3.material.io/foundations/design-tokens/overview> | Not shown | Apache-2.0 or CC BY 4.0 | rewrite |
| tokens.md token layers and existing structure | Design Tokens Format Module 2025.10, Alias | <https://www.designtokens.org/tr/2025.10/format/> | 2025-10-28 | W3C Community Final Specification Agreement | rewrite |
| base-ds.md choosing the base DS | Apple HIG: Designing for iOS | <https://developer.apple.com/design/human-interface-guidelines/designing-for-ios> | Not shown | Apple | rewrite |
| base-ds.md choosing the base DS | Android: Material Components | <https://developer.android.com/design/ui/mobile/guides/components/material-overview> | 2023-12-20 | Android | rewrite |
| ds-governance.md operating across platforms | Android: System bars, Predictive back | <https://developer.android.com/design/ui/mobile/guides/foundations/system-bars> , <https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture> | 2026-12-09, 2026-12-04 | Android | rewrite |
| ds-governance.md lifecycle and versions | Semantic Versioning. Treating value adjustments as PATCH is this skill's decision | <https://semver.org/> | 2.0.0 | Not checked | rewrite |
| ds-governance.md means of checking compliance | eslint-plugin-react-native `no-color-literals` (up to ESLint 9) | <https://github.com/Intellicode/eslint-plugin-react-native/blob/master/docs/rules/no-color-literals.md> | 5.0.0, 2024-12-30 | MIT | external-tool |
| ds-governance.md means of checking compliance | eslint-plugin-tailwindcss `no-arbitrary-value` (Tailwind 4, ESLint 9 and 10) | <https://github.com/francoismassart/eslint-plugin-tailwindcss/blob/v4/docs/rules/no-arbitrary-value.md> | 4.4.0 | MIT | external-tool |
| ds-governance.md means of checking compliance | ESLint `no-restricted-syntax` | <https://github.com/eslint/eslint/blob/main/docs/src/rules/no-restricted-syntax.md> | 10.17.0 | MIT | external-tool |

## External material opened at run time

The skill text holds only the entry URLs; the commits checked and the terms are kept here. The treatment of all of them is `external-tool`. A license is the one written in the repository's files and does not cover rights to the brands, typefaces, or screen images inside it.

### `direction.md`

| Material | URL | Commit checked | Terms of use |
|---|---|---|---|
| Hallmark | <https://github.com/Nutlope/hallmark/blob/main/skills/hallmark/references/themes/index.json> | `04977e15f3dfd6ee4b74c887dac3eb52665d6c92` | MIT |
| huashu-design, mobile direction | <https://github.com/alchaincyf/huashu-design/blob/master/references/design-styles.md> | `43dc901889c24750a5661fd8defdd98695c57155` | MIT |
| huashu-design, in-app expression | <https://github.com/alchaincyf/huashu-design/blob/master/references/app-paradigms.md> | Same as above | MIT |
| Meliwat | <https://github.com/Meliwat/awesome-ios-design-md/tree/main/design-md> | `5d3aeca239caef3ea4080034eb22ab87cc77fa24` | MIT. The README states that brands and proprietary typefaces belong to their owners |
| ui-craft | <https://github.com/Achref23illi/ui-craft/blob/master/refs/INDEX.md> | `ecee767b007189d5d2866f4d4cebb2fb0d6df6bf` | MIT covers only the text, scripts, and its own images. The README states that app screen captures belong to each company and are for study and reference |
| Best-Flutter | <https://github.com/mitesh77/Best-Flutter-UI-Templates/tree/master/best_flutter_ui_templates/lib> | `c85450cb4367742e879ebfae6cda2b7b4da1c3cd` | A modified MIT text. A sentence saying it is not for sale is attached, so it is not listed as standard MIT |
| Now in Android | <https://github.com/android/nowinandroid/blob/main/app-nia-catalog/src/main/kotlin/com/google/samples/apps/niacatalog/ui/Catalog.kt> | `2982e63cb691ad49cd009aab43dc206fee6699c2` | Apache-2.0 |
| Wonderous | <https://github.com/gskinnerTeam/flutter-wonderous-app/tree/main/lib/ui> | `30ccc36a276223ebbb85dbb290d6ff2facf001ed` | MIT |
| TASTE | <https://github.com/Leonxlnx/taste-skill/blob/12af471f627f866411b4bd785b19646d3672784c/skills/taste-skill/library/app.json> | Commit to read `12af471f627f866411b4bd785b19646d3672784c`. The latest is `952435f63acece7d2fcb4b4d3c1786c1c43603e0` | MIT (both commits) |
| K-style | <https://github.com/vmc-inner-circle/k-style-ui-ux/tree/main/plugins/k-style-ui-ux/core/foundation/palettes> | `fbfff1126d85de9dd535c6bf76f25bc66b105203` | MIT |
| UI UX Pro Max | <https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/src/ui-ux-pro-max/data/typography.csv> | `dc798091282c826f85948d65968ac75492e62b9d` | MIT |
| Impeccable | <https://github.com/pbakaus/impeccable/blob/main/crates/context/src/palette_data.rs> | `f62fb69834780a3794a15656a1121ed51e915c05` | Apache-2.0, has a `NOTICE.md` |
| MotionSites | <https://github.com/Motionsites-AI/claude-skill/blob/main/plugins/motionsites-web-builder/skills/motionsites-web-builder/references/techniques/INDEX.md> | `a57e6d245ec4982fd804db5ac38711569bdfd094` | Instructions, references, and scripts are MIT. `examples` and `media` are separately copyrighted and may not be resold or redistributed |
| XIAS | <https://github.com/plugin87/ux-ui-agent-skills/blob/main/design-systems/library.json> | `d0ee2fa38edea5eba0b3d3a4a43f6b7e9ab923a6` | MIT |
| awesome-design-md | <https://github.com/VoltAgent/awesome-design-md/tree/main/design-md> | `f263c872e7ca1d41581cfee762df0017ce9018cc` | MIT. The README states that it claims no ownership of the sites' visual identity |

### `base-ds.md`

| Material | URL | Commit checked | Terms of use |
|---|---|---|---|
| SEED | <https://seed-design.io/llms.txt> | `c9df82e6994ad92a52897045b573747441d3908a` | Apache-2.0 (repository) |
| Montage | <https://montage.wanted.co.kr/docs/getting-started> | web `c18d874f07bd81ac148d9d97da18c8ae559a5061`, ios `f08e75a90c5e0df1db91615a4eb179cde8ed89eb`, android `6b024989a5d5892fc5ae63b93dcce8e964d631ad` | MIT (terms of use, clause 2). Logos and brand assets have separate guidelines |
| Material Design | <https://m3.material.io/get-started> | Not applicable | Material 3 content and resources are Apache 2.0 or CC BY 4.0 (same page) |
| Apple HIG | <https://developer.apple.com/design/human-interface-guidelines/> | Not applicable | Terms of use not opened |
| Apple Design Resources | <https://developer.apple.com/design/resources/> | Not applicable | No per-resource license text on the page. Not downloaded, so not confirmed |

## Repositories whose methods were borrowed

The sentences were newly written (`rewrite`). This section was consulted on 2026-11-30 (license statements checked), except for rows that give their own date.

| File and section | Borrowed method | Repository | License |
|---|---|---|---|
| `realize` "Surface check" | Write down actions, input, and navigation paths before a change and compare after it | `Nutlope/hallmark` | MIT |
| surfaces.md "Mock isolation," `flow` step 2, direction.md "Sources of direction and the baseline" | One set of example values; finding missing screens through the whole life of what users create; only what was seen repeatedly counts as convention | `vmc-inner-circle/k-style-ui-ux` | MIT |
| surfaces.md "General guidance by stack," craft.md "Motion and adaptation," direction.md "Sources of direction and the baseline" | Standard controls first, motion for frequent actions, observing things in motion, reference app research with set questions | `Appllama/appllama-skills` | MIT |
| `review` step 3, `skills/poteto-mode/playbooks/ui-conformance.md` step 6, tokens.md "Token layers and existing structure" | Only findings tied to a criterion are mandatory; only tokens actually used count as grounds | `ibelick/ui-skills` | MIT |
| `review` step 3, `skills/poteto-mode/playbooks/ui-conformance.md` step 6 | Add machine checks after judging by eye | `pbakaus/impeccable` | Apache-2.0 |
| copy.md "Preserving originals and slop expression" | If removed text is the only name, keep it as the accessible name (WCAG 4.1.2, 1.1.1) | `felipebasurto/unslop-ui` | MIT |
| states.md "Processing and feedback," flow-ia.md "Overlays and notifications" | Avoiding disabled actions without a reason and a modal on top of a modal (confirmed with GOV.UK Button and Apple Modality) | `carmahhawwari/ui-design-brain` | Its statements conflict, so no wording was used |
| direction.md "thesis" | The question of swapping the product name for a competitor's | `Leonxlnx/taste-skill` | MIT |
| direction.md "thesis" | Writing token roles or behavior instead of adjectives | `Motionsites-AI/claude-skill` | Instructions MIT. Examples and media may not be redistributed |
| craft.md "Motion and adaptation," a11y.md "Contrast and meaning by color alone" | Feedback at the moment of pressing and 1:1 tracking, grabbing again during a transition, leaving the way it came in and appearing from the element that opened it, timing and restraint of haptics and sound, responding to transparency and contrast settings (consulted 2026-12-18, commit `82d613b20ae1ef6e8c1951232d8f8edabf784f95`, `skills/apple-design`. Spring values and formulas were not taken) | `emilkowalski/skills` | MIT |
| flow-ia.md "Screen skeleton," states.md "State candidates," copy.md "Action labels and terms" | Ordering sections by contribution to the purpose, the place of input on a screen for checking status, duplicate information and entry points, few records, labels that tell the destination (consulted 2026-12-19. Blanket rules such as "in one place only" and "inline editing first" were changed into criteria judged by reason or condition) | "UX 위계 검토," a document provided by the user (`muse-ux-skill.md`) | Original source and license not confirmed |
| ux-principles.md "Cognitive load and choice" | Placing a choice that changes the rules for later input first, and an answer that gives the user a way out (consulted 2026-12-20, commit `fbfff1126d85de9dd535c6bf76f25bc66b105203`, `core/references/principles.md` 14) | `vmc-inner-circle/k-style-ui-ux` | MIT |
| copy.md "Length and character boundaries" | Not clipping numbers, amounts, and dates (consulted 2026-12-20, commit `82d613b20ae1ef6e8c1951232d8f8edabf784f95`, `skills/break-ui`) | `emilkowalski/skills` | MIT |
| craft.md "Motion and adaptation" | Shifting when a value changes or content arrives late (consulted 2026-12-20, commit `2c72762dbc0c87b787ee4ec3e8c9de2579e57c5a`, `skills/better-typography` and `skills/break`. Font properties were not taken) | `jakubkrehel/skills` | MIT |
| states.md "State candidates" | Not showing the sign-in screen before the session is checked (consulted 2026-12-20, commit `7682d2c38224e35366029dfac57e22d64d17f9f8`, `skills/appllama-app-design-skill`) | `Appllama/appllama-skills` | MIT |
| states.md "State candidates" | Asking for permissions in context (consulted 2026-12-20, commit `eb3fb3a0dccdd957c53a48a28c258cd9163d942b`, `SKILL.md`. The rule to delay sign-in was left as a product decision) | `dickwu/apple-design-skill` | Guidance is MIT. Apple's original text is not covered |
| direction.md "Thesis," craft.md "Images, icons, and data" and "Web landing and brand pages," the "Wrapping everything in cards" examples and 4 new rows in anti-slop.md "Pattern judgment," the "Form and slop" questions in `review` "Six axes," screen assets in `handoff` step 4, copy.md "Product screen copy" | Per-section job on web landing pages, first-viewport hierarchy, hero and first-viewport height, image selection, landing motion checks, primary image handoff items, slop failure patterns, practical product screen copy, review questions (consulted 2026-12-22. Typeface and color counts, motion counts and libraries, cardless layout as default, goal wording such as "award-level," style labels named after products, full-bleed heroes as default for product screens and native, and criteria for writing web marketing and landing copy were not taken) | `openai/skills`, `skills/.curated/frontend-skill` (commit `82d2c5b44ac234ec0f204f647562a4349d90ef43`, 2026-03-20; removed upstream 2026-04-23) | Apache-2.0 (`LICENSE.txt`) |
| chat.md | Grouping by sender, bubble color, ways to reduce times and read receipts, keeping failed messages (checked 2026-12-24. No wording or pictures were used, and the rules on accent color, time, and read receipts were changed by adding conditions) | 5 images provided by the user | Original source and license not confirmed |
| chat.md "Sending and scrolling" | Following only while at the bottom, keeping the position when earlier messages load (consulted 2026-12-22, commit `b37b8de8`, S70 in `references/systems/shadcn/components/message-scroller.md`) | `shadcn-ui/ui` | MIT |
| chat.md "AI answers," scrolling and reading aloud | Keeping the question at the top, no longer following when the user scrolls or selects text, not reading out every character (checked 2026-12-24, commit `b37b8de8`, `references/systems/shadcn/docs/shadcn/message-scroller.mdx`) | `shadcn-ui/ui` | MIT |
| form.md | Field width, labels and placeholders, keyboards (checked 2026-12-24. `hig/components/text-fields.md`, `hig/principles.md`, and `material/components/text-fields.md` in `references/systems/`) | Material inside the package | Follows "Reference materials by system" below |

## Reference materials by system (`references/systems/`)

English materials used as values for the default DS or a chosen base DS (collected 2026-12-22). They exist only in the EN canon `skills/ux-mode/references/systems/` and not in the KO documentation folder. The `references/systems/` paths in the KO text refer to the skill folder once reflected in EN. Ownership and terms of use are in `NOTICE.md` at the package root. Each value carries a source ID, and the source excerpts used for checking are not included in this package.

| System | Source | Version | Treatment |
|---|---|---|---|
| `hig/` | Apple Human Interface Guidelines | Web edition (no overall version number). Per-page change log dates are recorded in the README source table | rewrite |
| `material/` | Material Design 3 (m3.material.io), androidx Compose Material3, Material Color Utilities | m3 content export 2026-12-17, androidx `bbdbff0e` (2026-12-21), MCU `e7dd2e6b` | rewrite |
| `shadcn/` | shadcn/ui documentation and `shadcn-ui/ui` repository, Base UI | `b37b8de8` (2026-12-18), `@base-ui/react` 1.6.0 | rewrite; `docs/` is copy (MIT) |

- When to refresh: when a library version changes, when one year has passed since the last check, or before a new package release.
- SEED and Montage have not been added yet.

## What could not be confirmed

- "UX 위계 검토" (`muse-ux-skill.md`) does not state its source or terms of use. No sentences were copied; only the ideas were reworded.
- The terms of use for m3.material.io content were not confirmed.
- The original Doherty work on response time could not be opened. The skill text only says not to use 400ms as a criterion.
- No matching section was found in the official documentation for putting a SwiftUI screen only in debug builds.
- The download and redistribution terms of Apple Design Resources were not seen, because the files were not downloaded.
- Whether a guarded screen stays in an Expo native bundle was inferred from the documentation and not confirmed with a build.
- No Apple or Android guidance that directly requires native form errors was found in the documents opened.
- For 한글 맞춤법, only articles 41–43 of the current Notice 2017-12 and its commentary were compared.
- The actual app behavior, specimen quality, and authors' measurements in the external material were not checked.
- The original source and terms of use of the 5 images behind chat.md are not known. No wording or pictures were copied; only the ideas were reworded. The input box height and Enter during composition are criteria added in review, with no external source.
- The sources for form.md and chat.md "AI answers" are all in English; conventions in Korean services were not researched. Giving the error count in a toast, showing the step name when the number of steps changes, blocking only sending during an answer, and keeping the previous answer when regeneration fails are working rules for which no source recommending the same approach was found or looked for.
- account.md: the original text of the Korean personal information law and notice that took effect or were revised in 2026, the 8th edition of the KISA guide (2026-11), the Naver sign-in button guidelines, and the full text of App Review Guidelines 4.8 and 5.1.1 could not be read. Whether the 2014 guide is still in force was not confirmed either. The validity of codes (2 minutes for text messages, 10 for email), showing the most used methods large and the less used ones small, saying that an account exists only after verification, and not suggesting a passkey again after "Later" are working rules for which no source recommending the same approach was found.
- purchase.md: the button guidelines of KakaoPay and Toss Pay and the text of the Naver Pay logo guidelines could not be read. No source was found on how Korean services handle guest orders, discount codes, and point fields. The later parts of the Baymard pages and the Apple Pay HIG were read only as summaries. Writing the amount on the pay button, not offering a button to pay again while the result is unknown, telling the user about prices changed or items sold out while in the cart, not opening another confirmation dialog right before payment, showing how a partial cancellation is worked out, telling apart a cancellation received and a refund completed, and not showing the free trial or introductory discount to people who cannot get it are working rules for which no source recommending the same approach was found. No official source was found stating that a pay button alone, without a separate consent checkbox, satisfies the confirmation procedure in Korean law.
