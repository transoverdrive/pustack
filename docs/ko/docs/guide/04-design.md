# 코드를 작성하기 전에 설계한다

어려운 설계에 대한 한 번의 시도는 모델이 처음 떠올린 형태를 그대로 굳힌다. `/architect`는 구현 전에 타입과 경계를 확정한다. `/arena`는 같은 브리프에 대해 여러 시도를 병렬로 실행하고 가장 좋은 부분을 합친다. `/interrogate`는 다른 모델들이 결과를 깨뜨리게 한다. 설계 종합이 아니라 커버리지가 목적인 작업에서는 `/swarm`이 슬라이스를 분산 처리하거나 경쟁을 실행하고 결과를 집계한다.

가장 흔한 두 가지 설계 실수는 에이전트의 첫 설계를 그대로 받아들이는 것과, 코드로 검증된 적이 없는 계획을 다듬는 것이다. 이 페이지는 두 문제를 모두 고친다. 코드를 통해 계획한다. 프로토타입이 열린 질문에 답하고, README나 튜토리얼이 목표를 정하며, 문서화된 계획은 마지막에 나온다.

![Three robots draft competing bridge models at their own tables under /architect, /arena, and /interrogate panels, while a judge robot with a clipboard inspects skeptically.](./images/design.jpg)

## `/architect`로 형태를 확정한다

```text
/architect design the import pipeline before writing any code. i care most about how callers use it.
```

[`/architect`](../../skills/architect/SKILL.md)은 변경이 닿는 모든 시스템을 먼저 추적한다. 그런 다음 타입, 시그니처, 모듈 경계를 갖춘 두 가지 다른 형태를 스케치하고, 각 상태 조각이 소유자를 하나씩 갖고, 각 작업의 수행 방법이 하나이며, 호출자가 알아야 할 것이 가장 적은 쪽을 고른다. 크거나 논쟁적인 설계에서는 혼자 스케치하는 대신 `/arena`를 실행한다. 코드를 보기 전에 설계를 보고 싶으면 프롬프트에 그렇게 말한다.

코드가 시작되면 설계는 불변의 것이 아니다. 같은 임시방편이 계속 돌아오면 `/architect`는 땜질하는 대신 다시 설계한다.

## `/arena`로 시도를 분산한다

```text
/arena take my prompt to the arena verbatim. i want to compare their proposals with yours.
```

[`/arena`](../../skills/arena/SKILL.md)는 기저에 있는 범용 도구이다. N개의 서브에이전트가 같은 설계 또는 코드 브리프에 대해 병렬로 시도하고, 각자 자신의 디렉터리에 쓴다. 다른 모델 벤더의 읽기 전용 심판이 루브릭에 따라 모든 후보를 채점한다. 다른 벤더의 모델을 실행할 수 없으면 코디네이터가 심판을 건너뛰고 직접 베이스를 고른다. 코디네이터는 각 후보를 끝까지 읽고, 베이스를 고르고, 탈락작의 가장 좋은 아이디어를 접목하고, 결과를 검증한다.

```mermaid
flowchart LR
    A[One task] --> B[Configured panel]
    B --> C[Candidate 1]
    B --> D[Candidate 2]
    B --> E[Candidate N]
    C --> F[Cross-judge]
    D --> F
    E --> F
    F --> G[Pick a base]
    G --> H[Graft the best parts]
    H --> I[Verify]
```

패널은 [모델 선택](../harness/model-selection.md) 「패널」에 따라 프로젝트 AGENTS의 값이나 [`/setup-pustack`](../../skills/setup-pustack/SKILL.md)이 쓴 역할 값에서 오며, 작업마다 조정할 수 있다. 결정이 중요하면 후보를 더 많이, 그렇지 않으면 더 적게 요청한다:

```text
/arena this, 5 candidates. the cache key format is expensive to change later.
```

## `/swarm`으로 슬라이스와 경쟁을 커버한다

