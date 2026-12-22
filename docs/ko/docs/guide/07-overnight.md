# 잠든 사이에 일을 실행한다

이것은 그 이전 모든 것의 결실이다. 자신의 작업을 스스로 검증한다고 신뢰할 수 있는 에이전트는 어려운 작업을 맡기고 혼자 둘 수 있는 에이전트이다. 그것을 안전하게 만드는 것은 희망이 아니다. 확인할 수 있는 종료 조건, 격리된 브랜치나 호스트의 클라우드 에이전트, 그리고 아침에 감사(audit)하는 결정 로그(decision log)이다.

![She waves goodnight from the door while robots keep the factory running, one updating a DECISION LOG wall board under a BUILD LOOP ACTIVE sign.](./images/overnight.jpg)

## 루프 전에 신뢰를 확보한다

신뢰하지 않는 루프는 검증되지 않은 작업을 더 빨리 만들어낼 뿐이며, 혼란은 반복할 때마다 커진다. 루프를 돌리기 전에 그것이 자격을 얻었는지 확인한다.

- 작업을 한 번은 직접 해보았거나 에이전트가 하는 것을 지켜보아서, 좋은 결과가 무엇인지 안다.
- 에이전트에 자신이 직접 쓸 도구와 신호가 있다. 검증 스킬(verification skill), 프로파일러(profiler), 로그가 그것이다.
- 모든 단계가 자신의 작업을 증명하고, 작업이 기준에 못 미치면 라인을 멈출 수 있다.
- 트랜스크립트를 몇 개 읽고 반복되는 실패를 도구, 스킬, 검사(check)로 바꾸었다.

네 가지가 모두 성립한 뒤에만 루프를 자율화한다. 그 전까지는 지켜보면서 실행한다.

## 오버나이트 계약(overnight contract)

좋은 인계에는 목표, 종료 조건, 권한, 탈출구가 들어간다. 길 필요는 없다.

```text
/poteto-mode im going to bed. migrate every caller to the new parser on a fresh branch off <base>.
done means zero old callers, all parser fixtures pass, old api deleted.
keep a decision log. don't ask me before committing.
/loop until done. if you're truly stuck after a few hours, stop and write up why.
```

각 줄이 무엇을 사주는지 살펴본다.

- "im going to bed"는 세션 오버라이드이다. 에이전트는 묻기를 멈추고 계속 진행한다.
- "done means..."는 목표를 매 반복이 실행할 수 있는 검사로 바꾼다.
- "fresh branch off `<base>`"는 실행의 커밋을 다른 작업과 분리한다. 실행 중에는 같은 체크아웃을 손대지 않는다.
- "don't ask me before committing"은 에이전트가 멈춰 설 권한 질문에 미리 답해 둔다.
- `/loop`는 호스트의 반복 실행 기능을 가리킨다. pustack 스킬이 아니라 호스트에 내장된 깨우기 메커니즘이다. [Autonomous run 플레이북](../../skills/poteto-mode/playbooks/autonomous-run.md)은 이를 써서 이벤트나 하트비트에 종료 조건을 다시 확인한다.
- 탈출구는 진짜 막다른 곳에서 멈추고 이유를 적게 하며, 이는 여덟 시간 동안 창의적으로 목표를 재해석하는 것보다 낫다.

떠나 있는 동안의 작업을 나중에 검토하므로, `/poteto-mode`는 이를 [`/figure-it-out`](../../skills/figure-it-out/SKILL.md)을 통해 라우팅하며, 이는 코드를 작성하기 전에 실행 단계를 설계하고 결정 로그를 연결한다.

실행을 일부러 멈추려면 에이전트에게 일시 중지하라고 말하거나, 오프라인이 되거나 호스트를 다시 시작한다고 말한다. [안전하게 일시 중지하기(Pause safely) 플레이북](../../skills/poteto-mode/playbooks/pause-safely.md)은 현재 단계를 끝내거나 되돌리고, 진행 중 검사점(checkpoint)을 커밋한 뒤, 재개 노트를 쓴다. 새 채팅은 Session pickup 플레이북을 통해 그 노트에서 작업을 이어받는다. "keep going"이라고 말해도 일시 중지가 절대 발동하지 않는다.

## 루프가 밤새 하는 일

