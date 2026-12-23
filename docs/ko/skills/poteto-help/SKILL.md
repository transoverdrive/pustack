---
name: poteto-help
description: pustack 설정, /poteto-mode, 작업에 맞는 스킬, 플레이북, 원칙 선택을 안내한다. 질문과 함께 /poteto-help를 입력한다.
disable-model-invocation: true
---

# Poteto 도움말

본문의 상대 링크는 이 파일의 링크를 푼 실경로를 기준으로 한다.

pustack에 대한 사용자의 질문에 답하고, 사용자가 보낼 수 있는 프롬프트를 건네고, 답이 나온 파일을 연결한다. 도움말 질문에는 작업을 시작하지 않는다. 사용자가 물은 것은 방법이며, pustack 실행은 실제 토큰을 쓰므로, 프롬프트를 보내게 한다.

"use pustack to fix this bug" 같은 작업을 요구하는 메시지는 도움말 질문이 아니다. [`poteto-mode`](../poteto-mode/SKILL.md)를 읽고, 그 아래에서 작업을 수행한다.

이 파일은 질문을 답이 들어 있는 스킬과 안내서 페이지에 연결한다. 세부 사항은 그 파일들이 소유한다. 연결된 파일을 인용하기 전에 읽고, 이 지도와 그 파일이 다르면 그 파일을 신뢰한다. 여기의 링크는 설치된 패키지 안을 가리킨다. 이 패키지는 수정본이라 상류 공개 사본과 내용이 다르므로, 사용자에게는 같은 패키지 파일의 로컬 절대 경로를 준다.

## 필요한 것 파악하기

메시지와 대화에서 필요를 추론한다. "which skill reviews a PR?" 같은 명명된 상황은 바로 해당 섹션으로 간다. 필요가 여전히 불분명하면, 아래 선택지로 객관식 질문을 하나 묻고, 사용자가 고른 섹션만 답한다:

- 설정하기
- `/poteto-mode`로 작업 시작하기
- 상황에 맞는 스킬 고르기
- 잘못된 실행 고치기
- pustack을 내 것으로 만들기

답을 바꾸는 상태를 확인하고, 바꿀 때만 언급한다:

- Claude Code에서 `~/.claude/rules/pustack-models.md`가 없으면 `/setup-pustack`이 역할 값을 쓴 적이 없다는 뜻이므로, 모든 역할은 [`docs/harness/model-selection.md`](../../docs/harness/model-selection.md) 「값 선택」대로 고른다. 다른 호스트에는 이 파일이 없다.
- 프로젝트에 `verify-*` 스킬이나 다른 앱 하네스(harness)가 없으면 에이전트가 앱을 모는 스크립트 방식이 없다는 뜻이다. 변경이 동작함을 증명하는 것이 문제면 `/create-verification-skill`을 언급한다.
- 프로젝트에 형식 검증(formal verification) 스킬이 없으면 테스트가 닿는 범위를 넘어서는 속성은 검사되지 않는다는 뜻이다. 경쟁, 불변식, 테스트가 좀처럼 건드리지 않는 다른 경우가 문제면 `/create-formal-verification-skill`을 언급한다. 그런 스킬이 있고, 그것이 다루는 코드가 마지막으로 동기화된 것으로 기록된 커밋 이후에 바뀌었으면, 질문이 그 코드에 닿을 때 `/maintain-formal-verification-skill`을 언급한다.

모델 규칙이 없고 그것이 중요하면, 각 역할의 모델과 추론 예산을 지금 고를지 사용자에게 묻는다. 사용자가 새로 왔거나, 질문이 설정이나 비용에 대한 것이거나, 답이 어떤 모델이 도는지에 달렸을 때 중요하다. 한 대화에 최대 한 번만 묻는다. 필요도 함께 불분명하면 두 질문을 함께 묻는다. 선택지는 두 가지다:

- 지금: `/setup-pustack`이라고 입력하라고 하고, 질문에도 답한다.
- 나중에: 질문에 답하고, `/setup-pustack`을 실행하기 전까지 모든 역할은 「값 선택」대로 고른다는 한 줄을 덧붙인다.

## 설정하기

