# `/poteto-mode`로 작업을 라우팅한다

`/poteto-mode`는 정문이다. 목표를 주면 스물다섯 개 플레이북 중 하나에 맞추고, 그 플레이북의 단계를 할 일 목록에 복사한 뒤, 단계에 필요할 때 다른 스킬을 호출한다. 이 페이지에서는 좋은 프롬프트가 어떤 모습인지, 그리고 실제로 얼마나 적게 필요한지를 배운다.

![A dispatcher pulls a switch lever to route robots on rail handcars toward lit gates, under a /poteto-mode departure board listing BUG FIX, FEATURE, and INVESTIGATION.](./images/router.jpg)

## 프롬프트에 일어나는 일

```mermaid
flowchart TD
    A[Your prompt] --> B[poteto-mode]
    B --> C[Read the Principles section]
    C --> D{Match the task}
    D -->|Read-only question| E[Investigation]
    D -->|Defect| F[Bug fix]
    D -->|New behavior| G[Feature]
    D -->|Structure only| H[Refactoring]
    D -->|Measured slowness| I[Perf issue]
    D -->|Large work or no match| J[figure-it-out]
    E --> K[Verify and report]
    F --> K
    G --> K
    H --> K
    I --> K
    J --> K
```

그림은 흔한 경로를 보여준다. 지표를 오르는 플레이북, 목적·범위·수용을 정하는 Requirements, 런타임 증상과 수집된 트레이스 진단, 프로토타입, 시각 동등성, 화면 구현 대조, 스킬 작성과 평가, 자율 실행, PR 열기, PR·스택을 병합 준비까지 돌보기, 검증된 스택 출하, PR 대기열·스택 자동운전, 세션 인계, 안전 일시정지, 다단계 계획, 여러 Epic의 WBS, worktree 정리 플레이북도 있다. 전체 목록은 [플레이북 디렉터리](../../skills/poteto-mode/playbooks/)에 있다.

## 의식이 아니라 목표를 말한다

스펙을 쓰지 않는다. 무엇이 잘못됐는지, 무엇을 원하는지, 그리고 에이전트의 시간을 아껴 주는 이미 아는 것을 덧붙인다:

```text
/poteto-mode users get two notifications after a retry. repro first, then fix and verify.
```

이것은 Bug fix 프롬프트이다. "repro first"는 예의가 아니라 실제 제약이며, 플레이북이 이를 지킨다. 할 일 목록이 Bug fix 단계로 채워지는 것을 지켜본다.

<a id="what-goes-in-a-prompt"></a>
## 프롬프트에 들어가는 것

유용한 프롬프트는 최대 다섯 가지를 담으며, 각각 한 문장에 들어간다:

- **목표.** 무엇이 잘못됐는지, 무엇을 원하는지 말한다.
- **완료 검사.** 통과·실패가 가능해야 한다. "Make it better"나 "work on it for an hour"는 검사가 아니다.
- **보고 싶은 증거.** 실제 명령 출력, 흐름 영상, 저장된 값, 전후 수치 중 하나를 요구한다.
- **이미 아는 것.** 증상, 재현 단계, 로그 한 줄, 링크 하나가 에이전트의 검색을 아껴 준다.
- **실제 제약.** "repro first", "don't change any code yet", "zero behavior change", "let me review before proceeding"는 각각 에이전트의 행동을 바꾼다.

다섯 가지를 모두 담은 프롬프트 예시이다:

```text
/poteto-mode the csv export drops its last row since yesterday's deploy. failing job id is 4812. repro first, then fix. done means the 60k-row fixture exports every row. show me the row counts before and after.
```

빼는 편이 좋은 두 가지이다:

- **방법.** 무엇을 이룰지만 말하고, 당신이 고를 길보다 나은 길을 에이전트가 찾도록 둔다. 스킬 목록도 마찬가지이며, 아래 함정에서 다룬다.
- **원인에 대한 가설, 처음에는.** 말해 버린 추측은 탐색을 당신이 가리킨 곳으로 좁힌다. 에이전트가 문제를 다시 말하게 한 뒤에 직감을 나눈다.

긴 스레드나 막연한 버그 같은 시끄러운 보고에는 다시 말하기를 첫 단계로 삼는다:

```text
/poteto-mode read this thread. restate the underlying issue in your own words, in plain english. don't change any code yet.
```

오독은 코드가 생기기 전 다시 말하기에서 드러난다. 거기서 바로잡으면 잘못된 수정 하나 대신 메시지 하나로 끝난다. 플레이북 없이 다시 말하기만 하려면 [`/in-your-own-words`](../../skills/in-your-own-words/SKILL.md)를 실행한다. 에이전트가 생각하는 당신의 목표와 풀려는 문제가 무엇인지 다시 말한다.

프롬프트의 방향이 맞는지 확신이 안 서면, 보내기 전에 [`/sharpen`](../../skills/sharpen/SKILL.md)으로 다듬는다:

```text
/sharpen write a migration guide for the v2 config format.
```

