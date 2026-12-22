# 방향

UX 방향을 도출하고 비교하는 기준이다. 방법이지 규범이 아니며, 브랜드 가이드가 정한 축은 가이드를 따른다.

## 방향 원천과 기준선

- 팔레트·대비·리듬은 브리프의 소재, 사용 환경, 사용자에서 도출한다.
- 같은 업종·카테고리에서 흔히 쓰는 값과 추천 도구가 낸 값은 **기준선**이다. 출처(대상 제품·도구, 확인 시점)를 확인하고, 근거 없이 채택하지 않는다.
- 각 안은 기준선과 다른 점이나 같게 둔 이유를 적는다. 3안이면 1안 이상은 기준선에서 의도적으로 벗어난다. 이는 기본값이며 의무가 아니다.
- 참고 앱을 조사하면 답할 질문을 먼저 적고, 여러 앱에서 같은 과업을 처음부터 끝까지 비교한 뒤 필요한 앱만 깊이 본다. 새 패턴이 더 나오지 않으면 멈춘다. 되풀이해 본 것만 관례로 적고 따를 것·고려할 것·피할 것으로 나눈다. 매출 같은 수치는 그 화면이 옳다는 근거가 아니다.

## thesis

- 안마다 thesis를 세 부분으로 쓴다: 시각 논지(어떤 인상을 어떤 시각 수단으로 만드는가), 콘텐츠 계획(무엇을 어떤 순서·비중으로 보이는가), 상호작용 논지(조작과 전환이 어떻게 느껴져야 하는가). 형용사로 끝내지 않고 토큰 역할이나 화면의 행동으로 적는다.
- 웹 랜딩·브랜드 페이지의 콘텐츠 계획은 섹션마다 할 일 하나(설명·증명·심화·전환 가운데 하나), 주된 시각 하나, 핵심 메시지나 행동 하나를 적는다. 제품 작업 화면과 네이티브 앱의 콘텐츠 계획은 앞 줄 기준만 따른다.
- 점검 질문: thesis가 브리프의 소재·환경·사용자에서 나왔는가. 기준선과의 차이를 설명하는가. 제품 이름을 가장 가까운 경쟁 제품으로 바꾸면 말이 안 되는가(그래도 말이 되면 업종의 기본값이다). 실제 문구·데이터를 넣은 화면에서 확인할 수 있는가.

## 비교 기준

- 비교 전에 필수 제약과 절충 기준을 나누고, 현재안이 있으면 같은 기준으로 본다. arena를 쓰면 미리 정한 rubric을 다시 쓴다.
- 승자가 포기한 점을 적는다. 행동 대안을 비교하면 순서, 처리 단위, 진입점, 되돌릴 수 없는 시점의 실제 차이를 설명한다. 같은 동작의 시각 비교도 유효하다.
- 차이 증명은 비교축 선언 → 레이아웃 트리·그리드 비교 → 같은 실제 문구·데이터로 만든 적용 캡처 → 차이와 선택 이유 순서로 승인 요청에 담는다.
- 블라인드 비교는 안 이름과 의도 설명을 떼고, 작성자와 다른 새 맥락(`references/common/review.md` 「검수자에게 주는 것」)이 사용자 선택보다 먼저 한다. 결과는 승인·선택 요청에 함께 보이며 사용자 선택을 대신하지 않는다.
- 외부 원본을 참고한 안은 가져올 표현, 바꿀 표현, 기각 이유와 원본(저장소·판본·테마 이름)을 정리하고, 시안을 원본과 대조한다.
- 새 선택 도구, 가중치, 고정 후보 수를 만들지 않는다.

## 방향 탐색 입구

