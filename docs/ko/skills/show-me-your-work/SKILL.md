---
name: show-me-your-work
description: "장시간 실행되거나 무인으로 도는 작업에 검토 가능한 결정 이력을 남긴다. 결정마다 한 행씩 적는 TSV 로그(무엇, 왜, 근거, 결과)이다. 기본은 로컬 보관이며, 검토자가 결과를 신뢰하는 데 이력이 필요할 때 커밋한다. /show-me-your-work, 자율 실행이나 다단계 실행, 또는 사람이 자리를 비운 뒤 검토하는 작업에 사용한다."
disable-model-invocation: true
---

# 작업을 보여준다

본문의 `docs/` 경로는 이 파일의 링크를 푼 실경로에서 `skills/` 바로 위를 기준으로 한다.

하나의 정본 로그(canonical log)를 유지한다.

## 형식

단일 TSV 파일이며, 결정마다 한 행이다. 셀은 한 줄로 둔다. 증거는 서술이 아니라 포인터이다.

깨끗한 로그를 시작하려면 `references/decision-log-template.tsv`(헤더 행)를 복사한다. 열은 다음과 같다.

- **ts.** ISO8601 타임스탬프이다.
- **phase.** 단계나 작업 흐름이다.
- **decision.** 선택하거나 수행한 내용이며, 한 줄이다.
- **why.** 이유를 평이한 말로 적는다. 원칙이 이끌었다면 전문 용어 태그가 아니라 평이하게 말한다.
- **evidence.** 그것을 증명하는 링크나 경로이다. 커밋 SHA, PR 번호, `file:line`, 또는 아티팩트, 트레이스, 스크린샷 경로이다. 문단은 절대 아니다.
- **result.** 결과나 술어(predicate) 상태이다. `tests green`, `reverted`, `pixel-diff 0`, `INCONCLUSIVE`, `open`.

예시이며, 검토자가 한눈에 읽도록 평이하게 썼다.

```
ts	phase	decision	why	evidence	result
2026-05-24T09:02:00Z	frame	counted the work first, about 100 components and roughly 75 hours	wanted to know the size before starting a long run	commit 3a9f1c2	found 5 things to sort out before starting
2026-05-24T09:40:00Z	harness	took screenshots of the old version before changing anything	so we can compare old against new and catch any visual change	scripts/snapshot.sh, baseline/	saved 120 reference screenshots
2026-05-24T11:15:00Z	widget	moved the widget styles over without changing how it looks	keep the change small and the result identical	commit 7c21e0a, pixel-diff 0	looks identical, tests pass
2026-05-24T12:30:00Z	widget	threw out a helper's work because its screenshots were blank	checked the real files instead of trusting its summary	worktree reset	reverted, tightened the instructions for next time
```

## 행을 기록한다

팀원에게 한 일을 말하듯 각 항목을 쓴다. 평이한 말과 구체적인 동작으로 쓰며, AI 말투나 추상적인 전문 용어를 쓰지 않는다(**unslop** 스킬이 로그 문장에도 적용된다).

헬퍼 `scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>`를 사용한다. `ts`를 찍고, 처음 쓸 때 헤더를 쓰며, 불필요한 탭과 개행을 제거하고, `=`, `+`, `-`, `@`로 시작하는 셀 앞에 작은따옴표 하나를 붙인다. 행을 덧붙이는 그냥 `printf`도 되지만, 셀이 생성되었거나 사용자가 준 문장에서 왔다면 같은 바이트에 주의한다.

결정 지점과 검사점(checkpoint)을 기록하며, 모든 동작을 기록하지 않는다. 선택한 갈래, 검증 결과와 함께 완료한 단위, 계기와 함께 적은 전환이나 되돌림, 드러난 차단, 고친 게이트가 대상이다. 루프 실행에서는 반복마다 한 행이다. 자명하고 사소한 것은 건너뛴다.

실행(run)은 나중 턴과 그 요약을 포함한 하나의 에이전트 대화이다. 이어받기(pickup), 교체된 에이전트, 새 채팅은 새 실행을 시작한다. 실행이 이미 행이 있는 로그에 추가할 때 그 첫 행의 단계는 `start`이며, 다른 실행의 `start` 행 뒤에 오는 그 첫 행도 마찬가지이다. 그러므로 나중 턴에 로그로 돌아오는 실행은 먼저 로그의 마지막 행들을 읽어 다른 실행이 그 사이에 썼는지 본다. `start` 행은 이 실행이 쓰지 않은 그 이전 행들의 `ts` 범위를 이름 짓고, 그 증거는 이 실행을 이름 짓는다(예: 에이전트 id). 단계 `start`는 그 외에는 무엇에도 쓰지 않는다.