```mermaid
flowchart TD
    A[Check the finish condition] --> B[Make the smallest justified change]
    B --> C[Verify against the real artifact]
    C --> D{Progress?}
    D -->|Yes| E[Commit]
    D -->|No| F[Discard]
    E --> G[Log one decision row]
    F --> G
    G --> A
```

매 반복마다 하나의 변경, 하나의 검사, 하나의 로그 행을 남긴다. 도움이 되지 않은 변경은 남겨 두지 않고 버린다. 정체는 중단이 아니라 전환의 신호이며, 종료 조건은 승리를 선언하려고 조용히 완화하지 않는다.

## 아침 감사(morning audit)

[`/show-me-your-work`](../../skills/show-me-your-work/SKILL.md)는 실행을 검토 가능하게 만드는 것이다. 각 행은 시간, 단계, 결정, 이유, 증거 포인터, 결과를 `decisions.tsv`(여러 실행이 디렉터리를 공유할 때는 `.audit/<task-slug>.tsv`)의 TSV에 기록한다. 기본적으로 로컬에 두며, 검토자가 결과를 신뢰하는 데 이력이 필요할 만큼 작업이 야심 찰 때 커밋한다.

돌아오면 검토 형태로 실행 결과를 요청한다.

```text
/show-me-your-work catch me up on what you did last night
```

스킬이 요약을 돌려주기 전에 다른 벤더의 모델로 리뷰어를 띄워 이력과 트랜스크립트를 읽게 하며, 답글 끝에는 검토할 만한 항목을 나열하는 Attention 섹션이 붙는다. 그 섹션을 먼저 읽고, 그것이 가리키는 로그 행을 읽는다. 밤새 기록 전체를 다시 읽는 것이 아니라 결정을 감사하는 것이다.

감사 대신 빠른 상태를 보려면 작업을 실행한 채팅에서 [`/ketchup`](../../skills/ketchup/SKILL.md)을 실행한다. 읽기만 하며, 마지막 메시지 이후 무엇이 바뀌었는지를 작업이 만든 스크린샷과 작은 다이어그램과 함께 평이한 말로 알려준다. 그런 다음 병합, 승인, 선택지 사이의 선택처럼 사용자를 기다리는 결정마다 그 선택, 근거, 위험을 나열하므로 답글만으로 결정할 수 있다.

## 밤에 작업 하나가 아니라 큐가 있을 때

위 계약은 하나의 작업을 하나의 종료 조건까지 이끈다. 어떤 밤에는 독립적인 변경들의 큐나 프로그램 전체가 걸려 있다. 두 플레이북과 하나의 스킬이 같은 신뢰를 확장한다.

[Autopilot-full](../../skills/poteto-mode/playbooks/autopilot-full.md)은 독립적인 PR들의 큐를 병합까지 실행한다. 각 PR은 빌드부터 병합까지 책임지는 소유자 에이전트(owner agent) 하나를 가지며, 소유자는 자신의 판단만으로 병합하지 않는다. 새로운 검증자(verifier) 무리가 소유자의 코드 준비 완료 head를 검사한다. 나중의 리베이스나 사소한 수정은 새로운 검증자 하나를 받으며, 새로운 동작이나 큰 새 diff가 있을 때만 전체 무리를 다시 호출한다. 병합되는 패치에 대한 깨끗한 판정이 있을 때만 병합을 승인한다.

```text
/poteto-mode full autopilot on this queue. each item is independent. i want them merged by morning.
```

[Autopilot-stack](../../skills/poteto-mode/playbooks/autopilot-stack.md)은 병합이 없는 Autopilot-full이다. 아침에는 검증된 PR들을 각 판정과 함께 맞이하며, 직접 검토하고 올린다. PR은 그것이 기반으로 삼는 PR 위에만 쌓는다. 무엇이든 병합되기 전에 직접 눈으로 보고 싶을 때 Autopilot-full보다 이를 선택한다.

```text
/poteto-mode autopilot these five changes, but don't merge. i'll land them in the morning.
```

많은 패키지에 걸친 마이그레이션 같은 프로그램 전체에는 전용 플레이북이 없다. `/poteto-mode`는 크거나 횡단적인 작업을 [`/figure-it-out`](../../skills/figure-it-out/SKILL.md)으로 라우팅하며, 이는 하나의 엄밀한 실행을 설계한다.

