# 출처와 이용 조건

`ux-mode`, `ux-copy`, `ux-accessibility` 세 스킬과 `skills/poteto-mode/playbooks/ui-conformance.md`의 외부 출처다. 만들고 고칠 때만 쓰며 실행 중에 읽지 않는다.

- 조회일은 따로 적지 않은 행 모두 2026-12-14다(「방법을 빌린 저장소」 절은 그 절 머리에 적은 날짜). 그날 적은 절을 열어 본문과 대조했다.
- **처리:** `copy` 그대로 복사, `rewrite` 뜻을 다시 씀, `structure` 구조만 씀, `quote` 짧은 인용, `external-tool` 배포물에 넣지 않고 밖에서 열거나 실행함. 함께 넣은 shadcn/ui와 Base UI 문서는 `copy`다. `references/systems/hig/`의 파일과 `material/`의 일부는 요약이지만 원문에서 가져왔거나 원문에 가까운 문장도 들어 있다.
- 이 표에 없는 절차, 기록 위치, 판정 방식, anti-slop 패턴과 craft의 조형 질문은 이 스킬이 정한 작업 규칙이며 외부 사실을 주장하지 않는다.
- 기준을 고치면 해당 행의 판본과 조회일도 고친다.

## 이용 조건

| 표기 | 뜻 |
|---|---|
| W3C Document License, W3C/WAI | 출처를 밝힌 복제는 되지만 수정본 배포는 제한된다. 의역과 링크만 쓴다 |
| Apple | 재사용 허가가 적혀 있지 않고 사이트 약관이 복제와 번역을 제한한다. 원문은 Apple Inc. 소유이며 MIT 적용 대상이 아니다. 의역과 링크만 쓴다. 다만 `references/systems/hig/`에는 원문에 가까운 문장도 있다(패키지 루트 `NOTICE.md`) |
| Android | 문서 CC BY 2.5, 코드 예제 Apache-2.0(따로 적힌 것 제외) |
| Google 약관 | 도움말. 별도 재사용 허가를 찾지 못했다 |
| NN/G | All Rights Reserved. 짧은 인용과 링크만 허용한다 |
| OGL v3.0 | 출처를 밝히면 재사용할 수 있다(따로 적힌 것 제외) |
| Unicode | 데이터와 소프트웨어는 Unicode License v3. 문서는 의역과 링크만 쓴다 |
| 확인 안 함 | 이용 조건을 열지 않았다. 의역과 링크만 쓰며, 복사하려면 먼저 확인한다 |

## 접근성

| 파일·절 | 출처 | URL | 판본·갱신일 | 이용 조건 | 처리 |
|---|---|---|---|---|---|
| a11y.md 전체, ux-accessibility 절차 2 | WCAG 2.2, 각 SC·용어·§5.2 | <https://www.w3.org/TR/WCAG22/> | Recommendation 2024-12-12 | W3C Document License | rewrite |
| a11y.md 이름·역할·값 | APG Read Me First 「No ARIA is better than Bad ARIA」 | <https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/> | 갱신일 미표시 | W3C/WAI | rewrite |
| a11y.md 이름·역할·값 | APG Disclosure, Button 「Keyboard Interaction」 | <https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/> , <https://www.w3.org/WAI/ARIA/apg/patterns/button/> | 갱신일 미표시 | W3C/WAI | rewrite |
| a11y.md 키보드·포커스·모달 | APG Dialog (Modal) | <https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/> | 갱신일 미표시 | W3C/WAI | rewrite |
| a11y.md 키보드·포커스·모달 | Understanding 2.4.11 | <https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html> | 2026-06-15 | W3C/WAI | rewrite |
| a11y.md 대비 | Understanding 1.4.3, 1.4.11 | <https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html> , <https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html> | 둘 다 2026-11-16 | W3C/WAI | rewrite |
| a11y.md 폼 오류 | Understanding 3.3.1, 3.3.2 | <https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html> , <https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html> | 둘 다 2026-11-02 | W3C/WAI | rewrite |
| a11y.md 모션, 상태 알림 | Understanding 2.3.3, 4.1.3 | <https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html> , <https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html> | 2025-09-16, 2026-10-04 | W3C/WAI | rewrite |
| a11y.md 대비, 폼 오류(네이티브) | WCAG2ICT, SC 1.4.3·1.4.4·2.5.8·3.3.1~3.3.3 | <https://www.w3.org/TR/wcag2ict-22/> | Group Note 2025-12-11 | W3C Document License | rewrite |
| ux-accessibility 절차 4 | WAI Easy Checks 도입부, Selecting Tools | <https://www.w3.org/WAI/test-evaluate/preliminary/> , <https://www.w3.org/WAI/test-evaluate/tools/selecting/> | 2023-08-09, 2024-05-13 | W3C/WAI | rewrite |
| a11y.md Apple 표면, 대비, 터치 | Apple HIG Accessibility | <https://developer.apple.com/design/human-interface-guidelines/accessibility> | 변경 기록 2025-06-09 | Apple | rewrite |
| a11y.md 터치 | Apple HIG Buttons | <https://developer.apple.com/design/human-interface-guidelines/buttons> | 2025-12-16 | Apple | rewrite |
| a11y.md 터치, 글자 확대 | Apple HIG Typography | <https://developer.apple.com/design/human-interface-guidelines/typography> | 2025-12-16 | Apple | rewrite |
| a11y.md Apple 표면 | Apple HIG VoiceOver | <https://developer.apple.com/design/human-interface-guidelines/voiceover> | 2025-03-07 | Apple | rewrite |
| a11y.md 대비 | Apple HIG Dark Mode | <https://developer.apple.com/design/human-interface-guidelines/dark-mode> | 2024-08-06 | Apple | rewrite |
| a11y.md 폼 오류 | Apple HIG Entering data, Text fields | <https://developer.apple.com/design/human-interface-guidelines/entering-data> , <https://developer.apple.com/design/human-interface-guidelines/text-fields> | 2023-06-21, 2023-06-05 | Apple | rewrite |
| a11y.md 대비, 글자 확대, 모션 | App Store Connect 도움말: Sufficient Contrast, Larger Text, Reduced Motion evaluation criteria | <https://developer.apple.com/help/app-store-connect/manage-app-accessibility/sufficient-contrast-evaluation-criteria> (나머지는 `larger-text-`, `reduced-motion-`으로 시작) | 갱신일 미표시 | Apple | rewrite |
| a11y.md 터치, 대비 | Android Make apps more accessible | <https://developer.android.com/guide/topics/ui/accessibility/apps> | 2026-12-09 | Android | rewrite |
| a11y.md 터치(최소 글자) | Android Design, Accessibility | <https://developer.android.com/design/ui/mobile/guides/foundations/accessibility> | 2026-11-30 | Android | rewrite |
| a11y.md 대비, 터치 | Android Core app quality 「Accessibility」 | <https://developer.android.com/docs/quality-guidelines/core-app-quality> | 2026-12-02 | Android | rewrite |
| a11y.md Android 표면 | Android Test your app's accessibility | <https://developer.android.com/guide/topics/ui/accessibility/testing> | 2026-10-23 | Android | rewrite |
| a11y.md 폼 오류, 상태 알림 | Compose Semantics 「Error components」, live region 절 | <https://developer.android.com/develop/ui/compose/accessibility/semantics> | 2026-12-09 | Android | rewrite |
| a11y.md 폼 오류 | AccessibilityNodeInfo `setError`, `setContentInvalid` | <https://developer.android.com/reference/android/view/accessibility/AccessibilityNodeInfo> | 2026-12-04 | Android | rewrite |
| a11y.md 글자 확대 | Android 14 Features 「Non-linear font scaling to 200%」 | <https://developer.android.com/about/versions/14/features> | 2026-12-04 | Android | rewrite |
| a11y.md 대비, 터치, 확대 | Android Accessibility Help: Color contrast, Touch target size, Text scaling | <https://support.google.com/accessibility/android/answer/7158390> , <https://support.google.com/accessibility/android/answer/7101858> , <https://support.google.com/accessibility/android/answer/12159181> | 갱신일 미표시 | Google 약관 | rewrite |
| a11y.md 모션 | Android 도움말 「Remove animations」 | <https://support.google.com/accessibility/android/answer/11183305> | 갱신일 미표시 | Google 약관 | rewrite |
| a11y.md 대비(투명도·대비 설정) | Apple HIG Materials 「Liquid Glass」(투명도 줄이기·대비 높이기 설정에 따라 재질의 표현이 달라질 수 있음). 대비 높이기의 조건은 위 HIG Accessibility 행 | <https://developer.apple.com/design/human-interface-guidelines/materials> | 변경 기록 2025-09-09 | Apple | rewrite |
| a11y.md 대비(웹 설정) | MDN `prefers-reduced-transparency`, `prefers-contrast` | <https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-transparency> , <https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-contrast> | 2026-12-18 조회 | MDN(CC BY-SA 2.5) | rewrite |

