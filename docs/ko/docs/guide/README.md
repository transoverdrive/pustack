# pustack 안내서

pustack은 에이전트를 일일이 부리는 것을 멈출 때 가장 잘 돈다. 당신이 원하는 것과 그것이 됐는지 아는 방법을 기술한다. `/poteto-mode`가 플레이북을 고르고, 단계가 필요로 할 때 다른 스킬들을 실행하고, 증거를 보여준다. 이 안내서는 그 습관을 현실적인 프롬프트로 가르친다.

처음 도입하거나 기존 프로젝트를 전환하거나 막혔다면 [프로젝트 활용 가이드](../harness/user-guide.md)에서 시작한다. 이 안내서는 스킬을 `/이름`으로 적는다. 호스트마다 호출 구문이 다르므로(Claude Code `/<이름>`, Codex `$<이름>`, Hermes·Antigravity는 이름을 밝힌 요청) [활용 가이드 「설치·setup·첫 진입」](../harness/user-guide.md)에서 현재 호스트의 구문을 확인한다.

배울 내용은 다음과 같다:

1. [pustack 설정하기](./01-setup.md). 현재 호스트에 pustack을 연결하고, 프로젝트 AGENTS.md를 준비하고, 모델을 고른다.
2. [작업을 `/poteto-mode`로 연결](./02-poteto-mode.md). 목표를 주고 플레이북 고르는 것을 지켜본다.
3. [코드 이해](./03-understand.md). 읽기 전용 조사, 그 뒤 고치기 전에 `/how`, `/why`, `/teach`, `/recall`.
4. [변경 설계](./04-design.md). 코드가 모양을 굳히기 전에 `/architect`, `/arena`, `/swarm`, `/interrogate`, 프로토타입, 계획.
5. [변경 만들고 다듬기](./05-build-and-clean.md). 빌드 플레이북, `/tdd`, `/deslop`, `/unslop`, `/no-comments`.
6. [검증하고 출하](./06-verify-and-ship.md). 실제 앱에서 동작을 증명하고, 테스트가 좀처럼 닿지 않는 것을 형식 검증하고, `/benchmark-checklist`로 숫자를 점검한 뒤, 집중된 PR을 열고 병합까지 끌고 간다.
7. [자는 동안 작업 돌리기](./07-overnight.md). 반복 실행 전의 신뢰, 밤샘 계약, 감사할 수 있는 결정 로그, 한 에이전트를 넘어 확장하는 Projects와 자동화.
8. [원칙 이름으로 조종](./08-principles.md). 작업 중간에 에이전트를 돌리는 24개 이름.
9. [자기 것으로 만들기](./09-make-it-yours.md). 자기 모드, 반복되는 실수에는 `/correct`, 스킬 변경을 시험하는 방법.
10. [레시피와 함정](./10-recipes-and-pitfalls.md). 복사할 프롬프트와 건너뛸 실수.

처음에는 페이지를 순서대로 읽는다. 그 다음부터는 각 페이지가 홀로 선다.

막히거나 어느 스킬이 맞는지 모르겠으면 질문과 함께 [`/poteto-help`](../../skills/poteto-help/SKILL.md)를 친다:

```text
/poteto-help which skill should i use to review this branch?
```

답하고, 보낼 프롬프트를 건네고, 답이 나온 스킬이나 안내서 페이지를 연결한다. 일을 시작하지는 않는다. pustack 실행은 실제 토큰을 쓰므로 준비되면 프롬프트를 보내면 된다. 직접 칠 때만 실행된다.

## 하나만 기억한다면

에이전트에게 목표와 검증 방법을 당신의 말로 준다:

```text
/poteto-mode the export writes duplicate rows when a retry lands mid-run. repro first, then fix and verify.
```

플레이북을 이름으로 밝히거나 스킬을 나열할 필요가 없다. "repro first"와 검증 가능한 결과가 `/poteto-mode`가 필요로 하는 연결 신호의 전부다. Bug fix 플레이북에 맞추고, 단계를 todo 목록에 복사하고, 각 단계가 닿을 때 맞는 스킬을 호출한다.

다음: [pustack 설정하기](./01-setup.md).