```text
/swarm check every package under packages/ against its check.sh. one worker per package. one report.
```

[`/swarm`](../../skills/swarm/SKILL.md)은 N명의 워커를 독립적인 슬라이스, 커버리지 매트릭스, 건틀릿 레인, 탐색 파티션, 선언된 경쟁 암에 분산시킨다. 각 워커는 자신의 범위와 검사를 받고, `PASS`, `ISSUES`, `BLOCKED` 중 하나로 보고한다. 부모는 워커들을 기다렸다가 누락이나 이탈을 담은 간결한 보고서 하나로 반환한다.

병렬 처리가 커버리지를 사거나 독립적인 검사를 경쟁시킬 때 사용한다. `/arena`는 모든 워커에게 같은 설계 또는 코드 브리프를 주고, 베이스를 고른 뒤 가장 좋은 부분을 접목한다. `/swarm`은 슬라이스를 커버하거나 미리 선언한 선택 규칙으로 경쟁을 실행한다. 베이스 선택과 접목 의식을 사용하지 않는다.

## `/interrogate`로 깨뜨린다

```text
/interrogate the whole branch, but skeptically. no nitpicks unless it's an actual bug or regression.
```

[`/interrogate`](../../skills/interrogate/SKILL.md)는 변경 내용과 그 의도를 설정된 모델들의 적대자에게 주고, 각자가 실제 코드에 대한 실행으로 깨뜨리게 한다. 적대자들은 서로 다른 실패를 찾아낸다. 발견 사항은 그 명령을 다시 실행했을 때 의도를 깨는 실패가 나타날 때만 살아남는다. 보고서는 검증된 모든 발견 사항을 그것을 찾아낸 적대자와 함께 나열하고, 각 적대자가 무엇을 버렸고 왜 버렸는지를 적은 뒤, 아무것도 적용하지 않는다.

「버린 것」 목록도 읽는다. 판정을 뒤집을 수 있다.

## 논쟁 대신 프로토타입을 만든다

첫 설계를 그대로 받아들이지 않는다. 몇 가지를 요청하고, 눈에 보이는 증거에서 고른다:

```text
/poteto-mode prototype a few options for the new dropdown menu. take screenshots or videos for me to compare.
```

[Prototype playbook](../../skills/poteto-mode/playbooks/prototype.md)은 스크래치 디렉터리에 일회용 스케치를 만들고, 변형들을 하나의 스위처 뒤에 두고, 각각을 구동하고, 스크린샷이나 타이밍을 캡처한다. UI뿐 아니라 동작과 알고리즘에도 쓸 수 있다. 프로토타입은 코드로 하는 계획 수립이다. 에이전트가 묻는 대신 무언가를 실행해서 스스로 열린 질문에 답하게 하며, 생각하지 못했던 선택지가 들어올 여지를 남긴다.

같은 아이디어는 실제 설계 규모로 확장된다. `/architect`를 프로토타입과 짝짓고 검토 게이트를 유지한다:

```text
/poteto-mode we need rate limiting for external webhooks. /architect it first, and answer open questions with prototypes. let me review before proceeding.
```

추상적인 계획에 적대자를 쓰지 않는다. `/interrogate`는 실행으로 입증되지 않은 발견 사항을 모두 버리므로, 뒤에 코드가 없는 계획은 깨뜨릴 거리를 거의 주지 않는다. 프로토타입이 질문을 확정하게 하고, 만들어진 것을 검토한다. 프로젝트나 [`references/common/review.md`](../../references/common/review.md) 「언제 받는가」가 계획 검수를 요구하면 그것을 따른다.

## 공유 코드는 README를 먼저 쓴다

다른 코드가 사용할 패키지나 API에서는 사용자가 읽을 문서부터 시작한다:

```text
/poteto-mode write a tutorial for how i would use the new config package first. then /teach me why it beats the current one.
```

