# 레시피와 함정

복사해 쓸 만한 프롬프트, 그리고 누구나 한 번씩 저지르는 실수를 다룬다. 자신의 경로와 종료 조건으로 바꿔 쓴다. 레시피는 의도적으로 격식을 갖추지 않는다. 실제로는 그렇게 입력하며, 스킬은 의도를 충분히 읽는다. `/<스킬>`은 Claude Code 구문이다. Codex는 `$<스킬>`, Hermes·Antigravity는 「〈스킬〉 스킬로 …」처럼 이름을 밝혀 요청하고, `/loop`는 호스트의 반복 실행 기능으로 바꾼다([활용 가이드 「설치·setup·첫 진입」](../harness/user-guide.md)).

![She tastes a finished dish while robots cook from a recipe box, with pinned cards reading /how, /tdd, and /loop above the counter.](./images/recipes.jpg)

## 낯선 서브시스템 이해하기

```text
use /how first to understand how this initialization works. then use /why to figure out why it broke recently.
```

동작 원리(mechanics)가 먼저고 내역(history)이 다음이다. 각 스킬의 보고는 검색한 출처를 밝히므로 답의 근거를 알 수 있다.

## 코드를 건드리기 전에 시끄러운 보고 다시 말하기

```text
/poteto-mode read this thread. restate the underlying issue in your own words, in plain english. don't change any code yet.
```

오독은 다시 말하는 단계에서 드러나며, 바로잡는 데 메시지 하나로 충분하다. 에이전트가 스스로 진술할 때까지 자신의 가설은 말하지 않는다. `/in-your-own-words`는 플레이북 없이 다시 말하기만 요청한다.

## 보내기 전에 프롬프트 다듬기

```text
/sharpen write the onboarding doc for the new billing service.
```

에이전트는 전문가라면 했을 일 중 당신이 요구하지 않은 것, 출발 삼을 원자료, 방법과 도구, 결과가 옳은지 확인하는 외부 검사를 가리킨다. 과제는 수행하지 않고 그에 맞게 고친 프롬프트를 돌려준다. 고친 문안이 옳게 읽히면 보낸다.

## 고르기 전에 프로토타입 만들기

```text
/poteto-mode prototype a few options for the settings layout. put them behind a switcher and send me screenshots of each.
```

설명 중에서 고르지 않고 동작하는 것 중에서 고른다. 에이전트는 진행 중에 레이아웃과 타이밍에 대한 질문을 스스로 해결한다.

## 확정된 설계를 계획으로 바꾸기

```text
/poteto-mode turn this design into a plan. small verifiable PRs, each with its own proof.
```

설계가 확정된 뒤에만 요청한다. 계획이 산출물이며, 실행할 플레이북을 지명한다.

## 설계에 대한 두 번째 의견 구하기

```text
ask /arena for a second opinion on this thread and our approach
```

현재 설계는 여러 후보 중 하나가 되며, 종합 결과는 패널이 더 나은 것을 찾았는지 기존 안을 확정했는지 알려준다. 뒤집기 비싼 설계에 비하면 비용이 적다.

## 독립된 조각을 병렬로 검사하기

```text
/swarm check every package under packages/ against its check.sh. one worker per package. one report.
```

각 워커가 하나의 패키지를 맡는다. 부모는 모든 조각을 기다렸다가 워커 덤프 그대로가 아니라 `PASS`, `ISSUES`, `BLOCKED` 중 하나의 보고서 하나로 돌려준다.

## 브랜치를 회의적으로 검토하기

```text
/interrogate the whole branch, but skeptically. don't change anything yet. no nitpicks unless it's an actual bug or regression in behavior.
```

수식어가 실제 역할을 한다. "don't change anything yet"은 읽기 전용을 유지하며, 자잘한 지적 금지 규칙은 잡음을 미리 걸러 확인된 발견이 시간을 쓸 만하게 만든다.

