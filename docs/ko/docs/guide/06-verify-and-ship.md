# 결과를 검증하고 PR을 연다

"컴파일된다"는 증거가 아니다. [Prove It Works 원칙](../../skills/principle-prove-it-works/SKILL.md)은 에이전트가 성공을 보고하기 전에 실제 산출물을 확인하게 하며, 당신의 일은 "실제 산출물"을 확인 가능하게 만드는 것이다. 이 페이지는 종료 조건 명시, 측정된 숫자 검증, 앱용 검증 스킬 생성, 테스트가 좀처럼 닿지 않는 속성의 형식 검증, PR 열기, 그리고 병합까지 끌고 가기를 다룬다.

검증은 대부분의 에이전트 작업에서 가장 느린 단계인데, 보통 사람을 기다리는 단계이기 때문이다. 에이전트가 검증을 할 수 있게 하면 당신이 병목이 되지 않는다. 검증을 건너뛰면 에이전트를 늘려도 검토해야 할 미확인 작업만 늘어난다.

![A prototype plane flies a real test course while she times it with a stopwatch and robots film and checklist the run; the terminal reads verify: pass, evidence: captured.](./images/verification.jpg)

## 앞부분에 종료 조건을 명시한다

첫 프롬프트에 완료의 의미를 어떤 말이든 맞는 말로 넣는다:

```text
/poteto-mode add json output to this command. text output stays byte-identical, the json parses, both run against the sample project. show me the evidence.
```

이제 에이전트는 만족시켜야 할 분위기가 아니라 실행할 수 있는 세 가지 검사를 가졌다. 답장이 오면 정확한 명령과 출력을 담고 있어야 한다. 검사를 실행할 수 없었다면 좋은 답장은 "inconclusive"라고 말한다. 증거 없는 확신에 찬 답장은 경고 신호이다.

변경에 검사를 맞춘다:

- CLI 변경은 실제 명령을 실행한다.
- UI 변경은 실행 중인 앱에서 변경된 흐름을 직접 밟는다. 참조와 픽셀 단위로 일치해야 할 때는 눈으로 판단하는 대신 [Visual parity 플레이북](../../skills/poteto-mode/playbooks/visual-parity.md)이 고정된 베이스라인에 대해 스크린샷을 diff한다.
- 파서나 마이그레이션은 저장된 입력을 다시 재생한다.
- 성능 변경은 전후 프로파일을 비교한다.
- 스토리지 변경은 쓴 값을 다시 읽는다.

증거는 직접 확인할 수 있는 산출물 형태로 요구한다: 실패하는 테스트와 그 뒤의 통과하는 테스트, 전후 영상, 트레이스, 스크린샷. 수정이 이미 병합되었다면 main에서 같은 검사를 다시 요구한다. 산출물은 그럴듯한 설명보다 낫다. 전체 실행을 다시 재생하지 않고도 반박할 수 있기 때문이다.

완전히 신뢰하지 못하는 작은 diff에는 [`/blast-radius`](../../skills/blast-radius/SKILL.md)가 다른 곳에 무엇을 깨뜨릴 수 있는지 찾는다. 변경을 안전하게 만드는 하나의 사실을 찾아내고, 주장으로가 아니라 코드를 실행해 그 사실을 증명한다.

<a id="vet-a-measured-number-with-benchmark-checklist"></a>
## `/benchmark-checklist`로 측정된 숫자를 검증한다

전후 숫자 하나는 우연히 틀리기 가장 쉬운 증거이다. 웜 캐시, 한쪽만 디버그 빌드, 혹은 측정 구간 안에서 실행되지 않은 작업이 각각 그럴듯한 속도 향상을 만들어낼 수 있다. 숫자를 보고하거나 반영하기 전에 입력한다:

```text
/benchmark-checklist vet the export speedup before it goes in the pr
```