## 문구와 일반 UX

| 파일·절 | 출처 | URL | 판본·갱신일 | 이용 조건 | 처리 |
|---|---|---|---|---|---|
| copy.md 조사, 수량 | 국립국어원 한글 맞춤법 제41·43항과 해설 | <https://korean.go.kr/kornorms/regltn/regltnView.do> | 고시 제2017-12호, 2017-03-28 시행 | 열어 본 화면에 이용 조건 표시를 찾지 못함 | rewrite |
| copy.md 조사, 수량 | 「한글 맞춤법·표준어 규정 해설」 제41항(PDF 101쪽), 제43항(103~105쪽) | <https://www.korean.go.kr/attachFile/%ED%95%9C%EA%B8%80%EB%A7%9E%EC%B6%A4%EB%B2%95%20%ED%91%9C%EC%A4%80%EC%96%B4%EA%B7%9C%EC%A0%95%20%ED%95%B4%EC%84%A4.pdf> | 2018-12-21 발행 | 추출한 글자에서 찾지 못함 | rewrite |
| copy.md 조사, 수량(판본) | 국가법령정보센터 한글 맞춤법 | <https://www.law.go.kr/행정규칙/한글맞춤법> | 현행 2017-03-28 | 확인 안 함 | rewrite |
| copy.md 조사, 수량(판본) | 어문 규범 항별 연혁, 시행일순 첫 화면 | <https://korean.go.kr/kornorms/history/historyList.do> | 최신 항목 2017-03-28 | 위와 같음 | rewrite |
| copy.md 완전한 메시지 | ICU Formatting Messages 「Overview」·「Complex Argument Types」·「Quoting/Escaping」 | <https://unicode-org.github.io/icu/userguide/format_parse/messages/> | 갱신일 표시 없음 | Unicode | rewrite |
| copy.md 수량 | CLDR 49 Language Plural Rules, ko | <https://www.unicode.org/cldr/charts/49/supplemental/language_plural_rules.html#ko> | CLDR 49, 2026-10-22 | Unicode | rewrite |
| copy.md 통화 | CLDR 49 지역·통화 자료, KRW | <https://www.unicode.org/cldr/charts/49/supplemental/detailed_territory_currency_information.html> | CLDR 49 | Unicode | rewrite |
| copy.md 숫자·통화 | CLDR Number and currency patterns 「Types of Number Patterns」 | <https://cldr.unicode.org/translation/number-currency-formats/number-and-currency-patterns> | 갱신일 표시 없음 | Unicode | rewrite |
| copy.md 퍼센트 | UTS #35 Part 3 숫자 기호·패턴 문자 | <https://www.unicode.org/reports/tr35/tr35-numbers.html> | 조회 때의 최신판 | Unicode | rewrite |
| copy.md 퍼센트 | ICU Number Skeletons 「Examples」·「Unit」 | <https://unicode-org.github.io/icu/userguide/format_parse/numbers/skeletons.html> | 갱신일 표시 없음 | Unicode | rewrite |
| copy.md 날짜와 시간대 | UTS #35 Part 4 「Using Time Zone Names」 | <https://www.unicode.org/reports/tr35/tr35-79/tr35-dates.html> | CLDR 49, 2026-10-21 | Unicode | rewrite |
| copy.md 날짜와 시간대 | CLDR Date/Time Patterns | <https://cldr.unicode.org/translation/date-time/date-time-patterns> | 갱신일 표시 없음 | Unicode | rewrite |
| copy.md 날짜와 시간대 | W3C Working with Time and Timezones §3.4.1·§3.4.3 | <https://www.w3.org/TR/timezone/> | Group Note Draft, 2026-11-20 | W3C Document License | rewrite |
| copy.md 길이와 문자 경계 | UAX #29 §3, GB6~8·GB11 | <https://www.unicode.org/reports/tr29/tr29-49.html> | rev. 49, 2026-09-01 | Unicode | rewrite |
| copy.md 라벨·톤·오류·빈 상태 | Apple HIG Writing 「Getting started」·「Best practices」 | <https://developer.apple.com/design/human-interface-guidelines/writing> | 2025-12-16 | Apple | rewrite |
| copy.md 적용 범위·라벨·톤, ux-principles.md 자명성 | GOV.UK Writing for user interfaces | <https://www.gov.uk/service-manual/design/writing-for-user-interfaces> | 2018-04-16 | OGL v3.0 | rewrite |
| copy.md 적용 범위(대시) | GOV.UK 스타일 안내 A to Z, 날짜·시간 범위 | <https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/> | 확인 안 함 | 확인 안 함 | rewrite |
| copy.md 오류, states.md 입력 보존, review 「문제 찾기」 | GOV.UK Error message | <https://design-system.service.gov.uk/components/error-message/> | 갱신일 표시 없음 | OGL v3.0 | rewrite |
| copy.md 존대와 톤 | 토스 에러 메시지 시스템 글 | <https://toss.tech/article/introducing-toss-error-message-system> | 날짜 확인 안 함 | 확인 안 함 | structure |
| copy.md 방어적 표현, anti-slop.md 기만적 패턴 | NN/G Deceptive Patterns | <https://www.nngroup.com/articles/deceptive-patterns/> | 2023-12-01 | NN/G | quote(예문), rewrite |
| anti-slop.md 기만적 패턴 | Deceptive Patterns 「Types」 | <https://www.deceptive.design/types> | 표시 없음(©2026) | 출처 표시 요구 | rewrite |
| ux-principles.md 관행, states.md 피드백, review 「문제 찾기」 | NN/G 10 Usability Heuristics #1~#10 | <https://www.nngroup.com/articles/ten-usability-heuristics/> | 2024-01-30 검토 | NN/G | rewrite |
| ux-principles.md 훑어 읽기 | NN/G First 2 Words | <https://www.nngroup.com/articles/first-2-words-a-signal-for-scanning/> | 2009-04-06 | NN/G | rewrite |
| ux-principles.md 인지 부담 | Miller 1956 | <https://psychclassics.yorku.ca/Miller/> | 1956 | 확인 안 함 | rewrite |
| ux-principles.md 인지 부담 | Chernev 외 2015, 중재 요인 절·「Discussion」 | <https://chernev.com/wp-content/uploads/2017/02/ChoiceOverload_JCP_2015.pdf> | JCP 25(2) | © 2014 Society for Consumer Psychology | rewrite |
| ux-principles.md 인지 부담 | NN/G Progressive Disclosure 「Usability Criteria」 | <https://www.nngroup.com/articles/progressive-disclosure/> | 2006-12-03 | NN/G | rewrite |
| ux-principles.md 그룹화 | W3C Page Structure | <https://www.w3.org/WAI/WCAG2/supplemental/patterns/o2p03-page-structure/> | 2022-01 게시 | W3C/WAI | rewrite |
| ux-principles.md 그룹화 | W3C White Spacing | <https://www.w3.org/WAI/WCAG2/supplemental/patterns/o3p10-whitespace/> | 2022-01 게시 | W3C/WAI | rewrite |
| ux-principles.md 그룹화 | NN/G Proximity | <https://www.nngroup.com/articles/gestalt-proximity/> | 2020-08-02 | NN/G | rewrite |
| ux-principles.md 그룹화, 자명성 | NN/G Similarity | <https://www.nngroup.com/articles/gestalt-similarity/> | 2020-09-06 | NN/G | rewrite |
| ux-principles.md 그룹화 | NN/G Common Region | <https://www.nngroup.com/articles/common-region/> | 2020-07-12 | NN/G | rewrite |
| ux-principles.md 배치 | NN/G Fitts's Law 「Applications to UX」 | <https://www.nngroup.com/articles/fitts-law/> | 2022-07-31 | NN/G | rewrite |
| ux-principles.md 컨트롤 | APG Switch | <https://www.w3.org/WAI/ARIA/apg/patterns/switch/> | 확인 안 함 | W3C/WAI | rewrite |
| ux-principles.md 컨트롤 | APG Checkbox | <https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/> | 확인 안 함 | W3C/WAI | rewrite |
| ux-principles.md 컨트롤 | APG Tabs | <https://www.w3.org/WAI/ARIA/apg/patterns/tabs/> | 확인 안 함 | W3C/WAI | rewrite |
| ux-principles.md 컨트롤 | Apple Segmented controls | <https://developer.apple.com/design/human-interface-guidelines/segmented-controls> | 2023-06-21 | Apple | rewrite |
| ux-principles.md 컨트롤 | Apple Toggles | <https://developer.apple.com/design/human-interface-guidelines/toggles> | 2024-03-29 | Apple | rewrite |
| ux-principles.md 컨트롤 | GOV.UK Date input | <https://design-system.service.gov.uk/components/date-input/> | 갱신일 표시 없음 | OGL v3.0 | rewrite |
| flow-ia.md 닫기와 뒤로 | Android Principles of navigation | <https://developer.android.com/guide/navigation/principles> | 2026-11-06 | Android | rewrite |
| flow-ia.md 오버레이 | APG Dialog (Modal) | <https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/> | 확인 안 함 | W3C/WAI | rewrite |
| flow-ia.md 오버레이 | APG Tooltip | <https://www.w3.org/WAI/ARIA/apg/patterns/tooltip/> | 합의 전 작업 중 | W3C/WAI | rewrite |
| flow-ia.md 오버레이 | Apple Sheets | <https://developer.apple.com/design/human-interface-guidelines/sheets> | 2026-03-24 | Apple | rewrite |
| flow-ia.md 오버레이 | Apple Modality | <https://developer.apple.com/design/human-interface-guidelines/modality> | 2023-12-05 | Apple | rewrite |
| flow-ia.md 오버레이 | Apple Popovers | <https://developer.apple.com/design/human-interface-guidelines/popovers> | 확인 안 함 | Apple | rewrite |
| flow-ia.md 오버레이 | Android Bottom sheets | <https://developer.android.com/develop/ui/compose/components/bottom-sheets> | 2026-12-09 | Android | rewrite |
| flow-ia.md 오버레이 | Android Drawer | <https://developer.android.com/develop/ui/compose/components/drawer> | 2026-12-09 | Android | rewrite |
| flow-ia.md 목록 방식 | NN/G Infinite Scrolling | <https://www.nngroup.com/articles/infinite-scrolling-tips/> | 2022-09-04 | NN/G | rewrite |
| states.md 처리와 피드백 | Apple Progress indicators | <https://developer.apple.com/design/human-interface-guidelines/progress-indicators> | 2023-09-12 | Apple | rewrite |
| states.md 처리와 피드백 | NN/G Skeleton Screens 101 | <https://www.nngroup.com/articles/skeleton-screens/> | 2023-06-04, 2026-09-02 검토 | NN/G | rewrite |
| states.md 처리와 피드백 | NN/G Response Times | <https://www.nngroup.com/articles/response-times-3-important-limits/> | 1993-01-01, 2014 보충 | NN/G | rewrite |
| states.md 위험 행동 | WCAG 2.2 SC 3.3.4 | <https://www.w3.org/TR/WCAG22/#error-prevention-legal-financial-data> | 2024-12-12 | W3C Document License | rewrite |
| states.md 위험 행동 | Understanding 3.3.4 | <https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html> | 2025-09-16 | W3C/WAI | rewrite |
| states.md 위험 행동 | NN/G Confirmation Dialogs | <https://www.nngroup.com/articles/confirmation-dialog/> | 2018-02-18, 2026-08-07 검토 | NN/G | rewrite |
| craft.md 모션 | Apple Motion | <https://developer.apple.com/design/human-interface-guidelines/motion> | 2025-09-09 | Apple | rewrite |
| craft.md 햅틱 | Apple Playing haptics | <https://developer.apple.com/design/human-interface-guidelines/playing-haptics> | 2024-05-07 | Apple | rewrite |
| craft.md 데이터 | Apple Charting data | <https://developer.apple.com/design/human-interface-guidelines/charting-data> | 2022-09-23 | Apple | rewrite |
| craft.md 적응(줄바꿈) | W3C 한글 조판 요구사항 §7.1.1 | <https://www.w3.org/TR/klreq/> | Group Note Draft, 2026-03-21 | W3C Document License | rewrite |
| review 「문제 찾기」 | NN/G How to Conduct a Heuristic Evaluation | <https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/> | 2023-06-25 | NN/G | structure |
| review 「문제 찾기」 | NN/G Severity Ratings | <https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/> | 1994-11-01 | NN/G | structure |
| review 「문제 찾기」 | Apple Design principles | <https://developer.apple.com/design/human-interface-guidelines/design-principles> | 2026-06-08 | Apple | rewrite |
| review 「문제 찾기」 | GOV.UK Design Principles #3·#9 | <https://www.gov.uk/guidance/government-design-principles> | 확인 안 함 | OGL v3.0 | rewrite |
| states.md 처리와 피드백 | GOV.UK Button 「Disabled buttons」 | <https://design-system.service.gov.uk/components/button/> | 갱신일 표시 없음 | OGL v3.0 | rewrite |
| chat.md 묶음과 구별, 전송과 스크롤(사람과 시간 간격으로 묶기, 묶음에서도 보내는 중·실패 표시를 남기기) | Stream Chat React MessageList, React Native Message list UI | <https://getstream.io/chat/docs/sdk/react/components/core-components/message-list/> , <https://getstream.io/chat/docs/sdk/react-native/ui/components/message-list-ui/> | v14, v10. 2026-12-24 조회 | 확인 안 함 | rewrite |
| chat.md 시각과 읽음(메시지마다 표시하는 관행, 단체방에서는 모두 읽어야 읽음) | WhatsApp 도움말 「How to check read receipts」 | <https://faq.whatsapp.com/665923838265756/> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| chat.md 전송과 스크롤(실패한 메시지에서 다시 보내기) | Apple 지원 「If you can't send or receive messages on your iPhone or iPad」 | <https://support.apple.com/en-us/118433> | 갱신일 확인 안 함. 2026-12-24 조회 | Apple | rewrite |
| form.md 질문과 배치, 입력과 검사, 여러 단계 | GOV.UK Text input, Error message, Error summary, Button, Validation, Question pages, Check answers | <https://design-system.service.gov.uk/components/text-input/> , <https://design-system.service.gov.uk/components/error-message/> , <https://design-system.service.gov.uk/components/error-summary/> , <https://design-system.service.gov.uk/components/button/> , <https://design-system.service.gov.uk/patterns/validation/> , <https://design-system.service.gov.uk/patterns/question-pages/> , <https://design-system.service.gov.uk/patterns/check-answers/> | 갱신일 확인 안 함. 2026-12-24 조회 | OGL v3.0 | rewrite |
| form.md 라벨, 필수와 선택, 배치, 검사 시점 | NN/g Placeholders, Errors in forms, Required fields, Web form design | <https://www.nngroup.com/articles/form-design-placeholders/> , <https://www.nngroup.com/articles/errors-forms-design-guidelines/> , <https://www.nngroup.com/articles/required-fields/> , <https://www.nngroup.com/articles/web-form-design/> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| form.md 필수와 선택, 배치, 검사 시점 | Baymard Inline validation, Required and optional, Multi-column forms | <https://baymard.com/blog/inline-form-validation> , <https://baymard.com/blog/required-optional-form-fields> , <https://baymard.com/blog/avoid-multi-column-forms> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| form.md 키보드와 자동 완성, 제출, 단계 표시 | web.dev Sign-in form, Payment and address form | <https://web.dev/articles/sign-in-form-best-practices> , <https://web.dev/articles/payment-and-address-form-best-practices> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| form.md 묻는 것, 자동 완성 | Understanding 3.3.7, 1.3.5 | <https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html> , <https://www.w3.org/WAI/WCAG22/Understanding/identify-input-purpose.html> | 갱신일 확인 안 함. 2026-12-24 조회 | W3C/WAI | rewrite |
| chat.md AI 답변(AI임을 알리기, 답변을 첫 부분부터 읽기, 질문 예시) | NN/g AI chatbots | <https://www.nngroup.com/articles/ai-chatbots-design-guidelines/> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| chat.md AI 답변(기다림, 멈춤과 실패) | AI SDK Chatbot, Error handling, Stopping streams | <https://ai-sdk.dev/docs/ai-sdk-ui/chatbot> , <https://ai-sdk.dev/docs/ai-sdk-ui/error-handling> , <https://ai-sdk.dev/docs/advanced/stopping-streams> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| chat.md AI 답변(기다림, 질문 예시) | assistant-ui Thread | <https://www.assistant-ui.com/docs/ui/thread> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| account.md 요구하는 때, 생체 인증 이름, 탈퇴 | Apple HIG Managing accounts, NN/g Login walls(2014) | <https://developer.apple.com/design/human-interface-guidelines/managing-accounts> , <https://www.nngroup.com/articles/login-walls/> | 갱신일 확인 안 함. 2026-12-24 조회 | Apple, 확인 안 함 | rewrite |
| account.md 비밀번호, 로그인과 가입, 코드 확인, 재설정 | GOV.UK Password input, Passwords, Create accounts, Confirm a phone number, Confirm an email address | <https://design-system.service.gov.uk/components/password-input/> , <https://design-system.service.gov.uk/patterns/passwords/> , <https://design-system.service.gov.uk/patterns/create-accounts/> , <https://design-system.service.gov.uk/patterns/confirm-a-phone-number/> , <https://design-system.service.gov.uk/patterns/confirm-an-email-address/> | 갱신일 확인 안 함. 2026-12-24 조회 | OGL v3.0 | rewrite |
| account.md 비밀번호, 로그인과 가입, 패스키 | web.dev Sign-in form, Sign-up form, Passkey checklist | <https://web.dev/articles/sign-in-form-best-practices> , <https://web.dev/articles/sign-up-form-best-practices> , <https://web.dev/articles/passkey-checklist> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| account.md 로그인 실패, 이미 가입한 사람, 재설정 | OWASP Authentication, Forgot Password Cheat Sheet | <https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html> , <https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| account.md 비밀번호, 코드 확인 | NIST SP 800-63B-4 | <https://pages.nist.gov/800-63-4/sp800-63b/authenticators> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| account.md 순서와 크기, 제공자 지침 | Google, Apple, Facebook, 카카오의 로그인 버튼 지침 | <https://developers.google.com/identity/branding-guidelines> , <https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple> , <https://developers.facebook.com/docs/facebook-login/userexperience/> , <https://developers.kakao.com/docs/ko/kakaologin/design-guide> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| account.md 패스키 | Google Passkeys user journeys, Android Passkeys, FIDO Passkey Central | <https://developers.google.com/identity/passkeys/ux/user-journeys> , <https://developer.android.com/design/ui/mobile/guides/patterns/passkeys> , <https://www.passkeycentral.org/design-guidelines/> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| account.md 동의 항목, 확인을 요청할 것 | 개인정보보호위원회 「개인정보 처리 통합 안내서」(2025.7. 사본으로 읽음) | <https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS217&mCode=G010030000&nttId=11352> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| account.md 전체 동의, 순서와 크기 | 방송통신위원회 안내서(2014), KRDS 동의·로그인 | <https://www.kmcc.go.kr/download.do?fileSeq=40076> , <https://www.krds.go.kr/html/site/global/global_03.html> , <https://www.krds.go.kr/html/site/service/service_03_04.html> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| account.md 광고 수신 | KISA 「불법스팸 방지 안내서」(2025.12) | <https://t1.kakaocdn.net/rocket/user-guide/latest-kisa-guide-1.pdf> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| account.md 탈퇴 | Google Play 계정 삭제 요건, App Review Guidelines 5.1.1 | <https://support.google.com/googleplay/android-developer/answer/13327111> , <https://developer.apple.com/app-store/review/guidelines/> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| purchase.md 한국 법령(총금액, 결제 전 확인, 유료 전환, 해지, 청약철회) | 전자상거래법, 시행령, 시행규칙, 전자상거래 소비자보호지침 | <https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=282793> , <https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=292285> , <https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=292707> , <https://www.law.go.kr/LSW/admRulInfoP.do?admRulSeq=2100000265912> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| purchase.md 사전 선택, 할인가, 해지 | 공정거래위원회 다크패턴 통합 가이드라인(2026-10-06) | <https://www.ftc.go.kr/www/selectBbsNttView.do?key=12&bordCd=3&nttSn=48089> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| purchase.md 실패와 취소, 입금 대기, 사전 선택, 환불 | 토스페이먼츠 결제창, 위젯, API, 결제 취소 문서 | <https://docs.tosspayments.com/guides/v2/payment-window/integration> , <https://docs.tosspayments.com/guides/v2/payment-widget/integration> , <https://docs.tosspayments.com/reference> , <https://docs.tosspayments.com/guides/v2/cancel-payment> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| purchase.md 비회원, 카드 정보, 버튼 문구 | web.dev Payment and address form, GOV.UK Payment card details | <https://web.dev/articles/payment-and-address-form-best-practices> , <https://design-system.service.gov.uk/patterns/payment-card-details/> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함(GOV.UK는 OGL v3.0) | rewrite |
| purchase.md 완료 화면 | GOV.UK Confirmation pages | <https://design-system.service.gov.uk/patterns/confirmation-pages/> | 갱신일 확인 안 함. 2026-12-24 조회 | OGL v3.0 | rewrite |
| purchase.md 비회원, 장바구니, 쿠폰, 청구지 | Baymard Checkout UX, Checkout form fields | <https://baymard.com/blog/current-state-of-checkout-ux> , <https://baymard.com/blog/checkout-flow-average-form-fields> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| purchase.md 거절된 결제 | Stripe Card declines | <https://docs.stripe.com/declines/card.md> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| purchase.md 간편결제 버튼 | Apple HIG Apple Pay, Google Pay brand and UX guidelines | <https://developer.apple.com/design/human-interface-guidelines/apple-pay> , <https://developers.google.com/pay/api/web/guides/brand-guidelines> , <https://developers.google.com/pay/api/web/guides/ux-best-practices> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| purchase.md 구독, 앱 스토어 환불 | Apple Auto-renewable subscriptions, Apple HIG In-app purchase, Google Play Subscriptions policy, Play Billing subscriptions | <https://developer.apple.com/app-store/subscriptions/> , <https://developer.apple.com/design/human-interface-guidelines/apple-in-app-purchase.md> , <https://support.google.com/googleplay/android-developer/answer/9900533> , <https://developer.android.com/google/play/billing/subscriptions> , <https://developer.android.com/google/play/billing/lifecycle/subscriptions> , <https://developer.android.com/google/play/billing/integrate> , <https://developer.apple.com/app-store/review/guidelines/> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| list.md 이어서 보는 방식, 돌아오기 | Smashing Magazine의 Baymard 연구(2016), NN/g Infinite scrolling, GOV.UK Pagination, KRDS 페이지네이션, 오늘의집 개발 글(2020) | <https://www.smashingmagazine.com/2016/03/pagination-infinite-scrolling-load-more-buttons/> , <https://www.nngroup.com/articles/infinite-scrolling-tips/> , <https://design-system.service.gov.uk/components/pagination/> , <https://www.krds.go.kr/html/site/component/component_03_06.html> , <https://www.bucketplace.com/post/2020-09-10-%EC%98%A4%EB%8A%98%EC%9D%98%EC%A7%91-%EB%82%B4-%EB%AC%B4%ED%95%9C%EC%8A%A4%ED%81%AC%EB%A1%A4-%EA%B0%9C%EB%B0%9C%EA%B8%B0/> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함(GOV.UK는 OGL v3.0) | rewrite |
| list.md 검색칸, 찾는 때, 제안, 최근 검색어 | Apple HIG Searching, Search fields, Baymard Autocomplete, KRDS 검색, 삼성서비스 안내 | <https://developer.apple.com/design/human-interface-guidelines/searching> , <https://developer.apple.com/design/human-interface-guidelines/search-fields> , <https://baymard.com/blog/autocomplete-design> , <https://www.krds.go.kr/html/site/service/service_02_01.html> , <https://www.krds.go.kr/html/site/service/service_02_03.html> , <https://www.samsungsvc.co.kr/solution/36591> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| list.md 한글 조합 중 Enter | Chrome IME-safe Enter submit | <https://developer.chrome.com/docs/modern-web-guidance/guides/forms/ime-safe-enter-submit?hl=ko> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| list.md 고쳐서 찾기 | 네이버 검색 보도(2026-02-21) | <https://news.tf.co.kr/read/economy/2294497.htm> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| list.md 결과가 없을 때 | NN/g No results, Carbon Empty states, KRDS 검색 결과 | <https://www.nngroup.com/articles/search-no-results-serp/> , <https://carbondesignsystem.com/patterns/empty-states-pattern/> , <https://www.krds.go.kr/html/site/service/service_02_04.html> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| list.md 필터와 정렬 | NN/g Applying filters, Baymard Applied filters, Carbon Filtering, KRDS 필터링·정렬, 영국 법무부 Filter a list, 요즘IT(2021) | <https://www.nngroup.com/articles/applying-filters/> , <https://baymard.com/blog/how-to-design-applied-filters> , <https://carbondesignsystem.com/patterns/filtering/> , <https://www.krds.go.kr/html/site/global/global_10.html> , <https://www.krds.go.kr/html/site/service/service_02_05.html> , <https://design-patterns.service.justice.gov.uk/patterns/filter-a-list/> , <https://yozm.wishket.com/magazine/detail/655> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| list.md 표와 여러 개 고르기 | NN/g Data tables, Carbon Data table, KRDS 표 | <https://www.nngroup.com/articles/data-tables/> , <https://carbondesignsystem.com/components/data-table/usage/> , <https://www.krds.go.kr/html/site/component/component_04_11.html> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| list.md 광고, 품절 | 공정거래위원회 의결(2022-11-16), 다크패턴 통합 가이드라인(2026-10-06) | <https://www.law.go.kr/LSW/ftcInfoP.do?ftcSeq=15435> , <https://www.korea.kr/briefing/pressReleaseView.do?newsId=156784349> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| settings.md 설정 화면 | Apple HIG Settings, Toggles, Android Settings, NN/g Toggle switch(2018), KRDS 토글, 모바일 설정 | <https://developer.apple.com/design/human-interface-guidelines/settings> , <https://developer.apple.com/design/human-interface-guidelines/toggles> , <https://developer.android.com/design/ui/mobile/guides/patterns/settings> , <https://www.nngroup.com/articles/toggle-switch-guidelines/> , <https://www.krds.go.kr/html/site/component/component_06_07.html> , <https://www.krds.go.kr/html/site/global/global_13.html> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| settings.md 알림 권한 | Apple HIG Privacy, Android 알림 권한, 권한 요청, web.dev Push permission UX, NN/g Permission requests(2019) | <https://developer.apple.com/design/human-interface-guidelines/privacy> , <https://developer.android.com/develop/ui/views/notifications/notification-permission> , <https://developer.android.com/training/permissions/requesting> , <https://web.dev/articles/push-notifications-permissions-ux> , <https://www.nngroup.com/articles/permission-requests/> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| settings.md 알림 설정 | Apple HIG Managing notifications, Android 알림 채널, 당근 도움말 | <https://developer.apple.com/design/human-interface-guidelines/managing-notifications> , <https://developer.android.com/develop/ui/views/notifications/channels> , <https://www.daangn.com/wv/faqs/19> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| settings.md 보내는 알림 | Apple HIG Notifications, Android Notifications, NN/g Push notification(2018) | <https://developer.apple.com/design/human-interface-guidelines/notifications> , <https://developer.android.com/design/ui/mobile/guides/home-screen/notifications> , <https://www.nngroup.com/articles/push-notification/> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| settings.md 한국 법령, 광고 알림 | 정보통신망법, 시행령, KISA 불법스팸 방지 안내서 8차(2026-11), 앱 접근권한 안내서(2025-12) | <https://www.law.go.kr/법령/정보통신망이용촉진및정보보호등에관한법률> , <https://www.law.go.kr/법령/정보통신망이용촉진및정보보호등에관한법률시행령> , <https://www.kisa.or.kr/2060301/form?postSeq=19> , <https://www.kmcc.go.kr/download.do?fileSeq=62420> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |
| settings.md 스토어 규칙 | App Review Guidelines 4.5.4, 5.1.1 | <https://developer.apple.com/app-store/review/guidelines/> | 갱신일 확인 안 함. 2026-12-24 조회 | 확인 안 함 | rewrite |

