# UI copy criteria

The tone, glossary, banned wording, i18n format, and formatters the product set take precedence over this document.

The `skills/` paths in this file are relative to the directory directly above `skills/` in this file's resolved real path.

## Scope and product inputs

- Do not carry over the spelling, punctuation, avoidance of "please," sentence case, or em dash rules of English guidance as bans on Korean.
- ICU and CLDR do not mean an installed library. Display values with the formatters and i18n format the product uses, and do not require adopting a new library.
- Landing copy on web marketing surfaces is outside the scope of this skill. `skills/ux-mode/references/craft.md` "Web landing and brand pages" covers the form of landing pages, and `skills/ux-mode/references/anti-slop.md` "Pattern judgment" covers slop expression on landing pages.

## Action labels and terms

- A label states the actual action and its target. Use the same term for the same action and different terms for different actions, and follow the product glossary.
- Noun-form buttons and tabs are also fine when the meaning is clear. Do not turn every label into a verb form.
- Write a label whose purpose is to move to another tab or screen so that the destination is clear before pressing. 「전체보기」 and 「자세히 보기」 are also fine when the label together with the title of its section or item shows the destination. If pressing leaves the current tab and the title does not make that clear, put the destination in the label.
- Fine: 「파일 보내기」 on a button that sends a file; always the same term for the same copy action; 「변화 탭에서 보기」 for going to another tab. Counterexamples: hiding a transfer behind 「멋진 시작」. Labeling an action with a different meaning 「저장」. Sending the user to another tab with a 「전체보기」 that seems to open the full list.
- Observe: compare how the string connects to the actual behavior, the destination that can be read from the label and the section or item title, and the actual result after pressing.

## Politeness and tone

- The product chooses between the 해요체 and 합니다체 speech levels and the form of address. Do not force one style on the grounds of language norms.
- Do not mix sentence endings in the same context. In failure or risk contexts, guide the next action without jokes or exaggeration.
- Fine: 「저장했어요」 in a product that uses 해요체; a calm next action on failure. Counterexamples: mixing 「저장했어요」 and 「삭제되었습니다」 on one screen. An outage screen with nothing but a joke.
- Observe: collect copy from the same context and compare endings and forms of address. Do not assert emotional effects on users without research.

## Error causes and recovery

- For each error, connect error code → state → copy key → observable problem and permitted recovery.
- Do not blame input for a failure the user cannot fix. If the result is not known (unknown), do not conclude that it failed; guide the user to how to check the result. If the side effects are unknown, do not promise a retry.
- Fine: 「이메일 주소를 입력해 주세요」 when a required email is empty. A way to check whether it was saved when the save result is unknown. Counterexamples: writing unknown as 「저장되지 않았어요」. Offering only 「다시 시도해 주세요」 when there is a risk of duplicate payment.
- Observe: compare the actual error contract with the copy mapping, the rendered connection to the field (using the accessibility results), and how recovery actually behaves. `skills/ux-mode/references/states.md` judges whether input is preserved.

## Empty states

- Guide only to next actions the user can actually take. Do not put an action button or a new feature on every empty screen.
- Fine: 「조건에 맞는 항목이 없어요」 and a filter reset for 0 filter results. Counterexamples: writing 0 filter results as 「모두 삭제됐어요」. Pointing a user without creation permission to a create button.
- Observe: compare with the state and permission information and the action under actual conditions.

## Product screen copy

Applies to titles and supporting text on dashboards, app screens, admin tools, and operations workspaces.

- Put the current location, state, and action ahead of promises, atmosphere, or brand voice. A section title states what the area is and what can be done there.
- Keep supporting text short, usually one sentence, covering one of scope, behavior, freshness, or its value for judgment. If a sentence could appear in a homepage hero or an ad, rewrite it until it is product screen copy.
- Unless requested, do not add hero copy or summary banner copy to a work screen, and if it is already there, propose removing it. Also propose removing sections that do not help with work, checking, or judgment. Pass screen structure changes such as removing banners or sections to `skills/ux-mode/playbooks/decide.md`. Do not put design explanations or prompt-style wording in screen copy.
- Fine: 「선택한 지표」, 「요금제 상태」, 「마지막 동기화 3분 전」, and supporting text 「최근 7일 결제 완료 건만 집계해요」. Counterexamples: 「당신의 일을 더 가볍게」 at the top of a settings screen. 「이 화면은 주요 지표를 한눈에 보여 줍니다」 above a table.
- Observe: check whether the area, state, and action remain clear when only titles, labels, and numbers are left. Do not assert without research that real operators understand it; write that as a hypothesis.

## Complete messages and keys

- Keep one sentence as one message. Do not join sentence fragments; put values such as names and quantities in as variables so that word order and branching are handled per locale (select and plural in ICU MessageFormat).
- Follow the product's i18n format, variable names and types, and key rules. If the product has no format, propose keys as `{screen}.{component}.{element}` in general, `{screen}.state.{state}.{element}` for states, and `error.{code}.{title|body|action}` for errors, and propose splitting copy files per locale. Native follows the platform's string resource format. Do not move existing keys to the proposed format.
- Fine: keeping 「{name}에게 파일을 보냈어요」 as one message. Counterexamples: keeping 「님에게」 and 「파일을 보냈어요」 separately and joining them to a name. A variable is missing.
- Observe: compare keys, call sites, and variables statically, put characters that need escaping into the variables, and look at the render of complete sentences that went through the actual formatter and branches.

## Particles and dynamic names

Applies when a Korean particle follows a dynamic name or value.