에이전트는 당신이 부탁하지 않았지만 최고 전문가라면 할 일, 그들이 출발점으로 삼을 가장 날것의 재료, 쓸 방법과 도구, 그리고 당신이나 에이전트 말고 무엇이 결과가 옳음을 보여 줄지를 말한다. 그런 뒤 정확히 그것을 묻도록 프롬프트를 다시 쓴다. 더 깊되 더 크지는 않게. 다시 쓴 프롬프트는 실험으로 가릴 수 있는 선택은 프로토타입으로 만들고, 관찰한 것에서 선택지를 추천하도록 에이전트에 부탁하며, 제품과 취향 선택은 당신에게 남긴다. 작업을 수행하지는 않는다. 다시 쓴 것을 읽고, 예를 들어 `/poteto-mode`와 함께 보낸다.

## 짧게 이어간다

대화에 맥락이 이미 실려 있으면 프롬프트는 거의 없는 수준으로 줄어든다. 다음은 모두 충분하다:

```text
/poteto-mode do it
```

```text
continue
```

```text
keep going until done
```

짧아도 되는 이유는 플레이북이 구조를 쥐고, 호스트의 모드 유지 기능이 매 턴 `/poteto-mode`를 맥락에 두기 때문이다. 그런 기능이 없는 호스트에서는 새 작업마다 `/poteto-mode`로 시작한다. 시작 방법은 [pustack 설정](./01-setup.md#run-your-first-task)에 있다. 당신의 말은 의도를 싣고, 스킬은 엄밀함을 싣는다.

## "new task"로 작업을 전환한다

긴 채팅은 지난 작업의 맥락을 쌓는다. 주제를 바꾸면 그렇게 말한다:

```text
/poteto-mode new task. figure out why the cache entry survives logout. don't change any code yet.
```

"new task"는 `/poteto-mode`에 이전 플레이북을 잇지 말고 다시 맞추라고 알린다. "don't change any code yet"는 이것을 Investigation에 고정한다. 이 두 구절이 없으면 Feature 도중의 모드는 당신의 질문을 다음 기능 단계로 다루기 쉽다.

## 병렬 작업에는 각자의 기계를 준다

한 컴퓨터의 한 저장소에 여러 에이전트를 붙이면 작업 트리, 포트, 빌드 출력을 두고 싸운다. 가장 깔끔한 분리는 호스트가 제공하는 클라우드 서브에이전트이다. 각각 자신의 VM과 브랜치를 받으므로, 당신 컴퓨터에 손대지 않고 의존성을 설치하고 앱을 실행하며 결과 영상을 기록한다. 호스트에 있으면 부모 채팅에 클라우드 서브에이전트에게 일을 넘기라고 부탁한다.

작업이 로컬에 머물러야 하면 새 브랜치를 미리 부탁한다:

```text
/poteto-mode new task. branch off <base> into a fresh branch, then port the parser change there.
```

작업마다 자신의 브랜치를 쓰고, 같은 작업 트리에서 함께 도는 에이전트에는 겹치지 않는 파일 범위를 주면 어떤 에이전트도 남의 파일을 밟지 않는다. 포트와 빌드 출력은 파일 범위로 나뉘지 않으므로, 앱을 실행하거나 빌드하는 작업은 한 번에 하나만 돌리거나 클라우드 서브에이전트로 보낸다. [PR 열기 플레이북](../../skills/poteto-mode/playbooks/opening-a-pr.md)은 코드 변경을 이미 브랜치에서 처리하므로, 특정 base가 중요할 때만 이렇게 말한다.

전에 만든 worktree가 남아 디스크가 빡빡해지면 이렇게 묻는다:

```text
/poteto-mode what's eating my disk? prune the worktrees that are safe to prune.
```

[worktree 정리 플레이북](../../skills/poteto-mode/playbooks/worktree-cleanup.md)은 모든 worktree를 병합 상태, 커밋되지 않은 작업, 아직 닿는 채팅으로 분류한다. 증거로 안전이 확인된 것만 지우고, 커밋되지 않은 작업을 쥔 것은 당신의 판단을 위해 멈춘다.

## 계속 돌게 둔다

자리를 비울 때는 완료가 무엇인지 말하고 간다:

```text
/poteto-mode im stepping away. keep going until the migration check reports zero old callers. log your decisions.
```

나중에 리뷰할 작업은 [`/figure-it-out`](../../skills/figure-it-out/SKILL.md)을 거친다. 실행 단계를 설계하고 [`/show-me-your-work`](../../skills/show-me-your-work/SKILL.md) 결정 로그를 유지한다. [잠든 사이에 일시키기](./07-overnight.md)는 밤샘 계약 전체를 다룬다.

**함정:** 프롬프트에 스킬을 나열하지 않는다("use /architect, then /arena, then /interrogate..."). 플레이북이 이미 순서를 짜며, 손으로 짠 순서는 플레이북이 지켰을 단계를 뒤바꾸거나 빠뜨리기 쉽다. 특정 선택을 덮어쓸 때만 스킬 이름을 붙인다.

전체 라우팅 규칙은 [`poteto-mode`](../../skills/poteto-mode/SKILL.md) 자체를 읽는다.

다음: [코드 이해하기](./03-understand.md).