## 표면, 토큰, DS 운영

| 파일·절 | 출처 | URL | 판본·갱신일 | 이용 조건 | 처리 |
|---|---|---|---|---|---|
| surfaces.md 스택별 일반 안내 | React Native: Platform-Specific Code, View Style Props, Text Style Props, Switch | <https://reactnative.dev/docs/platform-specific-code> , <https://reactnative.dev/docs/view-style-props> , <https://reactnative.dev/docs/text-style-props> , <https://reactnative.dev/docs/switch> | 2026-12-09 | 확인 안 함 | rewrite |
| surfaces.md 스택별 일반 안내 | Android: Preview your UI | <https://developer.android.com/develop/ui/compose/tooling/previews> | 2026-12-09 | Android | rewrite |
| surfaces.md 스택별 일반 안내 | Apple: Previews in the canvas, Running your app on simulated or physical devices, Device Hub | <https://developer.apple.com/documentation/xcode/interacting-with-previews-in-the-canvas> , <https://developer.apple.com/documentation/xcode/running-your-app-on-simulated-or-physical-devices> , <https://developer.apple.com/documentation/xcode/device-hub> | 표시 없음 | Apple | rewrite |
| surfaces.md sandbox | Expo: Router notation, Core concepts, Protected routes, Tree shaking | <https://docs.expo.dev/router/basics/notation/> , <https://docs.expo.dev/router/basics/core-concepts/> , <https://docs.expo.dev/router/advanced/protected/> , <https://docs.expo.dev/guides/tree-shaking/> | 2026-02-26, 2026-07-28, 2026-12-11, 2026-10-01 | 확인 안 함 | rewrite |
| surfaces.md sandbox | Android: Configure build variants | <https://developer.android.com/build/build-variants> | 2026-12-04 | Android | rewrite |
| surfaces.md 증거 사다리 | axe-core README | <https://github.com/dequelabs/axe-core> | 기본 브랜치 | MPL-2.0(실행하는 제품이 관리) | external-tool |
| surfaces.md 증거 사다리 | Apple: Performing accessibility audits for your app | <https://developer.apple.com/documentation/accessibility/performing-accessibility-audits-for-your-app> | 표시 없음(iOS 17 이상 API) | Apple | external-tool |
| surfaces.md 증거 사다리 | Android: Test your Compose accessibility | <https://developer.android.com/develop/ui/compose/accessibility/testing> | 2026-12-09(Compose 1.8.0부터) | Android | external-tool |
| surfaces.md 캡처 매트릭스 | App Store Connect: Screenshot specifications. 390×844는 1170×2532픽셀을 3배율로 나눈 값 | <https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/> | 표시 없음 | Apple | rewrite |
| tokens.md 토큰 층과 기존 구조 | Material 3: Design tokens | <https://m3.material.io/foundations/design-tokens/overview> | 표시 없음 | Apache-2.0 또는 CC BY 4.0 | rewrite |
| tokens.md 토큰 층과 기존 구조 | Design Tokens Format Module 2025.10, Alias | <https://www.designtokens.org/tr/2025.10/format/> | 2025-10-28 | W3C Community Final Specification Agreement | rewrite |
| base-ds.md 기반 DS 선택 | Apple HIG: Designing for iOS | <https://developer.apple.com/design/human-interface-guidelines/designing-for-ios> | 표시 없음 | Apple | rewrite |
| base-ds.md 기반 DS 선택 | Android: Material Components | <https://developer.android.com/design/ui/mobile/guides/components/material-overview> | 2023-12-20 | Android | rewrite |
| ds-governance.md 플랫폼별 운영 | Android: System bars, Predictive back | <https://developer.android.com/design/ui/mobile/guides/foundations/system-bars> , <https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture> | 2026-12-09, 2026-12-04 | Android | rewrite |
| ds-governance.md 수명과 버전 | Semantic Versioning. 값 조정을 PATCH로 보는 대응은 이 스킬의 결정 | <https://semver.org/> | 2.0.0 | 확인 안 함 | rewrite |
| ds-governance.md 준수 검사 수단 | eslint-plugin-react-native `no-color-literals`(ESLint 9까지) | <https://github.com/Intellicode/eslint-plugin-react-native/blob/master/docs/rules/no-color-literals.md> | 5.0.0, 2024-12-30 | MIT | external-tool |
| ds-governance.md 준수 검사 수단 | eslint-plugin-tailwindcss `no-arbitrary-value`(Tailwind 4, ESLint 9·10) | <https://github.com/francoismassart/eslint-plugin-tailwindcss/blob/v4/docs/rules/no-arbitrary-value.md> | 4.4.0 | MIT | external-tool |
| ds-governance.md 준수 검사 수단 | ESLint `no-restricted-syntax` | <https://github.com/eslint/eslint/blob/main/docs/src/rules/no-restricted-syntax.md> | 10.17.0 | MIT | external-tool |

