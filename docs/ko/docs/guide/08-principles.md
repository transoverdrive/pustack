# 원칙 이름으로 조종한다

pustack은 24개 원칙을 개별 스킬로 제공한다. `/poteto-mode`는 모든 다단계 작업의 시작 시 그 색인을 읽고, 작업이 건드리는 원칙을 적용하며, 답글에서 적용한 각 원칙과 그것이 바꾼 결정을 명시한다.

원칙을 직접 호출하지 않는다. 이름으로 조종한다. 각 이름은 에이전트가 이미 읽은 완전한 규칙을 가리키므로, 한 구절이 한 단락의 지시보다 정확하게 작업을 바꾼다.

## 실제 조종

에이전트가 기존 세 개에 새 어댑터를 덧붙이려 한다고 하자:

```text
use subtract before you add. delete the obsolete adapters first, then design what's left.
```

빌드가 통과했다는 이유로 성공을 주장한다고 하자:

```text
apply prove it works. run the real import flow and show me the written records.
```

두 병렬 시도가 같은 브랜치에 쓰려 한다고 하자:

```text
separate before serializing shared state. give each attempt its own directory, no locks.
```

각 구절이 통하는 이유는 뒤의 규칙이 구체적이기 때문이다. 에이전트는 답글에서 그 규칙이 바꾼 결정을 여전히 밝혀야 한다. 결정 없는 원칙 인용은 규칙을 적용하지 않고 이름만 댄 것이다.

<a id="the-24-briefly"></a>
## 24개 원칙, 요약

핵심 원칙은 얼마나 만들지, 설계를 언제 다시 생각할지를 정한다:

- [Laziness Protocol](../../skills/principle-laziness-protocol/SKILL.md) 삭제와 문제를 푸는 가장 작은 변경을 선호한다.
- [Foundational Thinking](../../skills/principle-foundational-thinking/SKILL.md) 로직을 쓰기 전에 핵심 자료구조를 정한다.
- [Redesign from First Principles](../../skills/principle-redesign-from-first-principles/SKILL.md) 새 요구사항을 첫날부터 있었던 것처럼 통합한다.
- [Attack the Premise](../../skills/principle-attack-the-premise/SKILL.md) 두 개 이상 실패한 수정이 공유한 전제를 적고, 다음 수정 전에 직접 검증한다.
- [Subtract Before You Add](../../skills/principle-subtract-before-you-add/SKILL.md) 그 위에 만들기 전에 불필요한 부분을 제거한다.
- [Minimize Reader Load](../../skills/principle-minimize-reader-load/SKILL.md) 읽는 이가 머릿속에 쥐어야 할 레이어와 숨은 상태를 접는다.
- [Outcome-Oriented Execution](../../skills/principle-outcome-oriented-execution/SKILL.md) 일회성 호환 상태를 유지하지 말고 목표 설계로 수렴한다.
- [Experience First](../../skills/principle-experience-first/SKILL.md) 구현 편의보다 사용자의 결과를 선택한다.
- [Exhaust the Design Space](../../skills/principle-exhaust-the-design-space/SKILL.md) 전례가 없을 때 보통 2-3개의 경쟁 프로토타입을 만든다.
- [Build the Lever](../../skills/principle-build-the-lever/SKILL.md) 작업을 수행하거나 증명하는 스크립트를 만들어 리뷰어가 다시 실행할 수 있게 한다. 에이전트가 같은 일을 손으로 계속하면, 있었으면 했을 도구나 스킬을 쓰게 한다. 단계를 매번 같은 방식으로 할 수 있는 스크립트가 있으면 그 스크립트를 쓰고, 에이전트는 판단이 필요한 곳에 둔다.

아키텍처 원칙은 상태, 검증, 호환성이 어디에 사는지를 정한다:

- [Model the Domain](../../skills/principle-model-the-domain/SKILL.md) 반복되는 규칙을 흩어진 조건문이 아니라 하나의 구조에 인코딩한다.
- [Boundary Discipline](../../skills/principle-boundary-discipline/SKILL.md) 경계에서 검증하고 내부 타입은 신뢰한다.
- [Type System Discipline](../../skills/principle-type-system-discipline/SKILL.md) 불법 상태를 표현 불가능하게 만든다.
- [Make Operations Idempotent](../../skills/principle-make-operations-idempotent/SKILL.md) 재시도를 같은 최종 상태로 수렴시킨다.
- [Migrate Callers Then Delete Legacy APIs](../../skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) 한 번의 흐름으로 마이그레이션하고 삭제한다.
- [Separate Before Serializing Shared State](../../skills/principle-separate-before-serializing-shared-state/SKILL.md) 조율을 더하기 전에 공유를 제거한다.

검증 원칙은 무엇이 증명이 되는지를 정한다:

- [Prove It Works](../../skills/principle-prove-it-works/SKILL.md) 대리가 아니라 실제 산출물을 검증한다.
- [Fix Root Causes](../../skills/principle-fix-root-causes/SKILL.md) 코드를 바꾸기 전에 재현하고 원인까지 추적한다.
- [Sequence Work into Verifiable Units](../../skills/principle-sequence-verifiable-units/SKILL.md) 각 작은 단위를 검사로 끝내고 다음을 시작한다.
- [Test Behavior, Not Implementation](../../skills/principle-test-behavior-not-implementation/SKILL.md) 코드 사용자가 관찰할 수 있는 것을 단언하므로, 그 동작이 깨지면 테스트가 실패하고 내부를 바꾸면 살아남는다.
- [Explain the Number](../../skills/principle-explain-the-number/SKILL.md) 측정된 숫자를 신뢰하거나 보고하기 전에, 무엇이 제한하는지 명명하고 다른 것을 잰 가능성을 배제한다. [`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md)는 이를 실제 실행에서 답하는 일곱 질문으로 바꾼다.

위임 원칙은 병렬 작업을 정상으로 유지한다:

- [Guard the Context Window](../../skills/principle-guard-the-context-window/SKILL.md) 대량 읽기를 서브에이전트로 보내고 결과만 메인 채팅에 둔다.
- [Never Block on the Human](../../skills/principle-never-block-on-the-human/SKILL.md) 자기 층의 되돌릴 수 있는 작업은 진행하고 결과를 보여주며, 자기 층 밖 결정은 소유자에게 반환한다.

그리고 메타 원칙 하나:

- [Encode Lessons in Structure](../../skills/principle-encode-lessons-in-structure/SKILL.md) 두 번 반복한 조언을 린트, 검사, 스크립트로 바꾼다. [`/correct`](../../skills/correct/SKILL.md)는 이를 저장소 전체에 적용하며, [Make it yours](./09-make-it-yours.md#fix-the-environment-with-correct)에 예시가 있다.

목록을 외우지 않는다. 지금 훑어본 뒤, 에이전트가 여기 이름 하나로 막을 수 있었던 일을 할 때 돌아온다. 그렇게 어휘가 붙는다.

다음: [Make it yours](./09-make-it-yours.md).