튜토리얼을 먼저 쓰면 호출자의 관점을 강제한다. 가상의 사용자에게 API를 설명하고 구현 쪽으로 거슬러 작업한다. 문서는 에이전트가 자신의 작업을 점검하는 구체적인 목표도 된다. 문서 자체가 중요하면 [`/technical-writing`](../../skills/technical-writing/SKILL.md)을 지명해서, 튜토리얼이 참조와 설명을 한꺼번에 담다가 표류하지 않게 한다.

## 설계가 확정된 뒤에 계획한다

pustack에는 계획 스킬이 없으며, 의도적인 선택이다. 문서화된 계획을 원하면 설계가 확정된 뒤에 요청한다:

```text
/poteto-mode turn this design into a plan. small verifiable PRs, each with its own verification steps.
```

[Multi-phase plan playbook](../../skills/poteto-mode/playbooks/multi-phase-plan.md)은 남은 열린 질문을 프로토타입으로 확정한 뒤, PR 하나당 한 섹션을 쓰고 각 섹션을 변경이 동작한다는 증명으로 끝낸다. 테스트 스위트 통과만으로는 그 증명이 되지 않는다. 계획이 산출물이다. playbook은 그것을 구현하지 않으며, 실행은 당신이 go라고 말할 때만 시작한다.

여러 Epic을 나란히 진행하며 순서와 날짜가 필요하면 WBS를 요청한다. [WBS 플레이북](../../skills/poteto-mode/playbooks/wbs.md)이 일정을 계산하고 한눈에 보는 HTML을 만들며, WBS는 계획과 달리 지워 달라고 할 때까지 남는다.

마이그레이션에서는 프롬프트에 기준을 명시한다:

```text
/poteto-mode plan the migration of our ui library to the new styling system. small verifiable PRs, each with visual regression checks. the result must match the original exactly, bugs included.
```

"bugs included"는 마이그레이션이 가는 길에 조용히 고치는 일을 막으며, 그렇게 고치면 이전 출력과 새 출력을 비교할 수 없게 된다. 여러 날에 걸친 프로젝트에서는 다른 에이전트가 진행 중인 작업을 보도록 계획을 잠시 레포에 커밋할 수 있다. 작업이 반영되면 삭제한다. AGENTS가 계획의 관리 위치와 양식을 정했으면 [Multi-phase plan playbook](../../skills/poteto-mode/playbooks/multi-phase-plan.md) 3단계대로 그것을 따른다.

## 작업에 어느 정도의 설계가 필요한가?

모든 변경에 이것이 필요한지 궁금할 수 있다. 아니다. 대부분의 변경에는 아무것도 필요 없다. 대략의 사다리:

- 확신이 서지 않는 작고 완성된 변경은 `/interrogate`만으로 충분하다.
- 함수 경계를 넘거나 소유권을 옮기는 변경은 `/architect`의 몫이며, 설계가 크거나 논쟁적이면 `/arena`를 함께 쓴다.
- 이름, 형식, 알고리즘처럼 독립적인 시도가 도움이 되는 단독 결정은 `/arena`에 직접 맡긴다.
- 커버리지 매트릭스, 병렬 검사 묶음, 선언된 암의 경쟁은 `/swarm`의 몫이다.
- 레이아웃, 타이밍, 접근법처럼 실행으로 답할 수 있는 열린 질문은 논쟁이 아니라 프로토타입으로 푼다.
- 되돌리기 비싼 논쟁적 설계는 `/architect` 뒤에 출시 전 `/interrogate`를 붙인다.
- 여러 PR에 걸친 작업은 계획이 필요하며, 설계가 확정된 뒤에 쓴다.

`/poteto-mode`는 이미 이 사다리를 적용한다. 경계를 넘는 작업은 스스로 `/architect`를 발동하므로, 이것들을 직접 꺼내는 경우는 기본값보다 더 많거나 더 적은 검토를 원할 때가 대부분이다.

다음: [변경을 빌드하고 정리한다](./05-build-and-clean.md).