## 실행 중에 여는 외부 자료

본문에는 들어가는 URL만 적고 확인한 커밋과 조건은 여기에 둔다. 처리는 모두 `external-tool`이다. 라이선스는 저장소 파일에 적힌 것이며, 그 안의 브랜드·서체·화면 이미지의 권리까지 뜻하지 않는다.

### `direction.md`

| 자료 | URL | 확인한 커밋 | 이용 조건 |
|---|---|---|---|
| Hallmark | <https://github.com/Nutlope/hallmark/blob/main/skills/hallmark/references/themes/index.json> | `04977e15f3dfd6ee4b74c887dac3eb52665d6c92` | MIT |
| huashu-design, 모바일 방향 | <https://github.com/alchaincyf/huashu-design/blob/master/references/design-styles.md> | `43dc901889c24750a5661fd8defdd98695c57155` | MIT |
| huashu-design, 인앱 표현 | <https://github.com/alchaincyf/huashu-design/blob/master/references/app-paradigms.md> | 위와 같음 | MIT |
| Meliwat | <https://github.com/Meliwat/awesome-ios-design-md/tree/main/design-md> | `5d3aeca239caef3ea4080034eb22ab87cc77fa24` | MIT. 브랜드와 전용 서체는 각 소유자의 것이라고 README가 밝힘 |
| ui-craft | <https://github.com/Achref23illi/ui-craft/blob/master/refs/INDEX.md> | `ecee767b007189d5d2866f4d4cebb2fb0d6df6bf` | MIT는 글·스크립트·자체 이미지에만 적용. 앱 화면 캡처는 각 회사 소유이고 학습·참고용이라고 README가 밝힘 |
| Best-Flutter | <https://github.com/mitesh77/Best-Flutter-UI-Templates/tree/master/best_flutter_ui_templates/lib> | `c85450cb4367742e879ebfae6cda2b7b4da1c3cd` | MIT 문구를 고쳐 쓴 것. 판매 목적이 아니라는 문장이 붙어 있어 표준 MIT로 적지 않음 |
| Now in Android | <https://github.com/android/nowinandroid/blob/main/app-nia-catalog/src/main/kotlin/com/google/samples/apps/niacatalog/ui/Catalog.kt> | `2982e63cb691ad49cd009aab43dc206fee6699c2` | Apache-2.0 |
| Wonderous | <https://github.com/gskinnerTeam/flutter-wonderous-app/tree/main/lib/ui> | `30ccc36a276223ebbb85dbb290d6ff2facf001ed` | MIT |
| TASTE | <https://github.com/Leonxlnx/taste-skill/blob/12af471f627f866411b4bd785b19646d3672784c/skills/taste-skill/library/app.json> | 읽을 커밋 `12af471f627f866411b4bd785b19646d3672784c`. 최신은 `952435f63acece7d2fcb4b4d3c1786c1c43603e0` | MIT(두 커밋 모두) |
| K-style | <https://github.com/vmc-inner-circle/k-style-ui-ux/tree/main/plugins/k-style-ui-ux/core/foundation/palettes> | `fbfff1126d85de9dd535c6bf76f25bc66b105203` | MIT |
| UI UX Pro Max | <https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/src/ui-ux-pro-max/data/typography.csv> | `dc798091282c826f85948d65968ac75492e62b9d` | MIT |
| Impeccable | <https://github.com/pbakaus/impeccable/blob/main/crates/context/src/palette_data.rs> | `f62fb69834780a3794a15656a1121ed51e915c05` | Apache-2.0, `NOTICE.md` 있음 |
| MotionSites | <https://github.com/Motionsites-AI/claude-skill/blob/main/plugins/motionsites-web-builder/skills/motionsites-web-builder/references/techniques/INDEX.md> | `a57e6d245ec4982fd804db5ac38711569bdfd094` | 지침·참조·스크립트는 MIT. `examples`와 `media`는 저작권이 따로 있고 재판매·재배포 금지 |
| XIAS | <https://github.com/plugin87/ux-ui-agent-skills/blob/main/design-systems/library.json> | `d0ee2fa38edea5eba0b3d3a4a43f6b7e9ab923a6` | MIT |
| awesome-design-md | <https://github.com/VoltAgent/awesome-design-md/tree/main/design-md> | `f263c872e7ca1d41581cfee762df0017ce9018cc` | MIT. 사이트의 시각 정체성은 소유를 주장하지 않는다고 README가 밝힘 |

