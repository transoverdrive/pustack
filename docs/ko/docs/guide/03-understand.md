# 바꾸기 전에 코드를 이해한다

이해하지 못한 코드를 고치는 것이 미묘한 회귀가 출하되는 길이며, 이는 당신에게나 에이전트에게나 마찬가지다. 에이전트는 보통 두 가지 중 하나로 실패한다. 당신이 원하는 것을 잘못 읽거나, 작업을 제대로 할 맥락이 없거나. [프롬프트에 무엇을 넣는가](./02-poteto-mode.md#what-goes-in-a-prompt)가 전자를 다룬다. 이 페이지는 후자를 다룬다.

pustack은 들어가는 길을 네 가지 준다. `/how`는 코드가 지금 무엇을 하는지 설명한다. `/why`는 왜 그렇게 생겼는지 이유를 파헤친다. `/teach`는 둘을 하나의 설명으로 섞는다. `/recall`은 특정 주제에 대한 당신 자신의 최근 맥락을 다시 세운다. 각각은 에이전트가 자신이 하는 말을 당신이 검증할 수 있는 말로 설명하게도 한다. 코드를 당신보다 잘 알지도 모르는 에이전트를 감독하는 방법이 바로 그것이다.

![탐정이 돋보기로 기계 청사진을 살피고 로봇들이 사건 파일을 나르는 모습. 뒤의 증거 보드에는 /how와 /why 아래 단서들이 연결되어 있다.](./images/understanding.jpg)

## 읽기 전용 조사부터 시작한다

원인이 불분명하면 수정이 아니라 소견을 요청한다:

```text
/poteto-mode investigate why background jobs time out every few hours. give me what we know, what data you used, and your best hypotheses. don't change any code yet.
```

"don't change any code yet"은 이것을 [조사 플레이북](../../skills/poteto-mode/playbooks/investigation.md)으로 연결한다. 코드를 추적하고, 동기에 대한 질문에는 `/why`를 더하고, 인용이 있는 설명을 반환한다. 선택지 사이의 고르기에는 절충표와 함께 권고를 반환한다. "what data you used"를 물으면 에이전트는 증거와 추측을 분리하게 된다. 소견이 수정을 가리키면 수정을 새 작업으로 시작한다.

## `/how`로 동작을 추적한다

```text
/how do we dedupe notifications? is there an n+1 when we look up subscribers?
```

진짜 궁금한 것을 묻는다. [`/how`](../../skills/how/SKILL.md)는 코드를 읽고 그 하위시스템에 당신을 온보딩하는 선임 엔지니어의 수준으로 답한다. 실행 흐름, 핵심 타입, 자명하지 않은 부분을 담는다. 코드를 탐색하고 설명을 쓰는 읽기 전용 서브에이전트 하나로 시작한다.

## `/why`로 이력을 파헤친다

```text
/why was the retry limit set to five? does the reason still hold?
```

[`/why`](../../skills/why/SKILL.md)는 코드가 아니라 기록에서 답한다. 코드를 도입한 커밋과 PR 논의, 그 뒤의 각 변경을 읽고, 그 자취가 옅으면 다른 출처를 본다. 답은 저자들이 쓴 것을 인용하고, 에이전트 자신의 추론은 추론으로 표시하고, 기록이 답하지 않는 것은 답하지 않는다고 말한다. "왜인지 적은 사람이 없다" 그 자체가 답이기 때문이다.

둘은 자연스럽게 엮인다. `do why first then how`는 이력이 난장판의 이유를 설명해 줄 것 같을 때 좋은 프롬프트다.

## `/teach`로 진짜 이해한다

```text
/teach me how this PR changes retries. convince me it fixes the cause and not the symptom.
```

[`/teach`](../../skills/teach/SKILL.md)는 요약으로 부족할 때 쓴다. `/how`와 `/why`를 실행하고, 작은 변경에는 어쩌면 둘 중 하나만 실행하고, 소견을 도식 하나하나 쌓아 올리는 담백한 설명으로 엮는다. "convince me" 틀이 재사용할 만하다. 설명을 둘러보기가 아니라 검증할 수 있는 주장으로 바꾸기 때문이다.

에이전트 자신의 선택에도 통한다:

```text
/teach me why you implemented it this way and not with a queue. what did you trade off, and why?
```

가르치기는 에이전트에게도 당신만큼 도움이 된다. 자기 일을 설명해야 하는 에이전트는 코드를 읽고 각 주장을 증거로 뒷받침해야 하며, 확신에 차서 말하고 넘어갈 수 없다.

## `/recall`로 자신의 맥락을 다시 세운다

```text
/recall catch me up on the export work from last week
```

[`/recall`](../../skills/recall/SKILL.md)은 당신의 최근 대화에 공유 기록(이슈, 이전 수정, 여전히 울리는 오류)을 더해 캐고, 현 위치와 다음 일을 브리프로 넘긴다. 당신의 옛 대화는 새 에이전트가 갖지 못한 맥락을 갖고 있다. 따라서 옛 주제의 새 작업은 그것을 먼저 불러들이고 새 입력을 넘긴다:

```text
/recall my work on the virtualized list from yesterday, then read this bug report.
```

특정 대화 하나를 이어가고 싶으면 아래의 세션 인계 플레이북이지 `/recall`이 아니다.

## 세션 인계로 이전 작업을 이어받는다

다른 에이전트(또는 지난주의 당신)가 브랜치를 날아가다 둔 경우:

```text
/poteto-mode take over this branch. read the decision log, figure out what's done, and continue from there. don't redo finished work.
```

[세션 인계 플레이북](../../skills/poteto-mode/playbooks/session-pickup.md)은 이전 자취를 권위 있는 것으로 취급한다. 브랜치 상태와 결정을 재구성하고, 재개 지점을 이름으로 밝히고, 물려받은 주장을 처음부터 다시 유도하지 않고 원래 목표에 비추어 검증한다.

**함정:** "에이전트가 어차피 코드를 읽을 텐데"라며 이 페이지의 스킬을 건너뛰지 않는다. 추적된 모델 없이 고치기 시작하는 에이전트는 처음 그럴듯한 지점에서 증상을 고치는 경향이 있다. `/how`부터가 두 번째 버그보다 싸다.

다음: [변경을 설계한다](./04-design.md).