1. [활용 가이드 「설치·setup·첫 진입」](../../docs/harness/user-guide.md)대로 현재 호스트에 이 패키지를 연결한다.
2. [`/setup-pustack`](../setup-pustack/SKILL.md)을 실행한다. 프로젝트 AGENTS.md를 준비하고, 추론 예산을 묻고, 각 역할에 모델을 대응시킨다. 세부 흐름은 [안내서 1쪽](../../docs/guide/01-setup.md)이 다룬다. 그다음 프로젝트에 이미 스킬이 있는 경우가 아니면, 검증 스킬과 형식 검증 스킬을 생성하겠다고 각각 한 번씩 제안한다.
3. `/poteto-mode`, 목표, 통과나 실패로 판정할 수 있는 검사와 함께 실제 작업을 시작한다.

설치는 사용자가 스킬을 호출하기 전까지 아무것도 바꾸지 않는다. `/setup-pustack`, `/poteto-mode`, `/ux-mode`만이 사용자의 말에서 불러와진다. [README](../../README.md)와 [안내서 1쪽](../../docs/guide/01-setup.md)에 세부 사항이 있다. [`references/prompting.md`](references/prompting.md)대로 첫 프롬프트를 함께 다듬어 주겠다고 제안한다.

비용이 걱정되면 토큰이 어디에 쓰이는지, 어떻게 덜 쓰는지를 말한다. pustack은 서브에이전트와 검토 패널에 토큰을 더 쓴다. `/setup-pustack`을 다시 실행하고 더 작은 예산이나 더 싼 모델을 고른다. `auto`나 `inherit-parent`로 둔 역할은 대화의 모델을 상속하므로, 대화가 싼 모델로 돌 때 토큰을 아낀다. 패널 목록을 짧게 하면 서브에이전트가 줄어들며, 항목 하나당 하나씩 돈다. 엄밀함이 필요한 작업에 `/poteto-mode`를 아껴 둔다.

호스트마다 스킬 호출 구문(Claude Code `/<이름>`, Codex `$<이름>`, Hermes·Antigravity는 이름을 밝힌 요청)과 지원 기능이 다르다. [활용 가이드 「설치·setup·첫 진입」](../../docs/harness/user-guide.md)이 호스트별 차이를 다룬다.

## `/poteto-mode`로 작업 시작하기

`/poteto-mode`는 작업에 플레이북을 대응시키고, 플레이북의 단계를 할 일 목록에 복사하고, 단계에 필요할 때 다른 스킬들을 실행한다. 좋은 프롬프트는 목표와 완료 판정법을 밝힌다. 스킬을 나열하지 않는데, 손으로 쓴 순서는 플레이북이 유지할 단계를 빠뜨리거나 뒤섞는 경향이 있기 때문이다. 프롬프트 다듬기를 돕기 전에 [`references/prompting.md`](references/prompting.md)를 읽는다. [안내서 2쪽](../../docs/guide/02-poteto-mode.md)에 예시가 있다.

`/poteto-mode`로 시작한 스킬은 대화가 이어지면 희미해질 수 있다. 호스트에 모드를 유지하는 기능이 없으면 새 작업마다 `/poteto-mode`로 시작한다. 대화 중간에 "new task"라고 하면 모드가 새 플레이북에 대응한다. `/poteto-mode`는 이미 플레이북 단계가 띄우는 서브에이전트에 `poteto-agent`를 쓴다. 직접 만든 서브에이전트에 같은 스타일을 내려면 `poteto-agent`로 띄운다. 등록되지 않은 호스트에서는 일반 서브에이전트에 [`agents/poteto-agent.md`](../../agents/poteto-agent.md)를 읽게 한다.

## 스킬 고르기

기본 답은 `/poteto-mode`이며, 단계에 필요할 때 다른 스킬 대부분을 실행한다. 플레이북이 주는 것보다 더 많이, 또는 더 적게 원할 때 스킬을 직접 지명한다. 권하기 전에 스킬을 읽고, 예시 프롬프트를 하나 준다.