- Distinguish choosing the particle, such as 은/는 and 이/가, from writing it attached to the word (한글 맞춤법 commentary, article 41). First check the product's existing language tool or the range of accepted input.
- Do not infer the pronunciation of Latin letters, numbers, or codes from the last character alone. If the pronunciation cannot be settled, write a sentence without a particle or return it as open. Do not change the original name to match its pronunciation.
- Fine: 「민수는 편집할 수 있어요」. For `X7`, whose pronunciation is unknown, 「선택한 이름: X7」. Counterexamples: 「민수 는」. Choosing the particle from the last character of a code alone.
- Observe: check the range the template and tool support with names that end with and without a final consonant, Latin letters, numbers, incomplete characters, and an empty value.

## Quantities, numbers, and currency

Applies when quantities, numbers, currency, or units go into the copy.

- Write a counting unit noun with a space before it; it may be attached when it shows order or is used with Arabic numerals (commentary, article 43). Standardizing on one of the allowed forms is the product's notation choice.
- Korean quantities have the single CLDR plural category `other`. That does not mean merging 0, unknown, and error into the same copy. For 0, use the empty state copy.
- The product data sets the original value, currency, unit, and precision. A locale is not an exchange rate or rounding policy. Display values with the product's formatter.
- Fine: 「한 장 추가」; 1개 and 2개 from `{count}개`; KRW 1200 displayed with the product's ko formatter; a ratio of 0.12 displayed as 12%. Counterexamples: writing 「한장」 as the regular form. Always fixing `3장` as a violation. 「2개들」. Attaching 「원」 to every currency. Feeding 12 back in as a ratio and displaying 1,200%.
- For percentages, first check whether the formatter takes a ratio (0.12) or a percentage number (12).
- Observe: feed the formatter 0, 1, 2, negative numbers, decimals, large values, and other currencies, and check the render and how it is read aloud.

## Dates and time zones

Applies when dates or times go into the copy.

- Distinguish the locale, the calendar, the time zone, and a date-only value from a point in time (instant). Do not assume Asia/Seoul because the screen is in Korean. Display in the actual reference time zone and check deadline boundaries.
- Fine: converting a time to the specified time zone. Keeping a date value such as a birthday as the date. Counterexamples: only attaching 「한국 시간」 to a UTC value. Converting a date value to UTC midnight and displaying the previous day.
- Observe: check in the render the type and source of the value, the formatter's behavior at midnight and date boundaries, and the region's daylight saving time.

## Length and character boundaries

- First check the unit of the length limit (bytes, code units, code points, graphemes). Grapheme boundaries follow UAX #29. The number of graphemes is neither storage size nor screen width, so check size in bytes and width by rendering, separately.
- Look at it with actual fonts and widths, long dynamic values, enlarged text, and line breaks. Do not arbitrarily normalize or shorten stored names and IDs.
- Use truncation only when the action and its target can still be understood after clipping and the full information can be reached. Do not truncate information that reads as a different value when only part of it shows, such as amounts, quantities, and dates; when space runs short, change the layout or use an abbreviated format the product has set. Do not create new global character-count or screen-width criteria.
- Fine: 「가」, jamo being composed, and emoji are preserved as the contract says, and the full information of long copy can be reached. Counterexamples: cutting in the middle of a byte sequence. Passing copy whose negation or target name is clipped because it is within 20 characters.
- Observe: compare the string processing path, the actual formatter and render, and, for enlarged text, `ux-accessibility` results.

## Preserving originals and slop expression

- Fix only approved UI copy. Keep users' original text and names, canonical legal text, quotations, code and keys, and product names as they are, down to the punctuation. When you remove or shorten text on the screen and that text is the only name of a control or informative image, keep it as the accessible name.
- Prohibited copy: wording the product bans, copy that states an undecided matter as settled, and the slop expressions below.
- Judge a slop expression by whether it stands in for actual information, not by words or punctuation: parallel modifiers with no real difference, labels that hide the action, copy that contradicts the actual state, reassurance that leaves out the target or conditions, and embellishment that repeats without new information. A dash is a problem only when it makes the condition or target ambiguous.

| Habitual expression | Direction for fixing | Fine |
|---|---|---|
| 「더 스마트한 관리, 더 완벽한 일상」 | Write the target and action with a confirmed feature: 「이번 주 예약을 한곳에서 확인하세요」 | A parallel sentence that explains a real difference in a comparison |
| Button 「놀라운 경험 시작하기」 | Write the actual behavior: 「예약하기」, 「초안 저장」 | Approved campaign copy, as long as it is truthful about the result of pressing |
| 「매끄럽게 완료했어요」 on a failure screen | Only the confirmed state and recovery: 「저장하지 못했어요. 다시 시도해 주세요」 | Success copy when actual completion is confirmed |
| 「안심하고 계속하세요」 in a deletion notice | Write what is deleted and whether it can actually be recovered | Security or recovery guidance with actual grounds |
| 「혁신적인·완벽한·새로운」 in every section | Remove it or make it concrete if there is no new information. The word itself is not a violation | Copy that distinguishes creating something new, such as 「새로운 주소 추가」 |

- Observe: compare the differences between the original and the fixed copy with the allowed scope, and read the context.

## Defensive wording

- In an option to decline, do not belittle the person who declines or induce guilt (「괜찮아요, 계속 손해 볼게요」). Do not pressure with losses that do not match the facts.
- When telling users about actual data loss, state clearly the target, the result, and whether it can be recovered. This is not pressure.
- `skills/ux-mode/references/states.md` owns how cancelling and recovery actually behave.
- Fine: neutral 「유지하기」 and 「해지하기」, notice of an actual loss. Counterexample: asserting that saving failed to pressure the user into paying.
- Observe: compare the options' copy with the meaning of the actual states and actions, and return effects you could not confirm as limits.
