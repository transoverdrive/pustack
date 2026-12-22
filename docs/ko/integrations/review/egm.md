# EGM 검토 가이드

선택 기준은 `references/common/review.md` 「언제 받는가」를 따른다. 재현 가능한 코드 결함은 interrogate/testing이, UX 판정은 ux-mode와 전문 소유자가 맡는다.

## persona·standard 선택

review 「재사용과 다시 열기」에 따라 추가 검수가 필요한 범위만 대상으로 정한다.

검수 목적에 맞는 행을 고른다. 여러 목적이면 해당 행을 함께 고른다. 선택한 persona·standard와 필수 원자료만 읽는다. 요청 관점과 실제 검수자 수를 따로 적는다.

각 검수 단위의 persona 하나, standard 또는 미사용, 대상 파일·절을 정해 새 검수자에게 전달한다.

persona 파일은 `vendor/egm/agents/`, standard 파일은 `vendor/egm/resources/document_standards/`에서 읽는다.

| 검수 목적 | persona 파일 | standard 파일 |
|---|---|---|
| 전체 방향·단순성·과설계 | `zoom_out.md` | `zoom-out-standard.md` |
| 설계의 모순·절충과 대안 | `inventive_catalyst.md` | 미사용 — persona 내부 패턴 사용 |
| 문서만 읽고 이해되는지 | `comprehension.md` | 미사용 |
| 기능 명세의 설계 | `design_critic.md` | `feature-spec-standard.md` |
| 기능 명세의 구조 | `structural.md` | `feature-spec-standard.md` |
| 상세 구현 계획의 실행 가능성 | `implementation_readiness.md` | `implementation-readiness-standard.md` |
| 상세 구현 계획과 현재 코드의 정합성 | `codebase_details.md` | `implementation-readiness-standard.md` |
| 문체·간결성 — 별도 기준 지정 없음 | `style.md` | 미사용 |
| 문체에 기능 명세 기준도 명시한 경우 | `style.md` | `feature-spec-standard.md` |
| 제안의 가치·위험·비용 | 고정 persona 없음 | `heilmeier-standard.md` |
| 현재 동작을 재현할 수 있는 문서인지 | 고정 persona 없음 | `re-implementation-standard.md` |

‘미사용’은 standard 파일을 읽지 않는다. ‘고정 persona 없음’은 호출자의 persona 지정을 받은 뒤 실행한다. 조합을 추정하지 않는다.

comprehension은 대상 문서와 필수 지침만 먼저 읽게 한다. 코드·작성자 해설은 주지 않는다. 코드 대조는 별도 검수로 한다. 독해에 re-implementation standard를 적용하지 않는다.

제품·정책 선택은 결정권자, 요구·분류 변경은 requirements, 기술 결함은 architect, 계획 결함은 multi-phase-plan, 구현 결함은 작업 담당에게 반환한다.

**lite는 질문만 쓴다.** `vendor/egm/skills/egm-lite/SKILL.md`의 `4. ADVERSARIAL DIFF REVIEW` → `B. The Diff Review Rubric` 번호 1~5의 질문(문서·명세만 바뀌었을 때의 대체 질문 포함)만 목적에 맞게 고른다. 그 절 도입 문단의 LGTM 이분 판정·기존 CONTEST 자동 제외와 lite의 나머지 실행·출력·처분 규칙은 가져오지 않는다. 새 checklist 파일을 요구하지 않는다.

## 한 회차

1. 대상·범위·권한·실제 현재 원문과 C3 상태를 확인한다. 식별할 수 없으면 그 범위를 `BLOCKED`로 반환한다.
2. 선택 파일과 필수 원자료를 읽는다. URL을 열 수 없으면 승인된 로컬 원자료를 제공한다. 필수 입력이 없으면 review 「상태 어휘」로 반환한다. brief에는 선택한 persona·standard(미사용이면 그 사실), `Mode: REVIEW`, 실제 vendor 경로, 적용되는 아래 조정, review의 입력·질문·결과·상태·처분·C3·읽기 전용 원문 계약(주지 않는 것 포함)을 전달한다.
   vendor 상대 링크는 해당 파일 기준으로 풀고, EGM 루트 표기와 `${CLAUDE_PLUGIN_ROOT}`는 현재 패키지의 `vendor/egm/`에 대응시킨다.
3. 호출 전에 model-selection과 현재 하네스의 위임 schema·설정·권한을 확인한다. 등록 persona는 파일의 `name`으로 호출하고, 미등록이면 일반 새 검수자를 쓴다. 새 검수자는 선택한 persona 파일을 읽어 역할 지침으로 적용한다. standard가 선택됐으면 함께 읽고 평가 기준으로 적용한다. 실제 합성이 필요 없으면 한 단계로 위임한다.
4. 실제 최종 결과를 기다린다. 관점별 완료/`NOT RUN`과 미독 자료를 받아 review 「결과 반환」·「상태 어휘」로 넘긴다. 수리·재확인·영향 범위 새 검수자는 같은 C3 안에서 review 「지적의 처분」·「반복과 종료(C3)」를 따른다.

## 검수자에게 주는 조정

아래는 선택 persona와 실제 대상에 적용되는 행만 brief에 전달한다.

| 적용 대상 | 전달할 실행 규칙 |
|---|---|
| implementation_readiness | 관측 계약·API·소유자·오류·수치 의미·전환 결정의 미결은 지적한다. 승인 안의 helper·fixture·이름 선택 자체는 결함이 아니다 |
| 계약·정책·시험 | 정적인 정본 모순도 근거다. 제품 필수 시험과 독립 기대값을 지킨다 |
| 언어·형식·권한 | 프로젝트 언어·현재 템플릿·같은 정본·승인 범위를 따른다. 권한 없는 수정·commit·push·외부 쓰기를 하지 않는다 |
| 대안·inventive·비용 | 작고 확정된 작업에 prototype·arena·inventive 변환을 강제하지 않는다. 관측하지 않은 비용·규모 수치는 미확인으로 둔다 |
| 명시 요청된 문서화의 위임·범위 | 디렉터리·파일 개수로 위임·승인을 자동 발동하지 않는다. 개수 기준 제거를 무제한 위임·확대로 해석하지 않는다 |

## 결과 반환

공통 결과 필드와 상태는 review 「결과 반환」·「상태 어휘」를 따른다. EGM 추가분만 다음과 같이 보존한다.

- Blocker/Major는 필수, Nit은 비차단, inventive_catalyst 권고는 등급과 무관하게 비차단이다. 메인은 원래 등급을 다시 매기지 않고 이견은 CONTEST/ESCALATE로 다룬다.
- comprehension은 `What this proposes`와 `How the existing system works, per this document` 두 제목 아래 각각 2~5문장 paraphrase를 반환하며 합성에서도 보존한다.

## 하지 않는 것

- 원형 brainstorm→draft→review 총괄이나 자체 반복을 실행하지 않는다.
- persona/standard 개수로 검수자·회차를 증식하지 않는다.
- 새 SDK·고정 JSON 입력·필수 보고서 파일명을 만들지 않는다.
- `vendor/egm/` 안에 `.agents/`·`.claude/` 디렉터리를 만들지 않는다.