### `base-ds.md`

| 자료 | URL | 확인한 커밋 | 이용 조건 |
|---|---|---|---|
| SEED | <https://seed-design.io/llms.txt> | `c9df82e6994ad92a52897045b573747441d3908a` | Apache-2.0(저장소) |
| Montage | <https://montage.wanted.co.kr/docs/getting-started> | web `c18d874f07bd81ac148d9d97da18c8ae559a5061`, ios `f08e75a90c5e0df1db91615a4eb179cde8ed89eb`, android `6b024989a5d5892fc5ae63b93dcce8e964d631ad` | MIT(이용 약관 2항). 로고와 브랜드 자산은 별도 지침 |
| Material Design | <https://m3.material.io/get-started> | 해당 없음 | Material 3 콘텐츠와 자원은 Apache 2.0 또는 CC BY 4.0(같은 페이지) |
| Apple HIG | <https://developer.apple.com/design/human-interface-guidelines/> | 해당 없음 | 이용 조건은 열지 않음 |
| Apple Design Resources | <https://developer.apple.com/design/resources/> | 해당 없음 | 페이지 본문에 자원별 라이선스 문구 없음. 내려받지 않아 미확인 |

## 방법을 빌린 저장소

문장은 새로 썼다(`rewrite`). 이 절의 조회일은 2026-11-30(라이선스 표시 확인)이고, 행에 조회일을 적은 경우는 그 날짜다.