```text
/poteto-mode migrate every package to the new store. own it until each one is converted and merged. i'll check in twice a day.
```

<a id="run-many-projects-in-parallel"></a>
## 여러 프로젝트를 병렬로 실행한다

호스트에 Project 기능이 있으면, 그 기능은 조정자(coordinator) 에이전트 하나에게 영속 스레드를 준다. 조정자는 코드를 쓰지 않는다. 하위 에이전트를 지휘하며, 하위 에이전트가 호스트의 클라우드 에이전트로 실행되면 노트북을 닫아도 작업이 계속된다. 조정자에게 보내는 프롬프트는 `/poteto-mode`로 시작하며, 그것이 띄우는 하위 에이전트는 플레이북을 따른다. 조정자가 시작하는 각 에이전트는 [`worker.md`](../../skills/poteto-mode/worker.md)를 먼저 읽으므로, 작업자는 킥오프의 기준을 지키고, 사용자에게 묻는 대신 자기 층의 되돌릴 수 있는 선택을 직접 결정하며, 리뷰 준비(ready) 상태의 PR을 연다.

몇 가지 습관이 도움이 된다.

- 각 작업 묶음에 자체 Project를 준다. 기능, 마이그레이션, 성능 추진, 기술 부채 정리 같은 것이다. 여러 개를 나란히 실행할 수 있다.
- 관련 채팅을 Project로 끌어오며, 끝난 것도 포함한다. 그 안의 모든 에이전트의 맥락이 된다.
- 병합 전에 각 PR에 검증 무리(verification swarm)를 붙이고, 큐는 Autopilot-stack이나 Autopilot-full에 맡긴다.
- 조정자에게 데이터에 뒷받침된 계획을 요청하고, 열린 질문은 사용자에게 묻기 전에 프로토타입으로 답하게 한다.

하나의 프롬프트가 조사부터 실행까지 Project 전체를 담을 수 있다.

```text
/poteto-mode refactor this repo so its architecture is more agent friendly. use /correct and /architect on past commits and review comments to find the mistakes agents make most here. use /recall for context from past chats. answer open questions with prototypes instead of asking me. come back with a plan backed by real data. once i approve it, run it with autopilot-stack or autopilot-full, and ask me which.
```

<a id="let-loops-start-themselves"></a>
## 루프가 스스로 시작하게 한다

위의 모든 루프는 여전히 사용자가 시작하기를 기다린다. 예약되거나 이벤트 기반 자동화는 그 단계를 없앤다. 소프트웨어 유지보수는 이런 단계에 잘 맞는다. 보고를 분류(triage)하고, 재현하고, 수정하고, 수정을 검증한다. 이런 라인을 신뢰 가능하게 지키는 두 규칙이 있다.

- 모든 단계가 라인을 멈출 수 있다. 분류는 보고가 예상 동작이라고 판단할 수 있고, 재현은 재현에 실패할 수 있으며, 수정자는 변경이 너무 위험하다고 판단할 수 있다. 그런 결과마다 다음 단계로 나쁜 작업이 넘어가는 것을 막으므로 유용하며, 다음 단계에서는 되돌리는 데 비용이 더 든다.
- 모든 단계가 증거를 넘긴다. 재현은 깨진 상태의 스크린샷과 영상을 첨부하고, 수정은 전후 증명을 첨부한다. 사람은 코드 한 줄을 읽기 전에 에이전트가 올바른 것을 고쳤는지 확인할 수 있다.

그런 라인을 만들려면 호스트에 예약 실행이나 이벤트 실행이 있을 때 그것을 쓴다. 각 단계를 `/poteto-mode`와 그 단계가 확인할 수 있는 종료 조건으로 시작하고, 증거를 다음 단계에 넘기게 한다. pustack은 이를 위한 기성 팩을 제공하지 않는다.

**함정:** 기간은 종료 조건이 아니다. "work on this for 4 hours"는 에이전트에게 검사할 것을 주지 않으며, 아침에는 결과 대신 네 시간 분량의 움직임만 맞이한다. `/loop`에는 통과나 실패가 가능한 술어(predicate)를 준다.

다음: [원칙 이름으로 조종한다](./08-principles.md).