## 실패하는 테스트로 버그 고치기

```text
/poteto-mode repro the duplicate write first. if there's a cheap test path, /tdd it. then fix and rerun.
```

"if there's a cheap test path"가 중요하다. 깨지기 쉬운 목(mock)을 통한 테스트 강요는 실제 명령 실행보다 증명력이 떨어지며, 플레이북은 그렇게 말할 수 있다.

## 증명을 곁들여 보고 재현하고 고치기

```text
/poteto-mode repro this with /verify-<app>. if it repros on main, fix it and show me a video as proof.
```

"if it repros on main" 덕분에 버그가 이미 사라졌으면 실행을 일찍 멈춘다. 영상 덕분에 diff를 읽기 전에 수정 사항을 확인할 수 있다.

## 테스트가 좀처럼 닿지 않는 속성을 증명하기

```text
/create-formal-verification-skill the retry queue. a message must never be delivered twice.
```

명시된 범위 안의 모든 경우에 대해 검사한 속성 하나, 코드가 이미 속성을 깨뜨리면 코드의 용어로 적은 반례, 그 코드 변경마다 다음 에이전트가 실행하는 프로젝트 스킬을 얻는다.

## 숫자를 게시하기 전에 검증하기

```text
/benchmark-checklist vet this 40% speedup before it goes in the pr description
```

더 빠름, 더 느림, 측정 가능한 차이 없음, 판단 불가 중 하나를 얻으며, 실행 횟수와 범위, 숫자를 제한하는 요인을 함께 얻는다.

## 같은 실수 바로잡기 멈추기

```text
/correct agents keep adding new config flags without registering them in the schema
```

수정 사항은 아키텍처, 타입, 린트, 테스트 중 하나로 저장소에 반영되므로 다음 에이전트는 그 실수를 반복할 수 없다.

## 작업을 시작하지 않고 방법 묻기

```text
/poteto-help how do i get poteto-mode to stay on every turn?
```

답과 보낼 프롬프트, 출처 링크를 받는다. 그 프롬프트를 보내기 전까지는 아무것도 실행되지 않는다.

## 자리를 비운 동안 실행을 정직하게 유지하기

```text
im going to bed, keep going autonomously until every fixture passes. do not stop. keep a decision log i can audit in the morning.
```

전체 계약은 [오버나이트 페이지](./07-overnight.md)에 있다. 과제와 종료 조건이 이미 대화에 있으면 짧은 형태도 동작한다.

## 표류하는 실행 바로잡기

조향 프롬프트는 한 줄이다:

```text
i said the goal is to repro. i did not ask for a fix yet.
```

```text
apply prove it works. show me the real output, not the build log.
```

```text
/unslop that, no emdashes
```

말이 많이 필요하지 않다. 정확한 이름이 필요하며, [원칙 페이지](./08-principles.md)가 어휘다.

## 답을 평이한 말로 받기

```text
/bro
```

프롬프트 전체가 그것뿐이다. [`/bro`](../../skills/bro/SKILL.md)는 마지막 메시지를 사람끼리 말하듯 전문 용어 없이 더 짧게 다시 말한다. 답이 기술적으로 철저한데도 무슨 말인지 모르겠을 때 쓴다.

## 실행 중이던 대화에 복귀하기

```text
/ketchup
```

[`/ketchup`](../../skills/ketchup/SKILL.md)은 마지막 메시지 이후 바뀐 것을 평이한 말로 알려준 뒤, 당신의 결정을 기다리는 항목마다 선택지와 근거, 위험을 나열한다. 보고하는 동안 아무것도 바꾸지 않는다.

따라잡기를 영상으로 보려면 [`/ketchup-video`](../../skills/ketchup-video/SKILL.md)를 실행한다. 일어난 일을 자막이 달린 짧은 슬라이드 영상으로 보여주고, 당신의 결정을 기다리는 항목을 아래에 텍스트로 나열한다.

## 함정