[`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md)는 일곱 가지 질문을 던지고 각 항목에 실행 증거를 요구한다:

1. 이 숫자를 제한하는 것은 무엇이며, 왜 두 배가 아닌가?
2. 모든 쪽이 프로덕션에서 실행되는 방식대로 튜닝되어 실행되었는가?
3. 결과가 디스크 대역폭이나 코어 수 같은 물리적 한계를 깨뜨리는가?
4. 오류가 발생하거나 잘못된 출력이 있었는가?
5. 교대 실행에서 재현되는가, 중앙값과 범위는 어떠한가?
6. 사용자가 기다리는 경로에서 종단 간으로 의미가 있는가?
7. 작업이 실제로 측정 구간 안에서 일어났는가?

판정은 실행 횟수, 범위, 제한 요소와 함께 faster, slower, no measurable difference, inconclusive 중 하나로 돌아온다. 제한 요소를 지목할 수 없거나 한쪽이 튜닝 없이 실행되면 inconclusive라고 말한다. `/poteto-mode`는 이미 Perf issue와 Hillclimb 플레이북 안에서 체크리스트를 실행하므로, 그 밖에서 측정한 경우나 남의 숫자가 너무 좋아 보일 때 직접 입력한다. [Explain the Number 원칙](../../skills/principle-explain-the-number/SKILL.md)의 실제 형태이다.

<a id="create-a-project-verification-skill"></a>
## 프로젝트 검증 스킬을 만든다

위 UI 항목은 실제 요구사항을 숨기고 있다. 에이전트는 앱을 구동하는 스크립트화된 방법이 필요하다. 프로젝트에 있으면 좋다. 없으면 실행한다:

```text
/create-verification-skill
```

[`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md)은 당신이 아니라 저장소를 인터뷰한다. 사용자가 무엇을 만지는지, 앱이 로컬에서 어떻게 실행되는지, 무엇으로 구동할 수 있는지(기존 하네스를 우선하고, 없으면 브라우저와 CDP, PTY, 또는 일반 HTTP), 어떤 증거가 동작을 증명하는지, 두 인스턴스를 나란히 실행할 수 있는지를 파악한다. 코드가 답할 수 없는 것만 당신에게 묻는다.

현재 하네스·AGENTS가 정한 프로젝트 스킬 루트의 `verify-<app>/`에 쓴다. 정확한 Launch, Doctor, Drive, Evidence, Cleanup 섹션과 동봉 스크립트용 Helpers 섹션을 담은 에이전트용 지침, 그리고 앱이 하는 일과 각 기능이 동작함을 증명하는 결과를 색인하는 `features/` 아래 기능 맵이다. 스킬은 README 색인과 네 가지 필수 H2를 사용하는 기능별 파일 하나로 구성된 [실전 기능 맵 예제](../../skills/create-verification-skill/references/feature-map-example/)를 동봉한다. 넘기기 전에 생성기는 스킬을 종단 간으로 한 번 증명한다: 실행, doctor 검사, 한 기능 구동, 증거 수집, 정리, 그리고 정리가 끝난 뒤에도 증거가 살아있는지 확인. 그 증명이 실패하면 결과물을 사용하지 않는다.

그 뒤로는 "앱에서 검증하라"는 이 저장소에서 설정 대화 없이 어떤 에이전트든 실행할 수 있는 단계가 된다. 증거를 특정 형태로 원하면 프롬프트에서 지명한다:

```text
/poteto-mode build the bulk-archive action. use /verify-<app> to verify your changes and show me a video and screenshots as proof.
```

```text
/poteto-mode repro this with /verify-<app>. if it repros on main, fix it and show me a video as proof.
```

verify 스킬이 동작하면 [`/swarm`](../../skills/swarm/SKILL.md)이 기능 맵 항목별로 전체 검사를 나누어 결과를 모을 수 있다. 검증기 떼거리는 큰 표본에서 성능 향상을 확인하거나, PR 출하 전에 앱을 퍼징해 회귀를 찾기도 한다.

검증 스킬은 일회용이 아니라 인프라로 다룬다. 커밋해서 팀의 모든 사람과 모든 에이전트가 같은 방식으로 앱을 구동하게 한다. 그런 다음 [레버를 만든다](../../skills/principle-build-the-lever/SKILL.md). 에이전트가 앱 클릭용 일회성 스크립트를 계속 작성하면 스킬이 대신 호출하는 작은 제어 CLI를 요구한다. 에이전트는 토큰을 덜 쓰고, 매 실행이 재현 가능해진다. 에이전트가 잘 쓰는 CLI는 이런 특성을 가진다:

- 실제 일을 하는 몇 개의 조합 가능한 명령. 얇은 명령 다수가 아니다.
- 파괴적인 것에는 `--dry-run` 옵션.
- 기능을 한 번에 다 드러내지 않고 점진적으로 드러내는 서브커맨드.
- 대신 무엇을 해야 하는지 말해주는 오류 메시지.
- 풍부한 `--help` 텍스트.
- JSON 같은 기계 판독 가능 출력.