| 사용자가 원하는 것 | 스킬 |
|---|---|
| 사소하지 않은 작업을 엄밀하게 수행하기 | [`/poteto-mode`](../poteto-mode/SKILL.md) |
| 시작 전에 에이전트가 목표와 문제를 이해했는지 확인하기 | [`/in-your-own-words`](../in-your-own-words/SKILL.md) |
| 보내기 전에 프롬프트를 더 크게가 아니라 더 깊게 다듬기: 최상급 전문가가 덧붙일 것, 원재료와 방법, 외부 검증을 포함한다. 프롬프트를 반환하고 작업은 수행하지 않는다 | [`/sharpen`](../sharpen/SKILL.md) |
| 코드가 지금 어떻게 동작하는지, 또는 새 코드가 어디에 있어야 하는지 알기 | [`/how`](../how/SKILL.md) |
| 코드가 왜 이렇게 생겼는지, 또는 숫자가 어디서 왔는지 알기 | [`/why`](../why/SKILL.md) |
| 변경이나 서브시스템을 쉬운 말로 설명받아 이해하기 | [`/teach`](../teach/SKILL.md) |
| 주제에 대한 자신의 최근 작업을 따라잡기 | [`/recall`](../recall/SKILL.md) |
| 이 대화에서 마지막 메시지 이후 바뀐 것을 따라잡기: 쉬운 말과 작은 시각 자료로, 사용자가 답해야 할 항목을 모두 나열하고 답장만으로 결정할 수 있게 | [`/ketchup`](../ketchup/SKILL.md) |
| `/ketchup`처럼 따라잡기: 자막이 있는 짧은 슬라이드 영상으로, 대기 중인 요청은 아래 텍스트로 | [`/ketchup-video`](../ketchup-video/SKILL.md) |
| 작은 diff가 자신 밖에서 무엇을 깨뜨릴 수 있는지 알기 | [`/blast-radius`](../blast-radius/SKILL.md) |
| 함수 경계를 넘는 코드 전에 타입과 모듈 형태를 정하기 | [`/architect`](../architect/SKILL.md) |
| 하나의 브리프에 대한 여러 시도를 받아 가장 좋게 합치기 | [`/arena`](../arena/SKILL.md) |
| 슬라이스별 병렬 검사, 또는 워커 경주 실행하기 | [`/swarm`](../swarm/SKILL.md) |
| 서로 다른 모델이 diff를 검토하고 깨뜨리게 하기 | [`/interrogate`](../interrogate/SKILL.md) |
| 값싼 로컬 테스트가 있으면 테스트 우선으로 버그 고치기 | [`/tdd`](../tdd/SKILL.md) |
| `.ts`나 `.tsx` 작업에 TypeScript 규칙 적용하기 | [`/typescript-best-practices`](../typescript-best-practices/SKILL.md) |
| 쓰지 않은 리뷰어를 써서 검토 전에 주석 걷어내기 | [`/no-comments`](../no-comments/SKILL.md) |
| 커밋 전에 diff에서 AI 코드 군더더기 걷어내기 | [`/deslop`](../deslop/SKILL.md) |
| 산문에서 AI 티 걷어내기 | [`/unslop`](../unslop/SKILL.md) |
| 문서, RFC, README, PR 설명, 커밋 메시지를 표준에 맞게 쓰기 | [`/technical-writing`](../technical-writing/SKILL.md) |
| 마지막 답변을 쉬운 말로 다시 듣기 | [`/bro`](../bro/SKILL.md) |
| 에이전트에게 앱을 몰고 동작을 증명하는 스크립트 방식 주기 | [`/create-verification-skill`](../create-verification-skill/SKILL.md) |
| 검증 스킬과 기능 지도를 앱에 다시 맞추기 | [`/maintain-verification-skill`](../maintain-verification-skill/SKILL.md) |
| 테스트가 좀처럼 닿지 않는 경쟁, 불변식 등의 속성을 형식적으로 검증하기 | [`/create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md) |
| 다루는 코드가 바뀐 뒤 형식 검증을 다시 맞추고, 실패가 드리프트인지 버그인지 알기 | [`/maintain-formal-verification-skill`](../maintain-formal-verification-skill/SKILL.md) |
| PM이나 디자이너에게 사용자가 보는 것을 TLA+ 모델이 검사한 차트로 보여주기: 규칙을 깨는 각 상태까지의 최단 경로 포함 | [`/statechart`](../statechart/SKILL.md) |
| 성능 수치를 보고하거나 조치하기 전에 검증하기 | [`/benchmark-checklist`](../benchmark-checklist/SKILL.md) |
| 대규모·횡단 변경, 또는 자리를 비웠다가 검토할 변경 실행하기 | [`/figure-it-out`](../figure-it-out/SKILL.md) |
| 실행 중 결정 로그를 남기고 나중에 검토하기 | [`/show-me-your-work`](../show-me-your-work/SKILL.md) |
| 프로젝트 AGENTS.md 준비와 각 역할의 모델·추론 예산 정하기 | [`/setup-pustack`](../setup-pustack/SKILL.md) |
| 자신의 작업 습관을 개인 모드 스킬로 만들기 | [`/automate-me`](../automate-me/SKILL.md) |
| 끝난 작업이 가르친 것을 스킬 편집으로 만들기 | [`/reflect`](../reflect/SKILL.md) |
| 이 저장소에서 에이전트가 같은 실수를 반복하지 않게 하기 | [`/correct`](../correct/SKILL.md) |
| pustack 길잡이 | `/poteto-help` |

이 옆의 스킬 디렉터리가 표에 없으면 그 frontmatter를 읽고 설명대로 연결한다. `principle-*` 디렉터리는 아래 원칙에서 다룬다.

아리까리한 경우:

- `/how`는 코드가 무엇을 하는지 설명한다. `/why`는 이유를 설명한다. `/teach`는 하나 또는 둘 다를 실행하고 결과를 쉬운 말로 설명한다.
- `/arena`는 모든 워커에게 같은 브리프를 주고 가장 좋은 부분을 합친다. `/swarm`은 작업을 슬라이스로 나누거나 경주하고 보고서 하나를 반환한다.
- `/interrogate`는 diff를 검토한다. `/blast-radius`는 diff 밖의 깨짐을 찾고, 변경을 안전하게 만드는 하나의 사실을 증명한다.
- `/recall`은 최근 대화들의 문맥을 복원한다. `/ketchup`은 이 대화에서 사용자 마지막 메시지 이후만 다룬다. 특정 대화나 브랜치 하나를 이어받는 것은 Session pickup 플레이북이다.
- `/figure-it-out`은 엄밀한 실행 한 번을 설계한다. Autonomous run 플레이북은 하나의 작업을 완료 조건까지 몬다.

pustack에 없는 것:

- 반복 실행 기능과 스킬 작성은 pustack 스킬이 아니라 호스트 내장 기능이다.
- pustack에는 `/orchestrate` 스킬이 없다. 슬래시 메뉴에 `/orchestrate`가 보이면 다른 플러그인이 제공하는 것이다.

## 플레이북과 원칙

플레이북은 스킬이 아니라 `/poteto-mode` 안의 단계 목록이므로 슬래시 명령이 없다. `/poteto-mode` 안에서는 작업 설명이 하나를 고르며, 아래 문구로 하나를 직접 지명한다:

- "babysit this pr"이나 "check on pr 123"은 Babysit을 실행한다. PR을 병합 준비 상태까지 몰고 거기서 멈춘다. 병합, 반영(land), 출하(ship)를 요구하지 않으면 병합하지 않는다.
- "land the stack"은 Shipping을 실행한다.
- "take over this branch"는 Session pickup을 실행한다.
- "pause safely"는 Pause safely를 실행한다.
- "full autopilot on this queue"는 Autopilot-full을 실행한다. "autopilot, don't merge"는 Autopilot-stack을 실행한다.
- "run the eval playbook"은 Eval을 실행한다.

`/poteto-mode`가 없으면 "babysit this pr" 같은 문구가 같은 일을 하는 호스트 자체 기능을 시작할 수 있다. [`poteto-mode`](../poteto-mode/SKILL.md)의 Playbooks 섹션에 모든 플레이북이 나열되어 있다. [안내서 6쪽](../../docs/guide/06-verify-and-ship.md)은 PR 열기, 돌보기, 반영하기를 다룬다.

pustack에는 계획 스킬이 없다. 호스트의 계획 모드가 함께 동작한다. 목적·범위·수용을 정하는 일은 [Requirements 플레이북](../poteto-mode/playbooks/requirements.md)이 맡는다. 단계나 쌓인 PR들에 걸친 작업은 `/poteto-mode`에 계획을 요청하면 [Multi-phase plan 플레이북](../poteto-mode/playbooks/multi-phase-plan.md)이 실행되며, 계획을 쓰고 구현하지는 않는다. 여러 Epic을 나란히 진행할 순서와 날짜는 WBS를 요청하면 [WBS 플레이북](../poteto-mode/playbooks/wbs.md)이 맡는다. 설계 질문은 Prototype 플레이북이나 `/architect`가 코드로 먼저 매듭짓는다.

원칙은 `/poteto-mode`가 읽고 답변에 인용하는 한 규칙짜리 스킬이다. 사용자가 직접 호출하는 일은 드물다. "apply prove it works. show me the real output."처럼 이름으로 조종한다. `/principle-<name>`을 입력하면 필요할 때 하나를 불러온다. [안내서 8쪽](../../docs/guide/08-principles.md)에 목록이 있다.

## 잘못된 실행 고치기

| 증상 | 고치기 |
|---|---|
| 몇 턴 만에 모드 적용이 멈췄다 | 호스트에 모드 유지 기능이 있으면 그것으로 시작하고, 없으면 작업마다 `/poteto-mode`로 시작한다. |
| 질문이 지난 작업의 다음 단계로 취급됐다 | "new task"라고 말하거나, 그 턴에는 모드가 필요 없다고 말한다. |
| 새 모델 선택이 효력이 없었다 | 저장한 역할 값은 대화가 시작될 때 읽힌다. 새 대화를 시작한다. |
| 실행 비용이 예상보다 컸다 | 설정하기 아래의 비용 문단을 본다. |
| 스킬이 스스로 불러와지지 않았다 | `/setup-pustack`, `/poteto-mode`, `/ux-mode`만이 사용자의 말에서 불러와진다. 나머지는 사용자가 입력하거나 `/poteto-mode`나 `/ux-mode`가 실행할 때 불러와지며, 모든 스킬을 실행하지는 않는다. |
| 병렬 에이전트들이 서로 덮어썼다 | 에이전트마다 겹치지 않는 파일 범위를 주거나, 클라우드 에이전트로 실행한다. 클라우드 에이전트는 각자 자신의 머신을 쓴다. |
| 밤샘 실행은 돌았지만 끝낸 것이 없다 | 반복 실행(`/loop` 등)에는 기간이 아니라 통과나 실패로 판정할 수 있는 검사가 필요하다. [안내서 7쪽](../../docs/guide/07-overnight.md)을 본다. |
| 답변이 초록색 빌드로 성공을 주장한다 | 실제 명령, 흐름, 저장된 값, 프로필을 요구한다. 그것이 prove-it-works 원칙이다. |

표류하는 실행에는 [`references/prompting.md`](references/prompting.md)에 한 줄 조종어가 있다. [안내서 10쪽](../../docs/guide/10-recipes-and-pitfalls.md)에 더 많은 함정과 복사할 만한 조리법이 있다.

## pustack을 내 것으로 만들기

- [`/automate-me`](../automate-me/SKILL.md)는 사용자의 기록에서 개인 모드 스킬 초안을 뽑아 `/poteto-mode`와 함께 쓰게 한다.
- [`/reflect`](../reflect/SKILL.md)는 세션 뒤에 그 교훈을 사용자가 승인하는 스킬 편집으로 바꾼다.
- `/poteto-mode write a skill for <workflow>`는 작성(authoring) 플레이북을 실행한다. 평가(eval) 플레이북은 스킬 변경을 블라인드로 검사한다.
- 말썽 부리는 스킬은 잘못이 드러난 기능 작업 안에서가 아니라 그 스킬 자체의 PR에서 고친다.

[안내서 9쪽](../../docs/guide/09-make-it-yours.md)이 각각을 다룬다.

## 답변

답을 먼저 내민다. 맞는 것이 있으면 [`references/recipes.md`](references/recipes.md)에서 예시 프롬프트를 최대 하나, 코드 블록에 담아 각색하고, 그 파일의 링크를 붙인다. 사용자가 전체 지도를 요구하지 않으면 짧게 둔다.