- **프롬프트에 스킬 나열하기.** "use /architect then /arena then /interrogate"는 플레이북이 이미 정렬한 순서를 뒤바꾼다. 목표와 제약만 진술한다. 스킬은 기본값을 덮어쓸 때만 지명한다.
- **모호한 종료 조건.** "make it better"는 `/loop`가 검사할 것을 주지 않는다. 통과·실패를 판정할 수 있는 명령이나 산출물을 준다.
- **원인 가설부터 앞세우기.** 에이전트는 가리킨 곳을 검색한다. 문제를 먼저 다시 말하게 한 뒤 자신의 추측을 공유한다.
- **첫 설계 채택하기.** 한 번의 시도는 모델이 처음 떠올린 형태를 굳힌다. 프로토타입이나 `/architect`를 요청하고 근거를 보고 고른다.
- **추상적 계획 다듬기.** 코드 뒷받침 없는 계획에 대한 적대적 검토는 일어나지 않을 위험을 지어낸다. 프로토타입으로 열린 질문을 닫은 뒤 만들어진 것을 검토한다. 프로젝트나 [공통 검수](../../references/common/review.md#review-triggers) 「언제 받는가」가 계획 검수를 요구하면 그것을 따른다.
- **같은 파일 범위에서 병렬 에이전트 실행하기.** 서로 덮어쓰며, 누가 무엇을 바꿨는지 알 수 없게 된다. 호스트의 클라우드 에이전트로 실행하거나 에이전트마다 겹치지 않는 파일 범위를 준다.
- **루프를 신뢰하기 전에 반복하기.** 작업을 스스로 검증할 수 없는 루프는 검증 없는 작업을 더 빨리 만들 뿐이다. 검증 스킬을 먼저 동작하게 한다.
- **검증 안 된 숫자 신뢰하기.** 웜 캐시나 건너뛴 코드 경로가 가짜 속도 향상을 만들 수 있다. 숫자가 어디에든 나가기 전에 `/benchmark-checklist`를 실행한다.
- **같은 실수를 손으로 바로잡기.** 대화 속 바로잡기는 한 번의 실행에만 돕는다. `/correct`는 저장소를 고쳐 이후 실행이 반복하지 않게 한다.
- **보장 범위용으로 `/arena` 쓰기.** `/arena`는 하나의 설계나 코드 브리프를 반복한 뒤 기준을 고르고 좋은 부분을 이식한다. `/swarm`은 조각이나 선언된 경쟁 팔을 나누고 보고서 하나로 모은다.
- **모든 검토 의견을 받아들이기.** 봇과 사람 모두 실제 발견과 잡음을 한 목록에 적는다. `/interrogate`는 재실행으로 증명한 발견만 남기고 버린 것과 이유를 나열하며, 어느 쪽도 덮어쓸 수 있다.
- **`auto`를 모델 슬러그로 취급하기.** `auto`와 `inherit-parent`는 "부모의 모델을 상속한다"는 뜻이며 모델 슬러그가 아니다. 호스트마다 상속을 어떻게 넘기는지는 [모델 선택](../harness/model-selection.md) 「상속」이, 역할은 [설정](./01-setup.md)이 다룬다.
- **초록색 빌드로 성공 보고하기.** 빌드는 컴파일됨을 증명할 뿐이다. 실제 명령, 흐름, 저장된 값, 프로파일을 요구하고 답에 근거를 기대한다.
- **`SKILL.md`를 맨손으로 쓰기.** [스킬 작성 또는 수정 플레이북](../../skills/poteto-mode/playbooks/authoring-a-skill.md)을 거쳐 검증과 검토가 일어나게 한다.

가이드는 여기까지다. 건너뛰며 읽었다면 [설정](./01-setup.md)으로 돌아가 실제 과제 하나를 실행한다. 습관은 읽기가 아니라 사용에서 붙는다.

[가이드 목차](./README.md)로 돌아간다.