그 김에 개발 설정도 재현 가능하게 만든다: 시드 데이터, 테스트 사용자, 매번 같은 방식으로 환경을 올리는 하나의 명령.

## 검증 스킬을 정직하게 유지한다

앱은 변하고 기능 맵은 낡는다. 적어도 하루 한 번, 아무도 기억하지 않아도 되도록 예약 자동화에서 실행한다:

```text
/maintain-verification-skill
```

[`/maintain-verification-skill`](../../skills/maintain-verification-skill/SKILL.md)은 생성된 스킬을 감사한다: 기능별 읽기 전용 소스 판독기 하나씩 병렬로, 그 다음 매핑된 모든 기능을 구동하는 한 번의 실제 검사. 정확히 세 가지 결과 중 하나로 끝난다. `clean`은 전체 커버리지이며 출하할 것이 없다는 뜻이다. `changed`는 검증 스킬 자체 디렉터리에 국한된 검증된 수정 한 PR이라는 뜻이다. `blocked`는 차단 요소를 지목한다. 제품 코드는 절대 고치지 않는다. 실제 검사가 제품 회귀를 잡으면 문서 수정으로 숨기지 않고 회귀를 보고한다.

<a id="prove-a-property-with-a-formal-verification-skill"></a>
## 형식 검증 스킬로 속성을 증명한다

검증 스킬은 구동한 경로를 증명한다. 어떤 버그는 아무도 구동하지 않는 경로에 산다: 겹치는 두 재시도, 쓰기 도중 만료되는 락, 순서가 뒤바뀌어 도착하는 상태 변경. 테스트는 그런 경우에 좀처럼 닿지 않는다. 그런 버그가 비용이 큰 코드에는 실행한다:

```text
/create-formal-verification-skill
```