| 파일·절 | 빌린 방법 | 저장소 | 라이선스 |
|---|---|---|---|
| `realize` 「표면 확인」 | 고치기 전의 행동·입력·이동 경로를 적고 고친 뒤 대조 | `Nutlope/hallmark` | MIT |
| surfaces.md 「mock 격리」, `flow` 절차 2, direction.md 「방향 원천과 기준선」 | 예시 값 한 벌, 만드는 대상의 전 과정으로 빠진 화면 찾기, 되풀이해 본 것만 관례로 | `vmc-inner-circle/k-style-ui-ux` | MIT |
| surfaces.md 「스택별 일반 안내」, craft.md 「모션·적응」, direction.md 「방향 원천과 기준선」 | 표준 컨트롤 먼저, 자주 하는 동작의 모션, 움직이는 상태로 관측, 질문을 정한 참고 앱 조사 | `Appllama/appllama-skills` | MIT |
| `review` 절차 3, `skills/poteto-mode/playbooks/ui-conformance.md` 6, tokens.md 「토큰 층과 기존 구조」 | 기준에 연결되는 지적만 필수, 실제로 쓰는 토큰만 근거로 | `ibelick/ui-skills` | MIT |
| `review` 절차 3, `skills/poteto-mode/playbooks/ui-conformance.md` 6 | 눈으로 보는 판정 뒤에 기계 검사를 합침 | `pbakaus/impeccable` | Apache-2.0 |
| copy.md 「원문 보존과 Slop 표현」 | 지우는 글자가 유일한 이름이면 접근성 이름으로 남김(WCAG 4.1.2·1.1.1) | `felipebasurto/unslop-ui` | MIT |
| states.md 「처리와 피드백」, flow-ia.md 「오버레이와 알림」 | 이유 없는 비활성 행동, modal 위 modal을 피함(GOV.UK Button, Apple Modality로 확인) | `carmahhawwari/ui-design-brain` | 표시가 엇갈려 문구를 쓰지 않음 |
| direction.md 「thesis」 | 제품 이름을 경쟁 제품으로 바꿔 보는 질문 | `Leonxlnx/taste-skill` | MIT |
| direction.md 「thesis」 | 형용사 대신 토큰 역할이나 행동으로 적기 | `Motionsites-AI/claude-skill` | 지침 MIT. 예시·미디어는 재배포 금지 |
| craft.md 「모션·적응」, a11y.md 「대비와 색 단독 의미」 | 누르는 순간의 피드백과 1:1 추적, 전환 중 다시 잡기, 들어온 길로 나가기와 연 요소 쪽에서 나타나기, 햅틱·소리의 동시성과 절제, 투명도·대비 설정 대응(2026-12-18 조회, 커밋 `82d613b20ae1ef6e8c1951232d8f8edabf784f95`, `skills/apple-design`. 스프링 수치·공식은 가져오지 않음) | `emilkowalski/skills` | MIT |
| flow-ia.md 「화면 골격」, states.md 「상태 후보」, copy.md 「행동 라벨과 용어」 | 목적 기여도로 구획 순서 정하기, 확인 화면의 입력 자리, 중복 정보·진입점, 적은 기록, 도착지를 알리는 라벨(2026-12-19 조회. 「한 곳에만」·「인라인 편집 우선」 같은 일괄 규칙은 이유나 조건으로 판단하는 기준으로 바꿈) | 사용자 제공 문서 「UX 위계 검토」(`muse-ux-skill.md`) | 원출처·라이선스 미확인 |
| ux-principles.md 「인지 부담과 선택」 | 뒤 입력의 규칙을 바꾸는 선택을 앞에, 빠져나갈 답(2026-12-20 조회, 커밋 `fbfff1126d85de9dd535c6bf76f25bc66b105203`, `core/references/principles.md` 14) | `vmc-inner-circle/k-style-ui-ux` | MIT |
| copy.md 「길이와 문자 경계」 | 숫자·금액·날짜는 자르지 않기(2026-12-20 조회, 커밋 `82d613b20ae1ef6e8c1951232d8f8edabf784f95`, `skills/break-ui`) | `emilkowalski/skills` | MIT |
| craft.md 「모션·적응」 | 값이 바뀌거나 내용이 늦게 올 때의 밀림(2026-12-20 조회, 커밋 `2c72762dbc0c87b787ee4ec3e8c9de2579e57c5a`, `skills/better-typography`·`skills/break`. 글꼴 속성은 가져오지 않음) | `jakubkrehel/skills` | MIT |
| states.md 「상태 후보」 | 세션을 확인하기 전에 로그인 화면을 보이지 않기(2026-12-20 조회, 커밋 `7682d2c38224e35366029dfac57e22d64d17f9f8`, `skills/appllama-app-design-skill`) | `Appllama/appllama-skills` | MIT |
| states.md 「상태 후보」 | 권한을 맥락에서 묻기(2026-12-20 조회, 커밋 `eb3fb3a0dccdd957c53a48a28c258cd9163d942b`, `SKILL.md`. 로그인을 늦추라는 규칙은 제품 결정으로 둠) | `dickwu/apple-design-skill` | 지침 MIT. Apple 원문은 대상이 아님 |
| direction.md 「thesis」, craft.md 「이미지·아이콘·데이터」·「웹 랜딩·브랜드 페이지」, anti-slop.md 「패턴 판정」의 전면 카드화 예와 새 행 4개, `review` 「여섯 축」의 조형과 Slop 질문, `handoff` 절차 4의 화면 에셋, copy.md 「제품 화면 문구」 | 웹 랜딩의 섹션별 할 일·첫 화면 위계·히어로와 첫 화면 높이·이미지 선택·랜딩 모션 점검·대표 이미지 인계 항목, Slop 실패 패턴, 제품 화면의 실무 문구, 리뷰 질문(2026-12-22 조회. 서체·색 개수, 모션 개수·라이브러리, 카드 없는 배치 기본, 「award-level」 같은 목표 문구, 제품 이름을 붙인 스타일 라벨, 제품 화면·네이티브의 전면 히어로 기본, 웹 마케팅·랜딩 문구 작성 기준은 가져오지 않음) | `openai/skills`의 `skills/.curated/frontend-skill`(커밋 `82d2c5b44ac234ec0f204f647562a4349d90ef43`, 2026-03-20. 상류에서는 2026-04-23 삭제) | Apache-2.0(`LICENSE.txt`) |
| chat.md | 보낸 사람별 묶음, 말풍선 색, 시각과 읽음을 줄이는 방식, 실패한 메시지 보존(2026-12-24 확인. 문구와 그림은 쓰지 않았고, 강조색·시각·읽음의 규칙은 조건을 두어 바꿈) | 사용자가 준 이미지 5장 | 원출처와 라이선스 미확인 |
| chat.md 「전송과 스크롤」 | 맨 아래를 볼 때만 따라가기, 지난 대화를 불러올 때 위치 지키기(2026-12-22 조회, 커밋 `b37b8de8`, `references/systems/shadcn/components/message-scroller.md`의 S70) | `shadcn-ui/ui` | MIT |
| chat.md 「AI 답변」의 답변 중 스크롤과 낭독 | 질문을 위에 두기, 스크롤하거나 글자를 선택하면 따라가기를 멈추기, 글자마다 낭독하지 않기(2026-12-24 확인, 커밋 `b37b8de8`, `references/systems/shadcn/docs/shadcn/message-scroller.mdx`) | `shadcn-ui/ui` | MIT |
| form.md | 칸 너비, 라벨과 placeholder, 키보드(2026-12-24 확인. `references/systems/`의 `hig/components/text-fields.md`, `hig/principles.md`, `material/components/text-fields.md`) | 패키지 안의 자료 | 아래 「시스템별 참고 자료」를 따름 |

