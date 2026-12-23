# pustack

이 저장소는 [poteto](https://x.com/poteto)의 pstack 0.15.43(`cursor/plugins@93b916d4`)을 바탕으로 업그레이드한 수정본이다. Claude Code·Codex·Hermes·Antigravity에서 쓰며, 모델과 도구는 각 호스트가 허용하는 것을 쓴다. 이름 pustack은 두 진입 **p**oteto-mode와 **u**x-mode에서 왔다.

진입은 둘이다.

- **poteto-mode.** 개발을 맡는다. 작업을 플레이북에 맞추고, 원칙과 검증으로 코드를 더 적게, 더 높은 품질로 쓰게 한다. pstack의 이 중심은 그대로다.
- **ux-mode.** 새로 더한 UX 진입이다. UX 방향과 골격, 출시 스택으로 만든 화면, 디자인 시스템, 개발 인계, UX 검토·진단을 맡으며, `poteto-mode`와 따로 호출한다. UI 문구와 접근성은 `ux-copy`·`ux-accessibility`가 맡는다.

두 진입 아래에서 외부 방법 둘의 강점을 흡수해 pstack의 빈 곳을 보완했다.

- **EGM(Elephant-Goldfish Model).** 대상별 검수자·기준·필수 원자료를 갖춘 검수 방법이다. 실제로 읽는 원형 파일(검토자 역할, 기준, lite 질문)만 `vendor/egm/`에 수정 없이 두고, [공통 검수](./references/common/review.md)가 관점이 필요할 때 [EGM 연결](./integrations/review/egm.md)로 부른다. 새 진입 스킬은 없다.
- **Matt Pocock의 방법.** 의미 대조, 질문을 앞세운 요구 확정, 참조 설계, 검수 근거 분리를 별도 스택이 아니라 requirements·multi-phase-plan·공통 검수·글쓰기 지침 안에 흡수했다.

## 설치

[활용 가이드 「설치·setup·첫 진입」](./docs/harness/user-guide.md)대로 현재 호스트에 이 패키지를 연결한다. 이 패키지는 수정본이므로 상류의 `/add-plugin pstack`이나 Claude Code 마켓플레이스 설치·자동 업데이트로는 설치되지 않는다. 상류 버전을 받아들일 때의 영향·검사·복구는 [상류와 로컬 변경](./docs/upstream-and-patches.md)을 본다.

호스트마다 스킬 호출 구문이 다르다(Claude Code `/<이름>`, Codex `$<이름>`, Hermes·Antigravity는 이름을 밝힌 요청). 이 문서는 스킬을 `/이름`으로 적으므로 현재 호스트의 구문으로 바꿔 입력한다. Claude Code에서 `/setup-pustack`은 모델 선택을 `~/.claude/rules/pustack-models.md`에 쓴다.

## 시작하기

두 단계이다:

1. [`/setup-pustack`](./skills/setup-pustack/SKILL.md)을 실행해 프로젝트 AGENTS.md를 준비하고, 리즈닝 예산을 고르고, 원하는 모델을 선택한다.
2. 엄밀함이 필요한 작업을 할 때마다 [`/poteto-mode`](./skills/poteto-mode/SKILL.md)를 사용한다.

처음인가? [프로젝트 활용 가이드](./docs/harness/user-guide.md)에서 도입·전환·일상 작업·문제 해결을 시작한다. [pustack 가이드](./docs/guide/README.md)가 설정과 프롬프팅부터 검증과 오버나이트 실행까지 첫 실제 작업을 안내한다. 막히거나 어떤 스킬이 맞는지 모르겠으면 [`/poteto-help`](./skills/poteto-help/SKILL.md)에게 묻는다.

이것이 전부이다. 다른 스킬은 상황별로 사용하며, mode 스킬이 필요에 따라 대신 사용한다. 고정 기본 모델은 없다. 각 역할과 리뷰 패널의 모델·추론 수준은 [모델 선택](./docs/harness/model-selection.md) 「역할 값」·「값 선택」·「패널」대로 고른다. [`/setup-pustack`](./skills/setup-pustack/SKILL.md)이 역할 값을 변경한다.

## 사용법

작업 시작 시점에 [`/poteto-mode`](./skills/poteto-mode/SKILL.md)를 사용한다. 요청을 읽고 플레이북 집합에서 고른 뒤, 단계에 필요해지면 다른 스킬을 실행한다.

작업을 입력하기 전에 `/poteto-mode`를 호출한다. 그러면 호스트가 그 메시지에 스킬을 붙인다.

### 그냥 [`/poteto-mode`](./skills/poteto-mode/SKILL.md) 사용하기

이 스킬은 주요 지름길이다. 에이전트가 엄밀한 엔지니어링 작업을 하도록 해야 할 때마다 사용한다. 스물다섯 개의 플레이북과 함께 제공된다:

```
/poteto-mode this pr has a subtle bug where the scroll drifts every 750ms even when idle. repro
first, then fix and verify.
```

```
/poteto-mode i'm going to bed. land the stack even if ci flakes. i want everything merged by
morning.
```

<details>
<summary>스물다섯 개의 플레이북</summary>

| 플레이북 | 용도 |
|---|---|
| [requirements](./skills/poteto-mode/playbooks/requirements.md) | 목적·범위·수용 기준이 정해지지 않은 요청을 확정하고, 관리 분류와 계획 경로를 정한다. |
| [investigation](./skills/poteto-mode/playbooks/investigation.md) | 읽기 전용 질문이다. x가 어떻게 동작하는지, y가 왜 이런 방식으로 만들어졌는지, 확실한지. |
| [bug fix](./skills/poteto-mode/playbooks/bug-fix.md) | 결함을 재현하고, 원인을 규명하고, 런타임 증거와 함께 수정한다. |
| [perf](./skills/poteto-mode/playbooks/perf-issue.md) | 측정된 느려짐을 추적하고 베이스라인 대비 개선한다. |
| [hillclimb](./skills/poteto-mode/playbooks/hillclimb.md) | 목표 대비 하나의 지표를 지속적이고 과학적으로 개선하며, 전후 측정과 채택된 승리당 하나의 커밋으로 가설을 반복한다. |
| [runtime forensics](./skills/poteto-mode/playbooks/runtime-forensics.md) | 계측에서 라이브 증상(누수, idle-cpu 스핀, 글리치)을 진단한다. |
| [trace forensics](./skills/poteto-mode/playbooks/trace-forensics.md) | 캡처한 프로파일링 산출물(cpuprofile, trace, spindump, heap snapshot)을 진단한다. |
| [feature](./skills/poteto-mode/playbooks/feature.md) | 명명된 데이터 형태에서 출발해 새로 만들거나 변경된 동작을 구축한다. |
| [refactoring](./skills/poteto-mode/playbooks/refactoring.md) | 구조나 형태에 대한 동작 보존 변경이다. |
| [prototype](./skills/poteto-mode/playbooks/prototype.md) | 설계나 동작 결정을 저렴하게 내리거나, 관찰을 통해 경험적 분기를 확정하기 위한 일회용 스케치이다. |
| [visual parity](./skills/poteto-mode/playbooks/visual-parity.md) | 두 구현 사이의 픽셀 정확 UI 동등성이다. |
| [ui conformance](./skills/poteto-mode/playbooks/ui-conformance.md) | ux-mode의 화면별 정의·DS·승인 화면대로 구현됐는지 대조한다. |
| [authoring a skill](./skills/poteto-mode/playbooks/authoring-a-skill.md) | SKILL.md를 작성하거나 편집한다. |
| [eval](./skills/poteto-mode/playbooks/eval.md) | 스킬이나 프롬프트 변경이 에이전트 동작에 미치는 영향을 블라인드로 테스트한다. |
| [babysit](./skills/poteto-mode/playbooks/babysit.md) | PR이나 스택을 병합 준비 상태로 이끈다: 충돌, 리뷰 스레드, ci. |
| [shipping](./skills/poteto-mode/playbooks/shipping.md) | 그린 스택을 독립적으로 검증한 뒤, 기본적으로 GitHub를 통해, 가능하면 origin을 통해 검증된 연속 구간을 아래에서 위로 착륙시킨다. |
| [autonomous run](./skills/poteto-mode/playbooks/autonomous-run.md) | 긴 작업을 중단 없이 완료까지 이끈다. |
| [autopilot-full](./skills/poteto-mode/playbooks/autopilot-full.md) | PR당 한 명의 소유자로 독립적인 PR들을 병합까지 실행한다. swarm이 코드 준비 완료 head를 검증하고, 패치에 대한 이후의 모든 변경은 새로운 검사를 받는다. |
| [autopilot-stack](./skills/poteto-mode/playbooks/autopilot-stack.md) | 병합 없는 autopilot-full이다. 운영자가 검토하고 착륙시킬 PR들을 빌드하고 검증하며, 구축 대상이 되는 PR 위에만 PR을 쌓는다. |
| [session pickup](./skills/poteto-mode/playbooks/session-pickup.md) | 이전 에이전트의 진행 중 작업을 재개하거나 인계받는다. |
| [pause safely](./skills/poteto-mode/playbooks/pause-safely.md) | 나중에 재개할 수 있도록 진행 중 작업을 깔끔하게 중단한다. |
| [multi-phase plan](./skills/poteto-mode/playbooks/multi-phase-plan.md) | 단계나 스택된 PR에 걸친 작업이다. |
| [wbs](./skills/poteto-mode/playbooks/wbs.md) | 나란히 진행하는 여러 Epic의 순서, 기간, 날짜를 정하고 한눈에 보는 HTML을 만든다. |
| [worktree cleanup](./skills/poteto-mode/playbooks/worktree-cleanup.md) | 안전 게이트 하에 병합되거나 버려진 worktree와 오래된 ios 시뮬레이터를 정리하여 디스크를 회수한다. |
| [opening a PR](./skills/poteto-mode/playbooks/opening-a-pr.md) | 컨벤셔널 커밋 제목과 브리핑 스타일 본문으로 작고 순서 있는 커밋들에서 준비된 PR을 연다. |

</details>



호출되면 다음과 같이 동작한다:

1. 작업을 [플레이북](./skills/poteto-mode/playbooks/)에 매칭하고, 첫 항목들이 그 단계들을 문자 그대로 복사한 할 일 목록을 연다.
2. 단계가 실행되면 다른 스킬로 라우팅한다.
3. 소비자와 유지보수자를 염두에 둔 unslop된 답장을 작성한다.

전체 규칙과 플레이북은 [`skills/poteto-mode/SKILL.md`](./skills/poteto-mode/SKILL.md)에 있다.

[`/poteto-mode`](./skills/poteto-mode/SKILL.md)를 턴에 걸쳐 켜진 채로 두려면, 호스트에 스킬을 대화 내내 유지하는 기능이 있으면 그것으로 시작한다. 없으면 새 작업마다 `/poteto-mode`로 시작한다. 일반 호출은 하나의 메시지에만 붙인다.

[`/poteto-mode`](./skills/poteto-mode/SKILL.md)는 호스트의 반복 실행 기능과 매우 잘 동작한다. 엄밀함을 희생하지 않고 에이전트를 여러 시간 동안 일하게 할 수 있다.

## 스킬

[`/poteto-mode`](./skills/poteto-mode/SKILL.md)는 단계에 필요해지면 이들 대부분을 대신 실행한다(`why`, `architect`, `arena`, `swarm`, `interrogate`, `deslop`, `unslop`, `no-comments`, `technical-writing`, `tdd`, 그리고 원칙들). 아래 표는 하나를 직접 쓰고 싶을 때를 위한 것이다:

```
/how do we cancel runs? do we have an n+1 when we look up every run to cancel?
```

```
/interrogate review this pr.
```

<details>
<summary>모든 스킬</summary>

| 스킬 | 사용 시점 |
|---|---|
| [`/poteto-mode`](./skills/poteto-mode/SKILL.md) | 자명하지 않은 작업의 기본 진입점이다. |
| [`/poteto-help`](./skills/poteto-help/SKILL.md) | pustack이 처음이거나, 어떤 스킬, 플레이북, 원칙이 맞는지 모르겠다. 무엇을 하려는지 파악하고, 그 부분을 답한 뒤, 입력할 프롬프트를 건넨다. `/poteto-help`를 입력했을 때만 실행된다. |
| [`/in-your-own-words`](./skills/in-your-own-words/SKILL.md) | 에이전트가 시작 전에 목표와 문제를 되받아 말해주길 원한다. `/in-your-own-words`를 입력했을 때만 실행된다. |
| [`/sharpen`](./skills/sharpen/SKILL.md) | 보내기 전에 프롬프트를 더 크게가 아니라 더 깊게 만들고 싶다: 최고 전문가라면 했을 일 중 당신이 요구하지 않은 것, 그들이 출발할 원재료, 그들의 방법과 도구, 결과가 옳다는 외부 검사. 실험으로 정할 수 있는 선택은 프로토타이핑하도록 요구하고 제품과 선호 선택은 너에게 남기는 다시 쓴 프롬프트를 돌려준다. 작업을 수행하지 않는다. `/sharpen`을 입력했을 때만 실행된다. |
| [`/how`](./skills/how/SKILL.md) | 서브시스템이 어떻게 동작하는지 둘러보기를 원한다. |
| [`/why`](./skills/why/SKILL.md) | 무언가가 왜 이런 방식으로 만들어졌는지 알고 싶다. 코드가 아니라 기록에서 답한다: 그것을 도입한 커밋과 PR 논의, 이후의 각 변경, 그리고 그 흔적이 엷을 때의 다른 출처. 저자가 쓴 것을 인용하고, 자신의 추론을 표시하며, 기록이 답하지 않는 것을 말한다. |
| [`/recall`](./skills/recall/SKILL.md) | 작업을 시작하거나 재개하면서 자신의 채팅 기록과 공유 기록에서 주제에 대한 최근 컨텍스트를 다시 구축해 타이트한 현재 상태 브리프로 돌려받길 원한다. |
| [`/ketchup`](./skills/ketchup/SKILL.md) | 마지막 메시지 이후 이 채팅에서 바뀐 것을 평이한 말과 작은 시각물로 알고 싶으며, 너를 기다리는 모든 항목이 답장만으로 결정 가능하게 나열되며, 그 때문에 답장이 길어져도 된다. |
| [`/ketchup-video`](./skills/ketchup-video/SKILL.md) | `/ketchup` 따라잡기를 자막 있는 짧은 슬라이드 영상으로 보고 싶으며, 너를 기다리는 결정들은 그 아래 텍스트로 제공된다. |
| [`/blast-radius`](./skills/blast-radius/SKILL.md) | 작아 보이는 변경이 또 무엇을 깨뜨릴 수 있는지 알고 싶으며, 안전하다는 한 가지 사실을 주장이 아니라 실행 코드로 증명한다. |
| [`/architect`](./skills/architect/SKILL.md) | 함수 경계를 넘는 코드를 쓰기 전에 호출자의 사용법, 타입, 모듈 형태를 먼저 확정하고 싶다. |
| [`/arena`](./skills/arena/SKILL.md) | 같은 것을 N개의 병렬 시도로 하고 각자의 가장 좋은 부분을 가져가고 싶다. |
| [`/swarm`](./skills/swarm/SKILL.md) | 서로 다른 조각이나 경주에 N개의 병렬 워커를 두고 하나의 집계 보고서를 받고 싶다. |
| [`/interrogate`](./skills/interrogate/SKILL.md) | diff가 있고 이를 깨뜨리려고 서로 다른 모델들을 붙이고, 실행이 증명한 발견만 남기고 싶다. |
| [`/automate-me`](./skills/automate-me/SKILL.md) | 실제로 일한 방식에서 초안된 너만의 `-mode` 스킬을 원한다. |
| [`/setup-pustack`](./skills/setup-pustack/SKILL.md) | 프로젝트 AGENTS.md를 준비하고 pustack이 역할별로 사용할 모델을 고르고 싶다. AGENTS를 작성·보완하고, 모델을 감지해 구성 규칙을 쓴다. |
| [`/reflect`](./skills/reflect/SKILL.md) | 긴 작업이 착륙했고 레시피를 스킬 편집으로 남기고 싶다. |
| [`/correct`](./skills/correct/SKILL.md) | 에이전트에게 같은 실수를 계속 고쳐준다. 기록에서 실수 유형을 캐내고, 동작하는 가장 높은 수준에서 각각 수정한다(아키텍처, 다음 타입, lint, ci, 다음 테스트, 문서가 마지막). 각 규칙과 그것을 강제하는 것을 짝지은 표를 유지한다. |
| [`/teach`](./skills/teach/SKILL.md) | 변경이나 서브시스템을 요약이 아니라 실제로 이해하고 싶다. how + why를 실행하고 하나의 평이한 설명을 엮으며, 다이어그램 하나씩 쌓아 올린다. |
| [`/tdd`](./skills/tdd/SKILL.md) | 버그를 수정하는데 저렴한 로컬 테스트 경로가 있다. 먼저 실패하는 테스트를 쓰고 다음 수정한다. |
| [`/benchmark-checklist`](./skills/benchmark-checklist/SKILL.md) | 벤치마크를 실행했거나 속도 향상이나 회귀를 측정했다. 보고하거나 행동하기 전에 수치(리미터, 튜닝, 오차, 반복 실행, 종단 관련성)를 검증한다. |
| [`/no-comments`](./skills/no-comments/SKILL.md) | 리뷰 전에 주석을 제거한다. Comment Sicko를 생성하고, 채택된 발견을 수정하며, 주장된 제약에 대한 인코딩을 제안한다. |
| [`/typescript-best-practices`](./skills/typescript-best-practices/SKILL.md) | TypeScript를 읽거나 편집한다. 타입 시스템 규율 원칙을 구문에 접지한다. |
| [`/figure-it-out`](./skills/figure-it-out/SKILL.md) | 맞는 번들 플레이북이 없다. 작업에 대한 엄밀하고 감사 가능한 플레이북을 설계한다. |
| [`/show-me-your-work`](./skills/show-me-your-work/SKILL.md) | 검토 가능한 결정 흔적을 원한다. 커밋할 수 있는 TSV에 결정을 기록한다. |
| [`/create-verification-skill`](./skills/create-verification-skill/SKILL.md) | 프로젝트에 앱 동작을 증명할 스크립트 수단이 없다. 어떤 언어나 플랫폼이든 기능 맵과 함께 프로젝트 로컬 verify 스킬을 생성한다. |
| [`/maintain-verification-skill`](./skills/maintain-verification-skill/SKILL.md) | verify 스킬의 기능 맵이 앱에서 어긋났다. 소스 웨이브와 한 번의 라이브 패스로, 증명된 수정 사항의 최대 하나의 PR이다. |
| [`/create-formal-verification-skill`](./skills/create-formal-verification-skill/SKILL.md) | 테스트가 경주, 재시도, 상태 기계, 파서, unsafe 코드를 깨뜨리는 경우에 닿지 못한다. 맞는 도구로 하나의 속성을 검증하고 모든 변경마다 다시 검사할 프로젝트 로컬 스킬을 생성한다. |
| [`/maintain-formal-verification-skill`](./skills/maintain-formal-verification-skill/SKILL.md) | 형식 검증이 다루는 코드가 마지막 검사 이후 변경되었다. 코드에 맞게 모델, 하네스(harness), 속성을 업데이트하고 다시 실행한 뒤, 각 실패가 검증의 표류인지 코드의 버그인지 말한다. |
| [`/statechart`](./skills/statechart/SKILL.md) | 동작의 소유자가 스펙을 읽는 게 아니라 보아야 한다. tla+ 모델을 검사하고, 사용자가 보는 것을 mermaid 상태차트로 그리며, 규칙을 깨는 각 상태를 표시하고, 각각에 이르는 최단 경로를 제공한다. |
| [`/deslop`](./skills/deslop/SKILL.md) | 커밋 전에 코드를 다듬는다. diff에서 AI 군더더기를 걷어 낸다. |
| [`/unslop`](./skills/unslop/SKILL.md) | 글을 다듬는다. AI 티를 제거한다. |
| [`/bro`](./skills/bro/SKILL.md) | 마지막 메시지를 전문 용어 없이 평이한 사람의 말로 다시 말해주길 원한다. |
| [`/technical-writing`](./skills/technical-writing/SKILL.md) | 문서, RFC, readme, PR 설명, 커밋 메시지를 위한 계층 문서 표준(Diátaxis + Google developer style + STE + Global English)이다. |

</details>



### 예시

대부분 작업 시작 시점에 [`/poteto-mode`](./skills/poteto-mode/SKILL.md)를 입력하고 플레이북으로 라우팅되게 둔다. 다른 스킬은 단계에 필요해지면 실행된다. 몇 개는 직접 집어 든다.


<details>
<summary>모든 예시</summary>

```
bug fix:           /poteto-mode this pr has a subtle bug where the scroll drifts every 750ms even
                   when idle. repro first, then fix and verify.
perf:              /poteto-mode a big list takes a second or two to load even though we virtualize.
                   run a cpu trace and tell me why.
feature:           /poteto-mode build a small feature behind a feature flag. verify it really works.
prototype:         /poteto-mode build two prototypes of the markdown renderer so we can compare.
                   spawn an agent for each.
multi-phase:       /poteto-mode open source these skills as a plugin. nothing internal leaks, work
                   in a temp dir, show me the dependency graph first.
overnight run:     /poteto-mode i'm going to bed. land the stack even if ci flakes. i want
                   everything merged by morning.
babysit:           /poteto-mode check on pr 123. anything outstanding?
visual parity:     /poteto-mode the row spacing is too tall when this flag is on. the second image
                   is correct. repro and fix until it matches.
figure it out:     /poteto-mode i'm stepping away. migrate every caller from the synchronous store
                   to the new async one, keeping behavior identical. i want to trust it was done
                   right when i'm back.
how:               /how do we cancel runs? do we have an n+1 when we look up every run to cancel?
why:               /why is this feature flag not on yet?
architect:         design this instrumentation to be high signal with no false positives. /architect
                   this first.
arena:             /arena take my prompt to the arena verbatim. i want to compare their proposals
                   with yours.
swarm:             /swarm check every package under packages/ against its check.sh. one worker per
                   package. one report.
interrogate:       /interrogate review this pr.
tdd:               /tdd implement
unslop:            can we unslop and tighten the new changes?
reflect:           /reflect that took too long. capture what we learned so the next run doesn't
                   repeat it.
correct:           /correct
show-me-your-work: /show-me-your-work keep a decision trail i can review when i'm back.
automate-me:       /automate-me
help:              /poteto-help which skill should i use to review this branch?
```

</details>

## `poteto-agent`와 Comment Sicko 서브에이전트

[`/poteto-mode`](./skills/poteto-mode/SKILL.md)는 그것을 받은 채팅에서 실행된다. 그 채팅이 플레이북, 할 일 목록, 모든 서브에이전트 스폰을 소유한다.

pustack은 실행 중에 생성되는 위임을 위한 래퍼로 [`poteto-agent`](./agents/poteto-agent.md)도 제공한다. 작업을 하기 전에 인라인 principles 인덱스 포함하여 `poteto-mode`를 전문으로 읽는다. 일반 목적 서브에이전트로 대체하면 해당 읽기를 건너뛰고 표류한다. `poteto-agent`가 등록되지 않은 호스트에서는 일반 서브에이전트에 `agents/poteto-agent.md`를 읽게 한다. 플레이북 자체를 실행하려고 `poteto-agent`를 생성하지 않는다.

[`/poteto-mode`](./skills/poteto-mode/SKILL.md)와 [`poteto-agent`](./agents/poteto-agent.md)는 같은 래퍼를 경유한다.

pustack은 [Comment Sicko](./agents/comment-sicko.md)도 제공하며, `comment-sicko` 에이전트로 사용 가능한 읽기 전용 주석 리뷰어이다. 등록되지 않은 호스트에서는 일반 서브에이전트에 `agents/comment-sicko.md`를 읽게 한다. 보통 직접이 아니라 [`/no-comments`](./skills/no-comments/SKILL.md)를 통해 호출한다.

## 원칙

스물네 개의 짧은 스킬이며, 원칙당 하나이다. `poteto-mode`가 그것들을 인라인으로 인덱싱하고 작업 시작 시점에 그 인덱스를 읽는다. 독립 파일이 있는 이유는 다른 스킬이 원칙을 이름으로 참조할 수 있게 하고, 인덱스가 각각의 전체 규칙을 가리킬 수 있게 하기 위해서이다.

<details>
<summary>스물네 개의 원칙 모두</summary>

| 원칙 | 그룹 | 규칙 |
|---|---|---|
| [laziness-protocol](./skills/principle-laziness-protocol/SKILL.md) | core | 삭제와 문제를 해결하는 가장 작은 변경을 선호한다. |
| [foundational-thinking](./skills/principle-foundational-thinking/SKILL.md) | core | 논리를 쓰기 전에 적용한다: 핵심 타입과 자료구조 선택, 스캐폴드 대 기능 작업 순서 정하기, 동시 행위자들이 무엇을 공유하는지 묻기. 자료구조를 올바르게 잡으면 하류 코드가 자명해진다. |
| [redesign-from-first-principles](./skills/principle-redesign-from-first-principles/SKILL.md) | core | 덧붙이지 말고, 요구사항이 첫날부터 기초 가정이었던 것처럼 재설계한다. |
| [attack-the-premise](./skills/principle-attack-the-premise/SKILL.md) | core | 하나의 전제를 공유하는 두 개 이상의 수정이 같은 게이트에서 실패했을 때 적용한다. 그 전제를 가정하는 또 다른 수정을 쓰기 전에 전제를 적고 직접 테스트한다. |
| [subtract-before-you-add](./skills/principle-subtract-before-you-add/SKILL.md) | core | 죽은 하중, 중복 검증기, 스텁 참조를 먼저 제거한 뒤, 더 단순한 기반 위에 구축한다. |
| [minimize-reader-load](./skills/principle-minimize-reader-load/SKILL.md) | core | 질문과 답 사이의 층과 독자 머릿속의 숨은 상태를 센다. 호출자가 하나인 래퍼를 접고 가변 범위를 줄인다. |
| [outcome-oriented-execution](./skills/principle-outcome-oriented-execution/SKILL.md) | core | 명시적 단계 경계가 있는 계획된 다시 쓰기와 마이그레이션 중에 적용한다. 목표 아키텍처로 수렴한다. 일회용 호환 코드로 매끄러운 중간 상태를 유지하지 않는다. |
| [experience-first](./skills/principle-experience-first/SKILL.md) | core | 구현 편의보다 사용자 기쁨을 선택한다. 거친 기능을 많이 내기보다 다듬은 기능을 적게 낸다. |
| [exhaust-the-design-space](./skills/principle-exhaust-the-design-space/SKILL.md) | core | 확정하기 전에 보통 2-3개의 경쟁 프로토타입을 만들어 나란히 비교한다. |
| [build-the-lever](./skills/principle-build-the-lever/SKILL.md) | core | 실제 반복이나 절감이 있는 작업에 적용한다: 편집, 마이그레이션, 분석, 검사. 기존 도구를 먼저 쓰고, 만들고 유지하는 비용보다 이득이 크면 손으로 하지 말고 그것을 수행하거나 증명하는 도구(코드모드, 스크립트, 생성기, 또는 서브에이전트가 따르는 스킬)를 만든다. 도구는 리뷰어가 다시 실행할 수 있는 산출물이다. |
| [model-the-domain](./skills/principle-model-the-domain/SKILL.md) | architecture | 흩어진 조건문 대신 구조에 도메인을 인코딩한다. |
| [boundary-discipline](./skills/principle-boundary-discipline/SKILL.md) | architecture | 시스템 경계(CLI, config, network, external APIs)에 가드를 집중한다. 내부 타입을 신뢰하고 비즈니스 논리를 순수 함수에 둔다. |
| [type-system-discipline](./skills/principle-type-system-discipline/SKILL.md) | architecture | 불가능한 상태를 표현 불가능하게 만들고, 의미 원시값에 브랜드를 붙이며, 경계에서 외부 데이터를 파싱하고, 변형을 빠짐없이 다루며, 권위 있는 스키마에서 도출한다. |
| [make-operations-idempotent](./skills/principle-make-operations-idempotent/SKILL.md) | architecture | 부분적인 이전 실행과 무관하게 같은 최종 상태로 수렴한다. |
| [migrate-callers-then-delete-legacy-apis](./skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | architecture | 호환 층을 유지하지 말고 같은 웨이브에서 호출자를 이주시키고 구 API를 삭제한다. |
| [separate-before-serializing-shared-state](./skills/principle-separate-before-serializing-shared-state/SKILL.md) | architecture | 먼저 공유를 제거한다. 하나의 공유 작성자가 진짜 불변식일 때만 구조적으로 직렬화한다. |
| [prove-it-works](./skills/principle-prove-it-works/SKILL.md) | verification | 작업을 마친 뒤 완료를 선언하기 전에 적용한다. 대리, 자기 보고, 'it compiles.'가 아니라 실제 산출물(기능 실행, 실제 값 읽기, diff 검사)에 대해 검증한다. |
| [fix-root-causes](./skills/principle-fix-root-causes/SKILL.md) | verification | 각 증상을 시스템이 처음 잘못된 지점까지 추적해 거기서 수정한다. 가드는 그것이 다루는 상태가 정당할 때만 수정이다. |
| [sequence-verifiable-units](./skills/principle-sequence-verifiable-units/SKILL.md) | verification | 다단계 작업(스윕, 마이그레이션, 유사 편집의 실행)과 커밋과 PR을 쌓는 방식에 적용한다. 작업을 각각 검증 가능한 상태로 끝나는 작은 단위로 나누고, 다음 전에 각각을 검사하며, 순서 자체가 리뷰어에게 증명되도록 전달 순서를 정한다. |
| [test-behavior-not-implementation](./skills/principle-test-behavior-not-implementation/SKILL.md) | verification | 테스트를 쓰거나 변경하거나 유지할 때 적용한다. 코드 사용자가 관찰할 수 있는 것을 단언하여, 그 동작이 깨지면 실패하고 내부만 바뀌면 계속 통과하게 한다. |
| [explain-the-number](./skills/principle-explain-the-number/SKILL.md) | verification | 측정한 수치를 신뢰하거나 보고하거나 행동하기 전에 적용한다: 속도 향상, 회귀, 처리량, 지연, eval 결과. 그것을 제한하는 것을 찾고, 생각한 작업이 아닌 다른 것을 쟀을 가능성을 배제한다. |
| [guard-the-context-window](./skills/principle-guard-the-context-window/SKILL.md) | delegation | 대량은 서브에이전트로 라우팅한다. 원시 페이로드가 아니라 요약을 메인 스레드에 둔다. |
| [never-block-on-the-human](./skills/principle-never-block-on-the-human/SKILL.md) | delegation | 자기 층의 결정은 진행하고, 결과를 제시하고, 인간이 사후에 경로를 수정하게 한다. 자기 층 밖의 결정은 소유자에게 반환한다. 되돌릴 수 없는 동작에 대해서만 확인을 남겨둔다. |
| [encode-lessons-in-structure](./skills/principle-encode-lessons-in-structure/SKILL.md) | meta | 더 많은 텍스트 대신 규칙을 lint, 메타데이터 플래그, 런타임 검사, 스크립트로 인코딩한다. |

</details>

## 여기에 포함되지 않은 것

`poteto-mode`가 쓸 수 있지만 번들로 제공하지 않는 몇 가지가 있다. 현재 하네스에 있을 때만 쓰며, 없을 때 할 일은 [`poteto-mode`](./skills/poteto-mode/SKILL.md)가 정한다:

- 실제 표면을 조작하는 UI·CLI 제어 도구. 없으면 프로젝트의 `verify-*` 스킬을 쓴다.
- 호스트마다 다른 스킬 작성 도구. 호스트에 PR을 지켜보는 자체 기능이 있어도 `poteto-mode` 안에서는 PR 상태 요청이 대신 [babysit 플레이북](./skills/poteto-mode/playbooks/babysit.md)으로 간다.

## 계획 스킬은 왜 없는가?

호스트의 계획 모드가 pustack과 함께 동작한다. 하지만 개인적으로는 계획을 믿지 않는다. 최고의 스펙은 코드이다. 계획을 만들고 싶다면 [`/poteto-mode`](./skills/poteto-mode/SKILL.md)가 다루지만, 기본값은 아니다. 여러 Epic을 나란히 진행할 때의 순서와 날짜는 [WBS 플레이북](./skills/poteto-mode/playbooks/wbs.md)이 맡는다. 목적·범위·수용을 정하는 일은 [Requirements 플레이북](./skills/poteto-mode/playbooks/requirements.md)이, 계획 분류와 양식은 [planning](./references/common/planning.md)이 맡는다.

## 너의 것으로 만들기

`poteto-mode`는 나의 스타일이다. 너는 정확히 그것을 원하지 않을 수 있다.

[`/automate-me`](./skills/automate-me/SKILL.md)를 입력한다. 최근 트랜스크립트를 캐내어 실제 일한 방식에서 `<your-name>-mode` 스킬을 초안하고, 아래에서는 pustack을 경유해 라우팅한다. pustack을 기반으로 유지하고 `poteto-mode`와 나란히 너만의 라우팅 스킬을 갖게 된다.

모델도 구성 가능하다. [`/setup-pustack`](./skills/setup-pustack/SKILL.md)을 입력한다. 접근 가능한 모델을 감지하고 각 역할(코드, 내용이 확정된 글쓰기, 리뷰 패널)을 모델에 매핑하는 작은 규칙을 쓴다(Claude Code의 `~/.claude/rules/pustack-models.md`, 다른 호스트에는 없다). 모든 스킬이 그것을 읽고 규칙이 없으면 [모델 선택](./docs/harness/model-selection.md) 「값 선택」대로 고르므로, 원하는 것만 재정의한다.

## 자동화

pustack은 자동화 팩을 제공하지 않는다. 호스트가 예약이나 이벤트로 실행을 시작할 수 있으면, 각 실행에 종료 조건을 담은 `/poteto-mode` 프롬프트를 준다. 그런 라인을 믿을 수 있게 지키는 규칙은 [가이드 7장](./docs/guide/07-overnight.md#let-loops-start-themselves)에 있다.

## 라이선스

pustack의 코드와 직접 쓴 글은 MIT다. 제3자 자료에는 각자의 조건이 적용된다. 애플 Human Interface Guidelines의 원문은 Apple Inc. 소유이며 MIT 적용 대상이 아니다. [NOTICE](./NOTICE.md)를 본다.