## 위치

기본적으로 로그는 커밋하지 않는 작업 산출물이다. 작업 디렉터리의 `decisions.tsv`에 두며, 여러 작업이 동시에 실행될 때는 `.audit/<task-slug>.tsv`에 두고, git에 넣지 않는다.

작업이 야심 차서 검토자가 결과를 신뢰하는 데 이력이 필요할 때만 커밋한다.

## 규칙

- 추가만 한다(append-only). 잘못된 호출은 그것을 대체하는 새 행을 적는다. 이력을 절대 고치거나 지우지 않는다.
- 손으로 만든 일회성보다 커밋된 스크립트가 만든 증거를 선호한다(**encode-lessons-in-structure** 원칙 스킬).

## 트랜스크립트에 대해 로그를 감사한다

실행이 끝나고 돌려주기 전에 로그가 진실을 말했는지 확인한다. 현재 하네스·AGENTS에서 확인한 접근으로 이 실행의 트랜스크립트를 읽는다. 다른 프로젝트의 기록을 가로질러 찾지 않는다. 무관한 비공개 채팅을 읽게 된다. 트랜스크립트에 접근할 수 없으면 감사 공백을 보고하고 로그를 검증했다고 하지 않는다. 실제로 일어난 일에 대해 이 실행의 행들을 대조한다. 행들의 각 구간은 이 실행의 `start` 행 중 하나에서 시작하며, 이 실행이 로그를 만들었다면 첫 행에서 시작하고, 다른 실행의 다음 `start` 행에서 끝난다.

- 모든 행이 실제 결정이나 동작에 대응하는지 확인한다.
- 각 행의 증거가 해소되고 그 행이 주장하는 것을 보여주는지 확인한다.
- 작업을 빚었으나 기록되지 않은 갈래, 전환, 버린 접근은 빈틈이다. 추가한다.

이야기가 아니라 로그를 고친다. 감사는 행을 절대 고치거나 지우지 않으며, 지어낸 행도 마찬가지이다. 행이 실제 결정도 실제 동작도 기록하지 않았거나, 그 주장이나 증거가 틀렸다면, 실제로 일어난 일과 해소되는 포인터를 담은 대체 행을 추가한다. 이 감사는 이 실행 구간 밖의 행을 검사하지 않는다. 이 실행의 작업이 그중 하나가 틀렸음을 보여주면 잘못된 호출처럼 대체한다.

## 이력의 교차 모델 검토(cross-model review)

돌려주기 전에 `docs/harness/model-selection.md` 「값 선택」·「패널」에 따라 작업을 한 모델과 다른 벤더의 모델로 하위 에이전트를 띄운다. 자기 검토는 대체가 아니다. 그런 경로가 없으면 이 검토를 `NOT RUN`으로 보고한다. 하위 에이전트는 감사 이력과 실행 트랜스크립트를 읽고 사용자가 주의해야 할 것을 표시한다. 작업을 다시 하는 것이 아니라 차선이거나 위험한 것을 훑는 것이다. **poteto-mode** 스킬의 Subagents 섹션에 따라 각 하위 에이전트의 추론 수준을 작업에 맞게 고른다.

- 근거가 약하거나 없는 채 기록된 결정이다.
- 트랜스크립트에 증명 없이 건너뛰거나 했다고 주장한 검증 단계이다.
- 돌이켜보면 위험해 보이는 선택이다(시기상조, 범위 확장, 증상을 덮기).
- 대충 훑으면 사용자가 놓칠 빈틈이다.

이력을 남긴 실행의 모든 답글은 "Attention" 섹션으로 끝난다. 리뷰자의 모델을 자체 줄에 먼저 쓰고(`reviewed by <model>`), 각 지적이 특정 행이나 순간을 가리키게 나열한다. 모델을 관측하지 못했으면 `reviewed by UNVERIFIED`으로 쓰고, 검토를 하지 못했으면 `NOT RUN: <이유>`로 시작한다. "No flags"는 유효한 값이다. 모델 이름은 아니다.

## 이력 검토하기

위에서 아래로 읽고, 증거 포인터를 따라가며, 표본 검사한다. 커밋된 TSV는 GitHub이 표로 렌더링한다. `column -s$'\t' -t decisions.tsv`는 터미널에 렌더링한다.

## 이 스킬을 조합하기

다른 스킬은 감사 이력을 직접 만들지 말고 여기로 라우팅한다. 이름으로 참조하고 형식을 이 스킬이 소유하게 둔다. 열을 다시 서술하지 않는다.