## 시스템별 참고 자료(`references/systems/`)

기본 DS나 선택한 기반 DS의 값으로 쓰는 영문 자료다(2026-12-22 수집). EN 정본 `skills/ux-mode/references/systems/`에만 있고 KO 문서 폴더에는 없다. KO 본문의 `references/systems/` 경로는 EN 반영 뒤의 스킬 폴더 기준이다. 소유자와 이용 조건은 패키지 루트 `NOTICE.md`에 있다. 값마다 출처 ID가 붙어 있고, 확인에 쓴 근거 발췌는 이 패키지에 포함하지 않았다.

| 시스템 | 출처 | 판본 | 처리 |
|---|---|---|---|
| `hig/` | Apple Human Interface Guidelines | 웹판(전체 판본 번호 없음). 페이지별 변경 기록 날짜를 README 출처 표에 적음 | rewrite |
| `material/` | Material Design 3(m3.material.io), androidx Compose Material3, Material Color Utilities | m3 콘텐츠 export 2026-12-17, androidx `bbdbff0e`(2026-12-21), MCU `e7dd2e6b` | rewrite |
| `shadcn/` | shadcn/ui 문서와 `shadcn-ui/ui` 저장소, Base UI | `b37b8de8`(2026-12-18), `@base-ui/react` 1.6.0 | rewrite. `docs/`는 copy(MIT) |