[`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md)은 코드에서 대상을 고른다: 코드가 약속하는 것 중 깨지면 사용자에게 해가 되고, 깨뜨리는 경우에 테스트가 좀처럼 닿지 않는 것. 검증하기 쉬운 대상이 아니라 가장 강한 대상을 고른다. 영역이나 버그를 지명하면 거기서 시작한다:

```text
/create-formal-verification-skill the job lease and retry logic. a job must never run twice at once.
```

질문이 도구를 고른다. 사건들이 나쁜 순서로 일어날 수 있는지는 설계의 작은 모델 위의 모델 검사기가 맞고, 어떤 언어에서든 그 용도의 기본값은 TLA+이다. 코드가 모든 입력에 대해 동작하는지는 코드 위에서 도는 검증기가 맞다. 해당 언어에서 도는 검증기가 없으면 에이전트는 그렇다고 말하고, 함수의 손수 작성 모델이 아니라 생성된 입력으로 실제 코드를 테스트한다. 모든 크기에서 성립해야 하는 속성은 증명이 필요할 수 있다. 에이전트는 어떤 도구를 골랐는지와 이유를 말한다.

하나의 속성을 검증하고 깨진 변형 코드에서 그 속성이 실패함을 보여준다. 실패하는 모습을 본 적 없는 검사는 아무것도 증명하지 않기 때문이다. 현재 코드가 이미 속성을 깨뜨리면 코드 용어로 된 짧은 단계 나열 형태의 반례를 얻는다. 속성은 명시된 대로 유지되므로 발견은 발견으로 남는다. 요구하지 않으면 제품 코드는 바뀌지 않는다.

다음 에이전트에게 변경이 검증된 코드에 닿는지, 한 명령으로 검사를 실행하는 법, 실제 버그와 모델링 오류를 구분하는 법을 알려주는 프로젝트 로컬 스킬을 쓴다. 넘기기 전에 생성기는 속성을 깨뜨리는 스크래치 변경에 그 스킬을 따라 한 번 실행하며, 검사가 이를 잡아야 한다. 인계 내용은 무엇이 어떤 도구와 범위로 검증되었는지, 검사가 무엇을 찾았는지, 무엇을 다루지 않는지를 말한다. 통과는 전체 시스템이 아니라 모델이나 범위에 대한 것이다.

스킬은 각 검사가 커버하는 코드와 검사가 코드와 마지막으로 일치한 커밋도 기록한다. 스킬을 건너뛰는 병합과 리팩터링은 검사가 사라진 코드의 설명 위에서 통과한 채 남을 수 있다. 그런 뒤에는 [`/maintain-formal-verification-skill`](../../skills/maintain-formal-verification-skill/SKILL.md)을 실행한다. 코드에서 검증을 갱신하고, 다시 실행하고, 각 갱신된 검사가 여전히 실패할 수 있음을 보여주며, 각 실패가 검증의 드리프트인지 코드의 버그인지를 알려준다.

## 상태를 상태차트로 보여준다

모델 용어의 반례는 당신을 납득시킨다. 동작을 소유한 PM이나 디자이너는 자기 용어로 보아야 한다. 실행한다:

```text
/statechart what the user sees when they edit a note offline
```

[`/statechart`](../../skills/statechart/SKILL.md)은 사용자가 보는 모습의 Mermaid 상태차트를 TLA+ 모델에서 생성하므로 그림과 검사된 모델이 어긋날 수 없다. 읽는 이의 규칙("you never see Synced while you're offline")이 불변식이 된다. 차트는 규칙을 깨뜨리는 각 상태를 표시하고, 보고서는 읽는 이의 말로 최단 경로를 준다. 인계 전에 에이전트는 각 버그 경로를 실제 코드에서 재현하므로 모델링 오류가 버그로 읽는 이에게 전달되지 않는다.

## PR을 연다

```text
/poteto-mode open the pr. small ordered commits, evidence in the description.
```

[Opening a PR 플레이북](../../skills/poteto-mode/playbooks/opening-a-pr.md)은 브랜치에서 작업하고, 작업을 작고 착륙 가능한 커밋들로 리베이스하고, diff를 정리하고, 1분 브리핑을 본문으로 쓰고, PR을 ready 상태로 연다. 쌓아 올린 후속이 커져 가는 브랜치보다 낫다.

## Babysit으로 PR을 병합 가능 상태까지 끌고 간다

열린 PR은 즉시 차단 요소를 모으기 시작한다. 검사가 실패하고, 리뷰어가 댓글을 달고, trunk가 움직인다. 그 소모전은 [Babysit 플레이북](../../skills/poteto-mode/playbooks/babysit.md)에 넘긴다:

```text
/poteto-mode babysit this pr. get it green.
```

Babysit은 PR을 지켜보며, GitHub에 번들된 watcher나 가능하면 Origin CLI로 차단 요소를 순서대로 처리한다: 충돌, 그 다음 리뷰 스레드, 그 다음 CI. 절대 리베이스나 강제 푸시를 하지 않는다. 충돌이나 낡은 베이스는 리베이스가 필요한 브랜치와 함께 당신에게 돌려준다. 댓글 분류는 회의적인데, 사람과 봇이 실제 발견과 잡음을 같은 목록에 올리기 때문이다. 실제 발견은 수정하고, 잡음은 반박 증거와 함께 스레드에 기각한다. 상태만 알고 싶으면 더 작게 물으면 Babysit은 루프를 시작하지 않고 답한다:

```text
/poteto-mode check on pr 123. anything outstanding?
```

Babysit은 병합 가능 상태에서 멈춘다. 전부 녹색이어도 절대 병합하지 않는데, 병합은 별개의 결정이기 때문이다.

## Shipping으로 스택을 착륙시킨다

녹색이 안전과 같지는 않다. 착륙할 준비가 되면 그렇게 말한다:

```text
/poteto-mode land the stack.
```

[Shipping 플레이북](../../skills/poteto-mode/playbooks/shipping.md)은 무엇을 arm하기 전에 각 PR을 독립적으로 검증한다. PR마다 새로운 에이전트 하나가 동작을 실제로 증명하며, 변경을 판단하는 에이전트는 그것을 작성한 에이전트가 절대 아니다. 그런 다음 Shipping은 바닥부터 연속된 검증 통과 구간만, 기본 GitHub나 가능하면 Origin CLI를 통해 한 번에 하나씩 착륙시키고, 사슬을 끊는 첫 PR을 보고한다. 미검증 PR 위에 있는 검증 통과 PR은 대기하는데, 병합하면 그 사이의 간격까지 함께 딸려 들어오기 때문이다.

다음: [잠든 사이에 일하기](./07-overnight.md).
