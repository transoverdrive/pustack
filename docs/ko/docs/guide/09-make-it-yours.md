# 내 것으로 만든다

poteto-mode는 한 사람의 스타일이다. 그 아래의 플레이북, 라우팅, 모델 역할은 당신의 스타일에도 똑같이 잘 맞는다. 이 페이지는 개인 모드 생성, 세션의 교훈 수집, 에이전트가 실수를 반복하지 않도록 저장소 고치기, 집중된 스킬 작성, 그리고 신뢰하기 전 스킬 변경 테스트를 다룬다.

생각보다 작게 시작한다. 첫날부터 많은 스킬이 필요하지 않으며, 이 패키지 전체도 필요하지 않다. 소박하게 프롬프트하고, 에이전트가 실패하는 지점을 지켜보며, 같은 실패가 두 번 나타나면 스킬이나 검사를 추가한다.

## `/automate-me`로 자신만의 모드를 생성한다

```text
/automate-me
```

자신의 스타일을 설명하지 않는다. [`/automate-me`](../../skills/automate-me/SKILL.md)가 히스토리에서 그것을 읽어내기 때문이다. 활성 작업 공간의 최근 트랜스크립트를 뒤져 답글 방식, 위임, 검증, 코드, 산문, 프로세스에서 반복되는 선호를 찾은 뒤, 어떤 패턴이 정말 당신인지 묻는다. 호스트 스킬 작성 도구로 현재 하네스·AGENTS가 정한 스킬 위치에 `<your-name>-mode/SKILL.md` 초안을 작성하고, 그 초안을 [`/unslop`](../../skills/unslop/SKILL.md)으로 다듬은 뒤, 브랜치에서 PR을 열어 다른 변경처럼 리뷰하게 한다.

습관이 바뀌면 다시 실행한다:

```text
/automate-me update my mode skill with everything since its last edit
```

업데이트 모드는 스킬이 마지막으로 바뀐 이후의 히스토리만 뒤진다. 반박하지 않은 규칙은 유지하고, 새 증거가 있는 규칙은 고치며, 새 패턴에만 섹션을 추가한다.

## `/reflect`로 세션의 교훈을 수집한다

무언가를 가르쳐 준 작업 바로 직후에 실행한다:

```text
/reflect that took way too long. capture what we learned so the next run doesn't repeat it.
```

[`/reflect`](../../skills/reflect/SKILL.md)는 트랜스크립트를 읽고, 미래 에이전트의 작업을 바꿀 교훈만 남기며, 제안을 `Accepted`, `Rejected`, `Backlog`으로 분류한다. 스킬 변경 전에 승인을 기다린다. 미래의 결정을 바꿀 제안만 승인한다. 특이한 세션 하나는 일화일 뿐 규칙이 아니다.

<a id="fix-the-environment-with-correct"></a>
## `/correct`로 환경을 고친다

같은 실수를 두고 에이전트를 계속 바로잡는다면, 수정은 다음 프롬프트가 아니라 저장소에 속한다. 유지되는 정도대로 선택지를 순위 매긴다:

1. 아키텍처나 더 나은 자료구조로 실수를 불가능하게 만든다.
2. 타입, 또는 수정 방법을 이름 붙인 오류를 내는 린트나 CI 검사로 막는다.
3. 테스트로 잡는다.
4. 문서나 에이전트 규칙으로 적어 둔다. 에이전트가 규칙을 건너뛰어도 실패하지 않으므로, 이것은 마지막이다.

사람 리뷰는 목록에 없다. 매 PR마다 같은 실수를 잡아야 하는 리뷰어는 이 수정이 없애려는 문제 자체이다. [`/correct`](../../skills/correct/SKILL.md)가 작업을 수행한다:

```text
/correct agents keep calling the database client directly instead of going through the repository layer
```

최근 커밋, 되돌림, 리뷰 코멘트, 해결책을 설명하는 코멘트를 읽은 뒤 실수를 부류로 묶는다. 부류는 두 번 일어나야 하나로 친다. 가장 잦은 부류를 하나씩 한 커밋으로 고치고, 통하는 가장 높은 수준에서 고치며, 각 새 검사가 실제 과거 실수에서 실패함을 증명한다. 에이전트 지시 파일에 각 규칙과 그것을 강제하는 수단을 짝지은 표도 유지하므로, 강제 수단이 없는 규칙은 반복으로 드러난다. 답글은 각 부류를 증거, 선택한 수준, 더 높은 수준이 통하지 않은 이유와 함께 나열한다.