- 갱신 시점: 라이브러리 판본이 바뀔 때, 마지막 확인에서 1년이 지났을 때, 패키지를 새로 배포하기 전.
- SEED와 Montage는 아직 넣지 않았다.

## 확인하지 못한 것

- 「UX 위계 검토」(`muse-ux-skill.md`)는 파일에 출처와 이용 조건 표시가 없다. 문장은 옮기지 않고 뜻만 다시 썼다.
- m3.material.io 콘텐츠의 이용 조건은 확인하지 못했다.
- Doherty 응답 시간 원저를 열지 못했다. 본문은 400ms를 기준으로 쓰지 않는다고만 한다.
- SwiftUI 화면을 디버그 빌드에만 넣는 방법은 공식 문서에서 해당 절을 찾지 못했다.
- Apple Design Resources의 내려받기·재배포 조건은 파일을 받지 않아 보지 못했다.
- Expo 네이티브 번들에 가드된 화면이 남는지는 문서에서 추론했고 빌드로 확인하지 않았다.
- 네이티브 폼 오류를 직접 요구하는 Apple·Android 지침은 열어 본 문서에서 찾지 못했다.
- 한글 맞춤법은 현행 고시 제2017-12호와 해설의 제41~43항만 대조했다.
- 외부 자료의 실제 앱 동작, 견본 품질, 저자가 잰 수치는 확인하지 않았다.
- chat.md의 바탕이 된 이미지 5장은 원출처와 이용 조건을 모른다. 문구와 그림은 옮기지 않고 뜻만 다시 썼다. 입력창 높이와 조합 중 Enter는 외부 출처 없이 검수에서 더한 기준이다.
- form.md와 chat.md 「AI 답변」의 자료는 모두 영문이며 한국 서비스의 관행은 조사하지 못했다. 오류 개수를 토스트로 알리기, 단계 수가 바뀔 때 단계 이름 보이기, 답변 중에 보내기만 막기, 다시 생성에 실패하면 앞의 답변 두기는 같은 방식을 권한 자료를 찾지 못했거나 찾지 않은 작업 기준이다.
- account.md: 2026년에 시행되거나 개정된 한국 개인정보 법령과 KISA 안내서 제8차(2026.11)의 원문, 네이버 로그인 버튼 지침, App Review Guidelines 4.8과 5.1.1의 전체 원문은 읽지 못했다. 2014년 안내서가 지금도 유효한지도 확인하지 못했다. 코드의 유효 시간(문자 2분, 이메일 10분), 많이 쓰는 수단은 크게·적게 쓰는 수단은 작게, 본인을 확인한 뒤 이미 가입했음을 알리기, 「나중에」를 고르면 패스키를 다시 권하지 않기는 같은 방식을 권한 자료를 찾지 못한 작업 기준이다.
- purchase.md: 카카오페이와 토스페이의 버튼 지침, 네이버페이 로고 지침의 본문은 읽지 못했다. 국내 비회원 주문, 할인 코드, 포인트 칸의 관행 자료도 찾지 못했다. Baymard와 Apple Pay HIG는 뒷부분을 요약으로만 읽었다. 결제 버튼에 금액 넣기, 결과를 모를 때 다시 결제하는 버튼을 두지 않기, 담아 둔 사이에 바뀐 가격과 품절 알리기, 결제 직전 확인창을 겹쳐 띄우지 않기, 일부 취소의 계산 보이기, 취소 접수와 환불 완료 구별하기, 무료 체험이나 첫 할인을 받을 수 없는 사람에게 그 안내를 보이지 않기는 같은 방식을 권한 자료를 찾지 못한 작업 기준이다. 별도 동의 체크박스 없이 결제 버튼만으로 한국 법의 확인 절차가 충족된다고 밝힌 공식 자료도 찾지 못했다.
- list.md: Material 3의 검색과 칩, Shopify Polaris는 열리지 않아 읽지 못했다. 최근 검색어에 관한 한국 개인정보 지침과 순위 기준을 공개할 일반 의무는 찾지 못했다. KRDS 일부와 공정위 가이드라인을 뺀 자료는 대부분 요약으로 읽었다. 모두 고르기의 범위와 고른 뒤 조건이 바뀔 때의 처리, 일부 실패 알리기, 같은 종류는 하나라도·다른 종류는 모두 맞는 항목 보이기, 결과가 없는 선택지 미리 알리기, 늦게 온 앞의 결과로 덮지 않기, 새 항목이 보던 자리를 밀지 않게 하기, 이어서 불러오지 못했을 때 보인 항목 남기기, 밀기만으로 되는 행동 두지 않기, 두 적용 방식을 섞지 않기, 품절 항목을 뒤로 보내기는 같은 방식을 권한 자료를 찾지 못했거나 찾지 않은 작업 기준이다.
- settings.md: 알림함의 읽음, 보관 기간, 배지에 관한 자료와, 기기 권한이 꺼졌을 때 국내 앱이 보이는 화면은 찾지 못했다. 알림 권한이 한국 법의 접근권한에 드는지 밝힌 해석도 찾지 못했다(안내서의 목록에만 있다). KRDS, 당근 도움말, 한국 법령과 안내서를 뺀 자료는 요약으로 읽었다. 알림함의 읽음 처리와 보관 기간 알리기, 방해 금지 시간을 새로 제안하지 않기, 기기에서 꺼졌을 때 「알림 켜기」 버튼을 두고 앱에서 고른 값 남기기, 위의 설정을 껐다 켜도 아래의 값 남기기, 대상이 지워진 알림을 알리기, 로그인한 뒤 그 화면으로 잇기는 같은 방식을 권한 자료를 찾지 못했거나 찾지 않은 작업 기준이다. 기기와 브라우저의 실제 권한 동작은 시험하지 않았다.