- **Hallmark:** 50개 테마의 [index](https://github.com/Nutlope/hallmark/blob/main/skills/hallmark/references/themes/index.json)에서 브리프·브랜드·표면에 맞는 후보만 좁힌다. 고른 테마 원문의 토큰, Type, Surfaces, Range, Controls, Motion, Voice, Do-nots, Build hint 가운데 후보를 설명하는 부분을 읽는다.
- **huashu-design(모바일):** [huashu-design 저장소](https://github.com/alchaincyf/huashu-design)의 `references/design-styles.md`의 App 12개 설명, `assets/style-specimens/sheet-app.jpg` 비교판, `assets/style-specimens/app/`의 해당 견본을 본다. 08 Command Palette는 데스크톱·키보드 성격이라 휴대폰 기본안으로 쓰지 않는다.
- 예시 이미지는 색의 균형, 서체, 표면, 위계, 시각 구성의 참고로만 본다. 페이지 구도, 히어로, 섹션 순서, 컨트롤 역할은 대상 과업과 UX 기준으로 정한다.
- 웹용 CSS·영문 폰트·모션·문구를 네이티브나 한글에 그대로 쓰지 않고 플랫폼, 로케일, 성능, 접근성, 기존 브랜드·DS에 맞게 조정한다. 재료의 규칙과 프로젝트 기준이 충돌하면 프로젝트 기준이 우선이다.
- 재료를 UX 기준이나 제품 DS로 승격하지 않는다. 원문, index, 이미지, HTML, 코드를 복제하지 않는다.
- 무작위 추첨, 다시 뽑기, 최근 사용 회피, 순환 배정을 하지 않는다. 사용 횟수나 직전 작업과의 유사성으로 후보를 빼지 않고, 업종에 테마를 기계적으로 배정하지 않는다. 매 작업 의무 사용이나 전수 읽기는 없다.
- 재료에 접근할 수 없으면 접근하지 못한 재료와 대체 방향을 반환하고 방향 도출 전체를 막지 않는다.

## 질문별 자료 조회

승인된 방향을 실현하다가 남은 구체 질문에 맞는 항목만 읽고, 방향을 새로 정하지 않는다. 「방향 탐색 입구」의 복제·승격 금지와 접근 불가 처리는 여기에도 적용한다.

| 질문 | 읽을 것과 한계 |
|---|---|
| 인앱 표현 | huashu 저장소 `references/app-paradigms.md`의 관련 메커니즘과 대응 견본. 스토어에서 본 표현이며 실제 흐름·제스처 검증이 아니다 |
| 특정 앱의 언어·메시징·밀집 쇼핑 | [Meliwat](https://github.com/Meliwat/awesome-ios-design-md/tree/main/design-md)의 해당 앱 DESIGN 문서에서 콘텐츠 위계·컴포넌트 관계·토큰 후보. 공식 DS나 실측이 아니다 |
| 실제 배치·밀도 대조 | [ui-craft](https://github.com/Achref23illi/ui-craft/blob/master/refs/INDEX.md)의 관련 화면 인덱스·앱별 노트와 원화면. 화면 날짜·버전은 자료에 없으면 모른다고 적고, 동작은 추론임을 밝힌다. 고정 수치는 가져오지 않는다 |
| 화면 구성·표현 | [Best-Flutter](https://github.com/mitesh77/Best-Flutter-UI-Templates/tree/master/best_flutter_ui_templates/lib)의 Fitness(비대칭 카드, 수치·링 지표), Hotel(사진·가격·평가, 날짜·필터), Course(목록→상세), Introduction Animation(온보딩). 기능 코드의 완결성은 별개다 |
| 상태·테마·폭별 실현 | [Now in Android](https://github.com/android/nowinandroid)의 Catalog(선택·비활성 변형), Theme(의미 역할, light/dark), adaptive navigation, 피드·offline·이미지 로딩과 실패 예시. dynamic color·dark·플랫폼 지원을 제품 의무로 바꾸지 않는다 |
| 콘텐츠 표현의 일관성 | [Wonderous](https://github.com/gskinnerTeam/flutter-wonderous-app/tree/main/lib/ui)의 사진·그림·본문·서체·전환과 공유 스타일. 여러 랜드마크는 한 방향의 변주다 |
| 밀집 웹 앱·한국 모바일 표현 | TASTE의 밀집 웹 앱 화면([app.json](https://github.com/Leonxlnx/taste-skill/blob/12af471f627f866411b4bd785b19646d3672784c/skills/taste-skill/library/app.json)과 같은 커밋의 `references/app-screens.md`. 최신 판에는 없다), [K-style](https://github.com/vmc-inner-circle/k-style-ui-ux/tree/main/plugins/k-style-ui-ux/core/foundation/palettes)의 한국 모바일 표현·팔레트와 한글 렌더 사례. 웹 관측을 네이티브 실측으로 넓히지 않는다 |
| 서체·배색 조합 | [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/src/ui-ux-pro-max/data)의 서체·배색 조합과 이유, [Impeccable](https://github.com/pbakaus/impeccable/blob/main/crates/context/src/palette_data.rs)의 배색 시드와 이유 |
| 승인된 웹 연출의 구현 | [MotionSites](https://github.com/Motionsites-AI/claude-skill/blob/main/plugins/motionsites-web-builder/skills/motionsites-web-builder/references/techniques/INDEX.md)의 해당 recipe와 매체 조건·fallback. 효과 개수나 기본 연출을 들여오지 않는다 |
| 지정 브랜드·사이트 기준선 | [XIAS](https://github.com/plugin87/ux-ui-agent-skills/blob/main/design-systems/library.json)·[awesome-design-md](https://github.com/VoltAgent/awesome-design-md/tree/main/design-md)에서 질문에 맞는 문서 하나부터. 관측·추정·권고와 표면·일자를 구별하고 중요한 판단은 원 사이트로 확인한다 |