인자 없이 실행하면 히스토리에서 부류를 스스로 찾는다. `/reflect`와 `/correct`는 작업을 나눈다. `/reflect`는 한 세션에서 스킬을 개선한다. `/correct`는 실수 부류가 돌아오지 못하도록 저장소를 바꾼다. 수정이 새 경계일 때는 `/architect`와 함께 쓴다. [여러 프로젝트를 병렬로 실행](./07-overnight.md#run-many-projects-in-parallel)은 저장소 전체에 둘 다 하는 프롬프트를 담는다.

## 집중된 스킬을 작성한다

담고 싶은 워크플로가 이미 분명할 때:

```text
/poteto-mode write a skill for verifying database migrations in this repo
```

스킬 쓰기는 [스킬 작성·수정 플레이북](../../skills/poteto-mode/playbooks/authoring-a-skill.md)에 맞물린다. 이 플레이북은 현재 하네스의 스킬 작성 스킬이나 규약을 거치고, frontmatter와 링크를 검증한 뒤, Opening a PR 플레이북으로 결과물을 낸다. 에이전트용 산문은 사람용 산문보다 기준이 높다. 도움이 안 되는 문장 하나가 미래 에이전트가 따르는 지시가 되기 때문이다. `SKILL.md`를 손으로 쓰기보다 플레이북이 그 기준을 지키게 한다.

두 가지 특수한 경우는 각자의 생성기가 있다. 앱을 직접 몰아 동작을 증명해야 하는 스킬은 검증 스킬이므로, 대신 [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md)과 [`/maintain-verification-skill`](../../skills/maintain-verification-skill/SKILL.md)을 쓴다. 모델 검사기, 증명, 다른 검증기로 코드의 속성을 검사하는 스킬은 형식 검증(formal verification) 스킬이므로, [`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md)과 [`/maintain-formal-verification-skill`](../../skills/maintain-formal-verification-skill/SKILL.md)을 쓴다. [검증하고 출하](./06-verify-and-ship.md#prove-a-property-with-a-formal-verification-skill)는 두 종류를 모두 다룬다.

## `/technical-writing`으로 표준에 맞춰 문서를 쓴다

출하하는 산문이 스킬만은 아니다. 문서, RFC, readme, PR 설명, 커밋 메시지도 있다:

```text
/technical-writing review the readme changes
```

[`/technical-writing`](../../skills/technical-writing/SKILL.md)은 층을 이룬 표준을 적용한다. 목표는 지친 엔지니어가 첫 읽기에 이해하는 산문이다. 먼저 문서의 방식(자습서, 사용법, 참조, 설명)을 정한 뒤, 문장 단위로 작업한다. 누가 무엇을 하는지, 한 문장에 한 생각, 두 가지로 읽히는 것 없이. 당신이나 에이전트가 막 쓴 글을 리뷰할 때 쓰거나, 문서를 부탁할 때 미리 이름을 붙인다.

## 스킬 변경을 블라인드로 테스트한다

스킬 편집은 모든 미래 세션에 영향을 주므로, 실험인 셈 치고 테스트한다. 남의 스킬을 들일 때도 마찬가지이다. 유지하기 전에 당신의 작업에서 에이전트를 더 낫게 만드는지 확인한다.

```text
/poteto-mode run the eval playbook on this skill change. same task for both variants, candidates stay blind.
```

스킬이 계속 빗나가고 그것이 무엇을 해야 할지 알 때는, 한 작업에서 바꾸고 테스트한다:

```text
/poteto-mode update the review skill so it flags missing migrations, and eval the change.
```

eval을 미리 부탁하면 편집이 정직해진다. 나쁜 세션 하나에서 쓴 수정은 그 세션에 과적합하기 쉽고, 편집이 쌓이면 스킬이 표류한다. eval이 출하 전에 표류를 잡는다.

[Eval 플레이북](../../skills/poteto-mode/playbooks/eval.md)은 관찰자 효과라는 하나의 실패 방식에 맞춰 지어졌다. 평가받는 줄 아는 에이전트는 다르게 행동한다. 그래서 후보 에이전트는 정제된 디렉터리의 자연스러운 작업만 받고, "eval"이나 "candidate"라는 말도, 서로의 존재도 모른다. 한 심판이 중립 라벨 아래 모든 출력을 채점하고, 체인 준수는 후보가 주장한 바가 아니라 각 후보가 실제로 읽은 파일로 등급을 매긴다.

판정을 받아들이기 전에 모든 출력을 직접 읽는다. 심판에 동의하지 않는다면, 자신의 판단보다 루브릭을 먼저 의심한다.

**함정:** 스킬이 말썽이라고 작업 도중에 고치지 않는다. 별도 PR에서 고치고 작업은 계속 진행한다. 기능 작업에 뒤엉켜 출하된 스킬 편집은 리뷰에 보이지 않고 평가할 수도 없다.

다음: [요리법과 함정](./10-recipes-and-pitfalls.md).
