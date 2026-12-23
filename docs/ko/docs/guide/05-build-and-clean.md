# 변경을 빌드하고 diff를 정리한다

빌드 플레이북은 하나의 규율을 공유한다. 관찰한 것을 말하고, 증거 요구는 플레이북에 맡긴다. 이 페이지는 각 흔한 빌드 작업의 프롬프트에 무엇을 넣을지, 그리고 diff를 리뷰 가능하게 유지하는 정리 습관을 보여준다.

## 알고 있는 것으로 각 빌드 플레이북을 호출한다

버그 프롬프트는 증상을 명시하고 재현을 먼저 요구한다:

```text
/poteto-mode this command emits two records after a retry. repro first, then fix and verify.
```

기능 프롬프트는 동작과 변하지 않아야 할 것을 명시한다:

```text
/poteto-mode add a --json flag. text output stays byte-identical. verify both forms.
```

리팩터링 프롬프트는 구조가 움직이기 전에 동작을 고정한다:

```text
/poteto-mode move parsing into one module, zero behavior change. record the current output first and prove it's unchanged after.
```

성능 프롬프트는 인상이 아니라 측정값을 명시한다:

```text
/poteto-mode startup takes 1.8s on this fixture. trace it, fix the measured cause, show me before and after.
```

이들은 각각 해당 플레이북으로 연결되며([Bug fix](../../skills/poteto-mode/playbooks/bug-fix.md), [Feature](../../skills/poteto-mode/playbooks/feature.md), [Refactoring](../../skills/poteto-mode/playbooks/refactoring.md), [Perf issue](../../skills/poteto-mode/playbooks/perf-issue.md)), 플레이북이 입력하지 않은 단계를 보충한다: 수정 전 재현, 구현 전 데이터 형태 명명, 구조 변경 전 동작 고정, 최적화 전 프로파일.

하나의 숫자를 지속적으로 개선하려면 [Hillclimb 플레이북](../../skills/poteto-mode/playbooks/hillclimb.md)이 있다. 지표, 목표, 시도 횟수 하한을 주면 고정된 측정 하네스(harness)로 한 번에 하나의 가설씩 루프를 돈다. 성공은 유지하고 나머지는 전부 되돌린다.

두 성능 플레이북 모두 숫자에 [`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md)를 실행한다. Perf issue는 베이스라인과 그 뒤의 모든 숫자를 검증하고, Hillclimb은 하네스를 고정하기 전에 검증한다. 직접 입력할 시점은 [검증하고 출하하기](./06-verify-and-ship.md#vet-a-measured-number-with-benchmark-checklist)에서 보여준다.

때로는 수정보다 원인을 먼저 원한다. 누수, 유휴 CPU 회전, 시각적 결함 같은 살아 있는 증상에는 [Runtime forensics 플레이북](../../skills/poteto-mode/playbooks/runtime-forensics.md)이 실행 중인 프로세스를 계측한다. 이미 수집한 프로파일에는 [Trace forensics 플레이북](../../skills/poteto-mode/playbooks/trace-forensics.md)이 산출물을 읽고 핫 프레임을 소스에 매핑한다. 둘 다 수정이 아니라 진단을 내놓는다:

```text
/poteto-mode here's a cpuprofile from the slow startup. tell me where the time goes and which source lines own it. no fix yet.
```

## `/tdd`로 실패하는 테스트를 먼저 쓴다

버그에 값싼 로컬 테스트 경로가 있으면 프롬프트 전체가 두 단어로 충분하다:

```text
/tdd implement
```

문맥 안에서는 그것으로 충분하다. [`/tdd`](../../skills/tdd/SKILL.md)는 의도한 이유로 실패하는 가장 작은 테스트를 쓰고, 이어서 수정을 쓰고, 테스트를 다시 실행한다. 테스트에 넓은 하네스 설정이나 깨지기 쉬운 목이 필요하면 스킬이 그렇다고 말하고 가장 가까운 실행 가능한 검사로 대신한다. 실제 명령이 더 강한 증거인 곳에 테스트를 강제하지 않는다.

## TypeScript 규칙을 이름으로 불러온다

[`typescript-best-practices`](../../skills/typescript-best-practices/SKILL.md)는 타입 시스템 원칙을 구체 규칙으로 바꾼다: discriminated unions, 경계의 `unknown`, exhaustive variants, 스키마에서 파생된 타입. 스스로 불러와지지 않으므로 작업이 `.ts`나 `.tsx` 파일을 만지면 `/typescript-best-practices`를 입력한다.

## 커밋 전에 정리한다

[Opening a PR 플레이북](../../skills/poteto-mode/playbooks/opening-a-pr.md)은 각 커밋 전에 diff에서 이미 정리한 줄을 빼고 [`/deslop`](../../skills/deslop/SKILL.md)을 실행하고, poteto-mode는 PR 설명과 커밋 본문에 [`/unslop`](../../skills/unslop/SKILL.md)을 적용한다.

산문에는 `/unslop`이 대상과 추가 규칙을 받는다:

```text
/unslop the readme changes, no emdashes
```

자기만의 약어를 만들게 된다. 스킬은 `unslop that, tighten it` 같은 간결한 프롬프트의 의도를 잘 읽는다.

## `/no-comments`로 주석을 걷어낸다

주석은 별도 패스가 필요하며, 그것을 쓴 에이전트의 손이 아니다. 저자는 자기 주석을 당신이 자기 것을 옹호하듯 옹호한다. 그래서 리뷰 전에 신선한 눈에게 넘긴다:

```text
/no-comments the diff
```

[`/no-comments`](../../skills/no-comments/SKILL.md)는 읽기 전용 리뷰어 [Comment Sicko](../../agents/comment-sicko.md)를 투입한다. 짧은 유지 목록: 라이선스 헤더, 공개 API의 문서 주석, 코드로 설명할 수 없는 것을 설명하는 링크, 모양을 바꿀 수 없는 외부 의존성이 강제하는 동작. 나머지는 전부 제거한다. 자기 코드의 놀라움에는 그런 관용이 없다. 주석은 리팩터링 신호로 돌아오고, `/no-comments`는 받아들인 신호를 근본 원인에서 수정한다. 주석이 제약을 주장하면 `"do not remove"`, 스킬은 그 주장을 타입, 테스트, 린트로 인코딩하겠다고 제안한다. 어느 쪽이든 주석은 제거된다. 프로젝트 AGENTS가 보호하는 주석은 예외로 남기고, 보호 대상인지 확실하지 않은 주석도 남기고 보고한다.

역할 분담을 똑바로 알아둔다. `/deslop`은 코드에서 slop을 치우고, `/unslop`은 산문에서 치우고, `/no-comments`는 주석을 그것을 쓰지 않은 리뷰어에게 넘긴다.

**함정:** 정리는 선택적 마무리가 아니다. 서술하는 주석과 방어적인 죽은 무게가 낀 diff는 리뷰어에게 미완성으로 읽히고, 그 여분의 코드가 다음 버그가 숨는 곳이다. diff가 부풀려진 느낌이면 리뷰에서 지적받기 전에 커밋 전에 `deslop it`이라고 말한다.

다음: [검증하고 출하하기](./06-verify-and-ship.md).
