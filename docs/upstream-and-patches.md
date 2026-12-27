# 상류 원본과 로컬 변경 기록

이 패키지가 어느 상류 원본에서 왔고, 그 뒤 어떤 파일을 바꿨는지 적는 기록이다. 상류 파일이 아니라 이 패키지에서 새로 만든 파일이다. 실행 규칙을 담지 않으며 스킬이 실행 중에 읽는 문서가 아니다.

## 고정 원본

| 원본 | 고정 커밋 | 버전 | 패키지 안 위치 | 라이선스 파일 |
|---|---|---|---|---|
| [cursor/plugins](https://github.com/cursor/plugins/tree/93b916d4a1e806507e22f4716b352fa91f2b227e/pstack)의 `pstack/` | `93b916d4a1e806507e22f4716b352fa91f2b227e` | 0.15.43 | 패키지 루트(`vendor/` 제외) | `LICENSE` (MIT) |
| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model/tree/70406c4d22cc7ea8299637c2c5b44625c48b3f08) | `70406c4d22cc7ea8299637c2c5b44625c48b3f08` | 0.1.1 | `vendor/egm/` | `vendor/egm/LICENSE` (Apache-2.0) |
| [mattpocock/skills](https://github.com/mattpocock/skills/tree/abeeaf95660ba9e8b7c753eb38f441ca707a8823) | `abeeaf95660ba9e8b7c753eb38f441ca707a8823` | 해당 없음 | 가져온 파일 없음(방법 참고용) | 가져온 파일 없음 |
| cursor/plugins의 `cursor-team-kit/skills/deslop/` | `93b916d4a1e806507e22f4716b352fa91f2b227e` | cursor-team-kit 1.2.0 | `skills/deslop/` | `skills/deslop/LICENSE` (MIT) |

가져올 때 쓴 압축 원본의 식별값이다.

| 압축 원본 | SHA-256 | 크기 |
|---|---|---|
| cursor/plugins 전체 | `d63b346582f75158ba347e6cbd83182f9bcb9febe1a45ea160ce6816b9ac6003` | 8,536,243 bytes |
| elephant-goldfish-model 전체 | `ffaeb1e58f6ab432a0b17eda00b7cd5274fdf138716717f2ef36bbc54d32e835` | 1,981,040 bytes |
| mattpocock/skills 전체 | `47ded0aa25b16da4eeae211bf34e9f068365ab2838d4e8639c77edbab7ead697` | 279,921 bytes |

압축 원본은 이 패키지에 넣지 않았다. 지금은 이 패키지 밖의 비공개 작업 기록 폴더에 있다. 그 위치는 구축 기록용이며 이 패키지의 스킬은 그 폴더를 읽지 않는다.

## 가져온 범위

- pstack: 압축 원본의 `pstack/` 아래 파일 551개 전부. 실행 권한이 있는 파일 5개의 권한도 그대로다. 그 저장소의 `pstack/` 밖 파일(저장소 루트 README, 다른 플러그인)은 가져오지 않았다.
- EGM: 파일 291개 가운데 290개. `.agents/plugins/marketplace.json` 1개는 풀지 않았다. 이 패키지가 놓인 작업 폴더가 `.agents/`·`.claude/` 디렉토리 생성을 금지하기 때문이며, 원문은 압축 원본에 그대로 있다. 2026-12-22에 읽지 않는 275개를 지워 지금은 15개다(「2026-12-22 안 쓰는 파일 정리」).
- 두 원본 모두 symlink·hardlink가 없다. NOTICE 파일은 두 원본 어디에도 없다.

## 파일별 처분

2026-12-10에 EN을 원형에서 다시 출발해 현재 상태가 원형과 달라진 파일만 적는다. 표의 근거 절 번호는 이 패키지에 포함하지 않은 비공개 작업 기록을 가리키고, KO 정본은 이 패키지 `docs/ko/`의 같은 경로다. 이 표에 없는 상류 파일은 원형 그대로다.

| 처분 | 개수 |
|---|---|
| 원문 유지(pstack 상류 파일) | 479 |
| 본문 patch | 56 |
| 신규(아래 표) | 61 |
| 신규: 스킬별 Codex 정책 `agents/openai.yaml`(직접 입력 전용, `allow_implicit_invocation: false` 두 줄). `deslop`의 것은 위 행에 들어 있다 | 57 |
| 삭제(상류 파일) | 16 |

| 파일 | 처분 | 근거 절 |
|---|---|---|
| `.cursor-plugin/plugin.json` | 삭제 | 2026-12-17 상류 매니페스트 삭제 |
| `NOTICE.md` | 신규 | 2026-12-22 제3자 자료 고지 |
| `README.md` | 본문 patch | §14 E7·§13 |
| `agents/comment-sicko.md` | 본문 patch | 2026-12-23 스킬 운영 수정 |
| `agents/poteto-agent.md` | 본문 patch | §10 E4 |
| `docs/guide/01-setup.md` | 본문 patch | §14 E7·§13 |
| `docs/guide/02-poteto-mode.md` | 본문 patch | §14 E7·§13 |
| `docs/guide/03-understand.md` | 본문 patch | 2026-12-17 이름 변경 |
| `docs/guide/04-design.md` | 본문 patch | §14 E7·§13 |
| `docs/guide/05-build-and-clean.md` | 본문 patch | §14 E7·§13 |
| `docs/guide/06-verify-and-ship.md` | 본문 patch | §14 E7·§13 |
| `docs/guide/07-overnight.md` | 본문 patch | §14 E7·§13 |
| `docs/guide/08-principles.md` | 본문 patch | §14 E7·§13 |
| `docs/guide/09-make-it-yours.md` | 본문 patch | §14 E7·§13 |
| `docs/guide/10-recipes-and-pitfalls.md` | 본문 patch | §14 E7·§13 |
| `docs/guide/README.md` | 본문 patch | §14 E7·§13 |
| `docs/harness/model-selection.md` | 신규 | §5 E0a |
| `docs/harness/user-guide.md` | 신규 | §6 E0b |
| `integrations/project-contract.md` | 신규 | §6 E0b |
| `integrations/review/egm.md` | 신규 | §6 E0b |
| `plugin.json` | 삭제 | 2026-12-17 상류 매니페스트 삭제 |
| `references/common/decision-layers.md` | 신규 | §5 E0a |
| `references/common/planning.md` | 신규 | §5 E0a |
| `references/common/review.md` | 신규 | §5 E0a |
| `references/common/testing.md` | 신규 | §5 E0a |
| `skills/architect/SKILL.md` | 본문 patch | §7 E1 |
| `skills/arena/SKILL.md` | 본문 patch | §7 E1 |
| `skills/automate-me/SKILL.md` | 본문 patch | §8 E2 |
| `skills/correct/SKILL.md` | 본문 patch | §16 E8 |
| `skills/create-formal-verification-skill/SKILL.md` | 본문 patch | 2026-12-17 이름 변경 |
| `skills/create-verification-skill/SKILL.md` | 본문 patch | §9 E3 |
| `skills/deslop/LICENSE` | 신규 | §15 |
| `skills/deslop/SKILL.md` | 신규 | §15 |
| `skills/deslop/agents/openai.yaml` | 신규 | §15 |
| `skills/figure-it-out/SKILL.md` | 본문 patch | §9 E3 |
| `skills/how/SKILL.md` | 본문 patch | §9 E3 |
| `skills/interrogate/SKILL.md` | 본문 patch | §8 E2 |
| `skills/maintain-verification-skill/SKILL.md` | 본문 patch | §9 E3 |
| `skills/no-comments/SKILL.md` | 본문 patch | §9 E3 |
| `skills/poteto-help/SKILL.md` | 본문 patch | §12 E6·§13 |
| `skills/poteto-help/references/prompting.md` | 본문 patch | §12 E6·§13 |
| `skills/poteto-help/references/recipes.md` | 본문 patch | §12 E6·§13 |
| `skills/poteto-mode/SKILL.md` | 본문 patch | §10 E4 |
| `skills/poteto-mode/playbooks/authoring-a-skill.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/autonomous-run.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/autopilot-full.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/bug-fix.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/eval.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/feature.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/hillclimb.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/multi-phase-plan.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/opening-a-pr.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/perf-issue.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/refactoring.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/requirements.md` | 신규 | §5 E0a |
| `skills/poteto-mode/playbooks/session-pickup.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/shipping.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/visual-parity.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/worktree-cleanup.md` | 본문 patch | §11 E5·§13 |
| `skills/poteto-mode/playbooks/wbs.md` | 신규 | 2026-12-23 WBS 추가 |
| `skills/poteto-mode/scripts/wbs/template.html` | 신규 | 2026-12-23 WBS 추가 |
| `skills/poteto-mode/scripts/wbs/wbs.py` | 신규 | 2026-12-23 WBS 추가 |
| `skills/poteto-mode/scripts/wbs/wbs_test.py` | 신규 | 2026-12-23 WBS 추가 |
| `skills/poteto-mode/worker.md` | 본문 patch | §10 E4 |
| `skills/principle-build-the-lever/SKILL.md` | 본문 patch | §7 E1 |
| `skills/principle-exhaust-the-design-space/SKILL.md` | 본문 patch | §7 E1 |
| `skills/principle-never-block-on-the-human/SKILL.md` | 본문 patch | §7 E1 |
| `skills/recall/SKILL.md` | 본문 patch | §8 E2 |
| `skills/reflect/SKILL.md` | 본문 patch | §9 E3 |
| `skills/setup-pustack/SKILL.md` | 본문 patch(상류 `skills/setup-pstack/SKILL.md`에서 이름 변경) | §10 E4·2026-12-17 이름 변경 |
| `skills/show-me-your-work/SKILL.md` | 본문 patch | §8 E2 |
| `skills/swarm/SKILL.md` | 본문 patch | §8 E2 |
| `skills/tdd/SKILL.md` | 본문 patch | §8 E2 |
| `skills/teach/SKILL.md` | 본문 patch | §16 E8 |
| `skills/technical-writing/SKILL.md` | 본문 patch | §16 E8 |
| `skills/ux-accessibility/SKILL.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-accessibility/references/a11y.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-copy/SKILL.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-copy/references/copy.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/PROVENANCE.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/SKILL.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/playbooks/decide.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/playbooks/design-system.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/playbooks/flow.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/playbooks/handoff.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/playbooks/realize.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/playbooks/recon.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/playbooks/review.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/playbooks/sketch.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/references/account.md` | 신규 | 2026-12-24 로그인·가입·동의·탈퇴 |
| `skills/ux-mode/references/anti-slop.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/references/base-ds.md` | 신규 | 2026-12-22 기본 DS |
| `skills/ux-mode/references/chat.md` | 신규 | 2026-12-24 채팅 화면 기준 |
| `skills/ux-mode/references/craft.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/references/direction.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/references/ds-governance.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/references/flow-ia.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/references/form.md` | 신규 | 2026-12-24 입력 폼과 AI 답변 |
| `skills/ux-mode/references/list.md` | 신규 | 2026-12-24 목록·검색·필터 |
| `skills/ux-mode/references/purchase.md` | 신규 | 2026-12-24 구매·결제 |
| `skills/ux-mode/references/settings.md` | 신규 | 2026-12-24 설정·알림 |
| `skills/ux-mode/references/states.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/references/surfaces.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/references/systems/`(hig, material, shadcn. 문서 176개와 `shadcn/docs/`의 공식 문서 원문 95개. 원문은 shadcn-ui/ui `b37b8de8`, Base UI v1.6.0, MIT, 수정 없음) | 신규 | 2026-12-22 기본 DS |
| `skills/ux-mode/references/tokens.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/references/ux-principles.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/templates/contracts.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/templates/ds-decisions.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/templates/registry.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/templates/screen.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/templates/screens-index.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/ux-mode/templates/sketch-board.html` | 신규 | 2026-12-25 고정된 스케치 틀 |
| `skills/ux-mode/templates/sketch-index.html` | 신규 | 2026-12-26 스케치 모음 틀과 그룹 |
| `skills/ux-mode/templates/tokens.md` | 신규 | 2026-12-14 UX 세 스킬 |
| `skills/poteto-mode/playbooks/ui-conformance.md` | 신규 | 2026-12-17 시험 결과(B6) |
| `templates/planning/epic-detail.md` | 신규 | §6 E0b |
| `templates/planning/epic-master.md` | 신규 | §6 E0b |
| `templates/planning/full-cr.md` | 신규 | §6 E0b |
| `templates/planning/lightweight-cr.md` | 신규 | §6 E0b |
| `templates/planning/wbs.md` | 신규 | 2026-12-23 WBS 추가 |
| `automations/benny/FOR_AGENTS.md` | 삭제 | §13·§14 |
| `automations/benny/README.md` | 삭제 | §13·§14 |
| `automations/benny/skills/reproduce-and-fix-issues/SKILL.md` | 삭제 | §13·§14 |
| `automations/benny/skills/reproduce-and-fix-issues/references/control-adapter.md` | 삭제 | §13·§14 |
| `automations/benny/skills/reproduce-and-fix-issues/references/feature-map.example.md` | 삭제 | §13·§14 |
| `automations/benny/skills/reproduce-and-fix-issues/references/verify-existing-fix.md` | 삭제 | §13·§14 |
| `automations/benny/skills/setup-benny/SKILL.md` | 삭제 | §13·§14 |
| `automations/benny/skills/triage-issue-reports/SKILL.md` | 삭제 | §13·§14 |
| `automations/benny/skills/triage-issue-reports/references/routing.example.md` | 삭제 | §13·§14 |
| `automations/benny/templates/configuration.example.yaml` | 삭제 | §13·§14 |
| `automations/benny/templates/reproduce-automation-prompt.md` | 삭제 | §13·§14 |
| `automations/benny/templates/triage-automation-prompt.md` | 삭제 | §13·§14 |
| `docs/harness/claude-code.md` | 삭제 | §2 확정 사항(EN 삭제 9개) |
| `skills/make-bot-ui/SKILL.md` | 삭제 | make-bot-ui 삭제 결정(2026-12-10) |

## 확인

2026-11-30에 압축 원본의 파일별 SHA-256과 이 패키지의 파일을 직접 대조했다.

- pstack 551개: 빠진 파일 0, 남는 파일 0(이 기록 파일 제외), 내용이 다른 파일 0, 실행 권한이 다른 파일 0.
- EGM 290개: 빠진 파일 0(풀지 않은 1개 제외), 남는 파일 0, 내용이 다른 파일 0, 실행 권한이 다른 파일 0.
- `.agents/`·`.claude/` 디렉토리 0, link 0.

이 확인은 파일이 원본과 같다는 것까지다. 스킬이 호스트에서 로드되거나 동작한다는 확인이 아니며, 상류 스크립트와 시험은 실행하지 않았다.

## 복구

이 패키지는 아직 어느 호스트에도 배포하지 않았다. 원형 상태는 위 압축 원본에서 같은 범위를 다시 풀면 복원된다.

## 2026-12-10 EN 원형 재출발

KO 정본 확정 뒤 EN을 12월 4일 중간 수정본에서 고쳐 가지 않고 원형 EN에서 다시 만들었다. 원형 국문 번역과 확정 KO의 차이에서 원인 변경만 EN에 옮기고, 번역 수정은 EN에 옮기지 않았다. 원형이 없는 파일은 KO 뜻을 원형 문체로 옮겼다. `docs/harness/user-guide.md`는 한국어 정본을 그대로 둔다.

- 같은 날 결정: Cursor를 지원하지 않으므로 EN에서 Cursor 언급을 지운다(상류 출처 표기는 유지). `<a>` 태그를 쓰지 않는다. worktree를 쓰지 않는다. `make-bot-ui` 스킬과 `automations/benny/` 팩을 삭제한다. 호스트별 안내 `docs/harness/{claude-code,codex,hermes,antigravity}.md`와 `docs/harness/details/`, `references/common/requirements.md`를 삭제하고, 스킬 첫머리의 호스트 안내 의무 읽기 문단을 원형대로 뺐다.
- 이전 기록(2026-12-02~12-09 절과 그때의 파일별 표)은 이 재출발로 대체됐다. 이전 본문은 이 패키지 밖의 비공개 작업 기록에 보관된 사본과 비공개 저장소의 Git 기록에 있다.
- 확인: 초안 묶음마다 원형 대비 hunk 수를 원인 변경 수와 대조하고 독립 검수(E0a~E8, 필수 결함 0)를 받았다. 정본 반영 뒤 새 정적 검사(링크·앵커·인용 절 이름, 패키지 경로, frontmatter `name`·`description`, 직접 호출 표시와 `agents/openai.yaml` 짝, 삭제 파일 참조, 옛 패키지 루트 자리표시자 토큰, 호스트 안내 의무 읽기, Cursor 표기, `<a>` 태그)를 0건으로 맞췄다. 설치·배포·호스트 실행은 하지 않았다.

## 2026-12-10 deslop 포함

`cursor-team-kit`의 `deslop` 스킬(22줄)을 `skills/deslop/`으로 들여왔다. 원형 pstack이 `/deslop`을 커밋 전 단계로 부르지만 번들하지 않아, 지원 호스트에서 이 단계가 비어 있었다. 원문에서 바꾼 것은 `disable-model-invocation: true` 추가(직접 호출 전용 스킬 규칙)와 「main」 → 「base branch」 두 곳이다. MIT 고지는 `skills/deslop/LICENSE`에 원문 그대로 둔다. Codex 정책 파일 `skills/deslop/agents/openai.yaml`을 더했다. 참조처 복원 목록과 결정(§18·§15)은 이 패키지에 포함하지 않은 비공개 작업 기록에 있다.

## 2026-12-14 UX 세 스킬 추가

`ux-mode`, `ux-copy`, `ux-accessibility`를 새로 더했다. 상류 원본이 없어 확정한 KO 정본(`docs/ko/skills/`의 같은 경로)의 뜻을 EN으로 옮겼다. 파일은 31개다(문서 29, 직접 호출 전용 두 스킬의 `agents/openai.yaml` 2). `ux-mode`는 스스로 시작할 수 있는 진입이라 정책 파일이 없다. 외부 출처와 이용 조건은 `skills/ux-mode/PROVENANCE.md`에 있다. 한국어 문구 예시는 EN에도 한국어로 둔다.

- 함께 고친 기존 파일: `README.md`, `docs/harness/user-guide.md`, `integrations/project-contract.md`, `references/common/decision-layers.md`, `references/common/planning.md`, `skills/poteto-help/SKILL.md`, `skills/poteto-mode/SKILL.md`, `skills/poteto-mode/playbooks/feature.md`, `skills/poteto-mode/playbooks/requirements.md`, `skills/setup-pstack/SKILL.md`. 모두 위 표에 이미 있는 파일이라 처분은 그대로다.
- 정책 파일은 모두 58개다(상류 스킬 55, `deslop`, `ux-copy`, `ux-accessibility`).

## 2026-12-17 이름 변경

패키지 이름을 pstack에서 pustack으로 바꿨다(두 진입 poteto-mode·ux-mode). 패키지 폴더 이름 `pstack` → `pustack`, 스킬 `setup-pstack` → `setup-pustack`(EN·KO), AGENTS 제목 `pstack execution link` → `pustack execution link`, 역할 값 파일 `pstack-models.md` → `pustack-models.md`. 원본을 가리키는 표현, statechart 시험 자료, 이 문서의 상류 기록과 이전 절은 옛 이름 그대로다. 이 변경으로 원문 유지였던 `docs/guide/03-understand.md`, `skills/create-formal-verification-skill/SKILL.md`가 본문 patch가 됐다.

## 2026-12-17 상류 매니페스트 삭제

`.cursor-plugin/plugin.json`과 `plugin.json`을 지웠다. 이 패키지는 플러그인으로 설치하지 않아 쓰이지 않는데, Codex가 패키지 루트의 `.cursor-plugin/plugin.json` 이름(`pstack`)을 스킬 이름 앞에 붙여 `pstack:poteto-mode`처럼 보였다(설치본에서 옮겨 시험해 확인). 지운 뒤에는 다른 호스트처럼 원래 이름이다. 상류 원본은 위 「고정 원본」의 pin에서 다시 얻을 수 있다.

## 2026-12-20 위임 규칙 3개 추가

`skills/poteto-mode/worker.md`에 막혔을 때 멈추고 보고하기와 커밋되지 않은 변경 보호를, `skills/poteto-mode/playbooks/feature.md` 4단계에 본받을 선례를 더했다(EN·KO). 둘 다 위 표에 이미 본문 patch로 있어 처분은 그대로다. `steipete/agent-scripts`(AGENTS.MD, codex-first)와 `openclaw/agent-skills`(autoreview)의 뜻을 골라 다시 썼다. 둘 다 MIT이고 2026-12-19에 확인했다.

## 2026-12-22 안 쓰는 파일 정리

- EGM: `integrations/review/egm.md`가 읽는 14개(검토자 역할 8, 기준 5, `skills/egm-lite/SKILL.md`)와 `LICENSE`만 남기고 275개(웹사이트, 시험, 자체 문서, 다른 스킬, 호스트별 설정 등)를 지웠다. 남긴 파일은 원문 그대로다. `egm-lite`가 가리키는 `docs/codex.md`와 `docs/claude.md`도 지웠지만, 이 패키지는 그 파일에서 질문만 쓰므로 열지 않는다. 지운 파일은 「고정 원본」의 커밋에서 다시 받을 수 있다.
- KO 구축 기록 5개를 지웠다: `docs/ko/README.md`, `docs/ko/docs/harness/model-selection-legacy.md`, `docs/ko/integrations/project-contract-legacy.md`, `docs/ko/skills/host-adapter-line.md`, `docs/ko/skills/agents-openai-yaml.md`. 내용은 비공개 저장소의 Git 기록에 있다.
- 비게 된 자리에 국문 README를 옮겼다(`docs/ko/package-README.md` → `docs/ko/README.md`).
- KO `review`·`planning`·`testing`·`model-selection`의 검토용 머리말을 지웠다. 본문은 그대로다.

## 2026-12-23 스킬 운영 수정

실제 작업에서 `poteto-mode`가 불리지 않고 정리 단계가 빠진 일을 줄이려고 고쳤다(EN·KO).

- 설명문: `poteto-mode`, `ux-mode`, `tdd`의 시작 조건을 고쳤다.
- `skills/poteto-mode/SKILL.md`: 플레이북 열기와 화면 작업 항목을 더하고, 정리·에이전트 시작·독립 검수 항목을 고쳤다. `playbooks/opening-a-pr.md`와 `playbooks/autopilot-full.md`의 정리 단계는 이 규칙을 가리킨다.
- `skills/ux-mode/SKILL.md`와 `playbooks/realize.md`: 정리 규칙을 가리키는 문장을 맞췄다.
- `skills/deslop`, `skills/no-comments`, `agents/comment-sicko.md`: 바뀐 줄을 먼저 다루고, 프로젝트 AGENTS가 보호하는 주석은 남긴다. `agents/comment-sicko.md`는 이번에 처음 고쳐 본문 patch가 됐다.
- `docs/guide/05-build-and-clean.md`: 위 정리 규칙과 주석 예외에 맞췄다.

## 2026-12-23 WBS 추가

여러 Epic을 나란히 진행할 때의 순서, 기간, 날짜를 관리하는 WBS를 `poteto-mode` 플레이북으로 더했다(EN·KO). 상류에서 가져온 것은 없다.

- 새 파일: `skills/poteto-mode/playbooks/wbs.md`, `templates/planning/wbs.md`, `skills/poteto-mode/scripts/wbs/`의 `wbs.py`(검사, 일정 계산, HTML 생성), `template.html`, `wbs_test.py`. 스크립트는 Python 3.9 이상의 표준 라이브러리만 쓰고 EN과 KO가 함께 쓴다.
- 연결한 곳: `skills/poteto-mode/SKILL.md`, `playbooks/requirements.md`, `playbooks/multi-phase-plan.md`, `references/common/planning.md`, `skills/poteto-help/SKILL.md`, `README.md`, 안내서 2·4쪽, `docs/harness/user-guide.md`. 모두 위 표에 이미 있어 처분은 그대로다.

## 2026-12-24 채팅 화면 기준 추가

사람끼리 주고받는 채팅 화면의 묶음, 시각과 읽음, 전송과 스크롤 기준을 `ux-mode`에 더했다(EN·KO). 상류에서 가져온 것은 없다.

- 새 파일: `skills/ux-mode/references/chat.md`. 채팅 화면을 계획하거나 만들거나 검토할 때만 읽는다.
- 연결한 곳: `skills/ux-mode/playbooks/`의 `decide.md`, `sketch.md`, `realize.md`, `review.md`. 출처는 `skills/ux-mode/PROVENANCE.md`에 있다. 모두 위 표에 이미 있어 처분은 그대로다.

## 2026-12-24 입력 폼과 AI 답변 권장안 추가

값을 입력해 제출하는 화면의 권장안을 새 문서로 만들고, `chat.md`에 AI 답변을 더했다(EN·KO). 상류에서 가져온 것은 없다.

- 화면 유형별 문서(`form.md`, `chat.md`)는 모두 권장안이다. hard gate나 원칙이 아니며, 자체 항목은 `FAIL` 근거로 쓰지 않는다. 이미 있던 `chat.md`의 절도 같다.
- 새 파일: `skills/ux-mode/references/form.md`. 해당 화면을 계획하거나 만들거나 검토할 때만 읽는다.
- 연결한 곳: `skills/ux-mode/playbooks/`의 `decide.md`, `sketch.md`, `realize.md`, `review.md`. 출처는 `skills/ux-mode/PROVENANCE.md`에 있다. 모두 위 표에 이미 있어 처분은 그대로다.

## 2026-12-24 로그인·가입·동의·탈퇴 권장안 추가와 새 문서 점검

로그인, 가입, 동의, 탈퇴 화면의 권장안을 새 문서로 만들고, 최근에 더한 문서를 점검해 고쳤다(EN·KO). 상류에서 가져온 것은 없다.

- 새 파일: `skills/ux-mode/references/account.md`. 해당 화면을 계획하거나 만들거나 검토할 때만 읽는다. 연결한 곳은 `skills/ux-mode/playbooks/`의 `decide.md`, `sketch.md`, `realize.md`, `review.md`이고, 출처는 `skills/ux-mode/PROVENANCE.md`에 있다.
- `review.md`: 주문, 결제, 삭제, 메시지처럼 되돌리기 어려운 행동은 시험 환경이나 mock에서만 하고, 둘 다 없으면 직전에 멈춘다. 유형별 문서의 행에서 문서 머리말과 겹치는 설명을 뺐다.
- `chat.md`: AI하고만 하는 대화에서 어느 절을 볼지 분명히 했다.
- `skills/poteto-mode/scripts/wbs/wbs.py`: `--started A1=2027-01-05`처럼 실제로 시작한 날을 받는다. 예정과 다른 날 시작한 작업의 완료일이 틀리던 문제를 고쳤다. `playbooks/wbs.md`에는 이 사용법과 함께 Issue를 나눠 쓸 때, 다른 저장소의 Issue, 모든 작업이 끝났을 때의 안내를 더했다.

## 2026-12-24 구매·결제 권장안 추가

가격 표시, 장바구니, 주문서, 결제, 결제 결과, 구독, 주문 취소와 환불 화면의 권장안을 새 문서로 만들었다(EN·KO). 상류에서 가져온 것은 없다.

- 새 파일: `skills/ux-mode/references/purchase.md`. 해당 화면을 계획하거나 만들거나 검토할 때만 읽는다. 연결한 곳은 `skills/ux-mode/playbooks/`의 `decide.md`, `sketch.md`, `realize.md`, `review.md`이고, 출처는 `skills/ux-mode/PROVENANCE.md`에 있다.

## 2026-12-24 목록·검색·필터 권장안 추가

항목을 훑거나 검색하거나 걸러 보는 목록과 표 화면의 권장안을 새 문서로 만들었다(EN·KO). 상류에서 가져온 것은 없다.

- 새 파일: `skills/ux-mode/references/list.md`. 해당 화면을 계획하거나 만들거나 검토할 때만 읽는다. 연결한 곳은 `skills/ux-mode/playbooks/`의 `decide.md`, `sketch.md`, `realize.md`, `review.md`이고, 출처는 `skills/ux-mode/PROVENANCE.md`에 있다.

## 2026-12-24 설정·알림 권장안 추가

설정 화면, 알림 권한 요청, 푸시 알림, 앱 안의 알림함의 권장안을 새 문서로 만들었다(EN·KO). 상류에서 가져온 것은 없다.

- 새 파일: `skills/ux-mode/references/settings.md`. 해당 화면을 계획하거나 만들거나 검토할 때만 읽는다. 연결한 곳은 `skills/ux-mode/playbooks/`의 `decide.md`, `sketch.md`, `realize.md`, `review.md`이고, 출처는 `skills/ux-mode/PROVENANCE.md`에 있다.

## 2026-12-24 출시 화면의 작은 모양 수정 경로 추가

출시된 화면의 간격·크기·색 같은 모양만 고치는 직접 요청이 화면 정의, DS 정합, 코드 분리, 갤러리 등록 때문에 멈추거나 커지지 않게 했다(EN·KO). 전후 캡처와 사용자 승인은 그대로다. 상류에서 가져온 것은 없다.

- `skills/ux-mode/playbooks/realize.md`: 「출시 화면의 작은 모양 수정」을 더했다.
- `skills/ux-mode/SKILL.md` 「시작 전」: 이 경로는 DS 상태 선언, DS나 화면 정의의 위치 선언, DS 정의가 없어도 진행한다.
- `skills/poteto-mode/playbooks/ui-conformance.md` 절차 4·5: `realize`에 따라 갤러리에 등록하지 않은 화면을 뺀다.

## 2026-12-25 고정된 스케치 틀

스케치마다 보는 도구를 새로 만들어 목록이 화면을 가리고, 겹치는 제목과 버튼이 남는 일을 줄이려고 고쳤다(EN·KO). 상류에서 가져온 것은 없다.

- 새 파일: `skills/ux-mode/templates/sketch-board.html`. 한 줄 흐름 목록, 안 전환, 위치를 눌러 적는 코멘트가 들어 있다. 세로 휠만 있는 마우스로도 옆으로 넘길 수 있게, 목록은 휠로 움직이고 화면 줄의 스크롤 막대는 늘 창 안에 보인다. KO와 함께 쓴다.
- `skills/ux-mode/playbooks/sketch.md`: 2단계는 틀을 복사해 쓰고, 4단계와 완료 조건에 클릭 확인과 중복 확인을 더했다. 중간에 보여줄 때도 상태마다 제목과 행동을 목록으로 뽑아 대조하고, 필요한 이유가 없는 행동은 뺀다. 안 전환 버튼을 새로 만들지 말라고 적은 것은 `prototype.md` 4단계가 만들라고 하기 때문이다. 화면 크기가 여럿이면 크기마다 보드와 링크를 둔다. 흐름 화살표에는 틀이 누를 요소를 찾을 수 있게 그 요소의 문구를 붙인다.
- `skills/ux-mode/templates/screen.md` 「lo-fi 시안」 칸: 화면 크기마다 링크를 적는다.
- `skills/ux-mode/references/flow-ia.md` 「중복」: 겹치는 헤더 제목과 본문 제목, 뒤로나 닫기와 같은 일만 하는 버튼을 중복에 넣고, 남길 행동을 적었다.
- `skills/ux-mode/references/form.md` 「단계 표시」: 단계 수가 달라지면 틀린 숫자를 보이지 않고, 본문 제목만으로 어느 단계인지 알 수 없을 때만 이름을 보인다.

## 2026-12-26 스케치 모음 틀과 그룹

흐름과 화면이 많은 스케치에서 원하는 것을 찾기 쉽게 하고, 스케치 모음을 매번 새로 만들지 않게 했다(EN·KO). 상류에서 가져온 것은 없다.

- 새 파일: `skills/ux-mode/templates/sketch-index.html`. 열 때마다 보드(`?data`)에서 이름, 흐름, 화면, 그룹을 읽어 UX Flows와 Screens 탭으로 보인다. 보드 파일만 적는다. 읽지 못한 보드와 그룹에 빠진 항목은 경고로 보인다. KO와 함께 쓴다. 이전 틀의 보드는 읽지 못하므로 내용을 새 틀로 옮긴다.
- `skills/ux-mode/templates/sketch-board.html`: `GROUPS`로 묶으면 위쪽 탭은 열린 그룹만 보인다. “전체 보기” 대신 모음으로 가는 “목록으로”를 보이고, `BOARD.list`가 `''`일 때만 “전체 보기”가 남는다. `GROUPS`가 없는 이전 보드 내용은 모든 탭을 보인다. 위치를 눌러 적는 코멘트 기능은 앱 안 브라우저의 주석 도구가 더 편해 뺐다.
- `skills/ux-mode/playbooks/sketch.md`: 모든 세션이 첫 초안부터 AGENTS의 시안 위치 한 폴더에 만들고 갤러리 하나에 더한다. 세션마다 따로 만들어 목록이 갈라졌기 때문이다. 대상 화면의 보드와 그 줄만 고치고, 채택된 시안은 새 안이 채택될 때까지 남긴다.
- 같은 날 실제로 써 본 세션들의 의견으로 보완: `sketch.md`에 로컬 서버로 여는 때, 커밋 전 보드의 주인 확인, 캡처를 허용하지 않는 프로젝트의 완료 판정(`N/A`), 저장소 밖에 있는 정의 초안의 링크를 더했다. `sketch-index.html`은 파일로 열어 하나도 읽지 못했을 때 그 원인과 여는 방법을 먼저 보인다.
- `integrations/project-contract.md`: 선택 선언 「시안 위치」를 더했다. 없으면 화면 정의 위치의 `sketches/`다.
- `skills/ux-mode/templates/screen.md` 「lo-fi 시안」 칸: 링크를 시안 위치 기준으로 적는다.

## 2026-12-26 WBS 화면의 완료 표시

`skills/poteto-mode/scripts/wbs/wbs.py`의 `html --issues`가 완료로 닫힌 Issue의 작업 이름에 취소선을 긋는다. 상류에서 가져온 것은 없다.

## 2026-12-26 Lean 4 같은 증명 언어 저장소 지원

증명 언어로 된 저장소에서 빈 증명을 통과로 보거나, 증명이 있는 코드에 모델을 따로 만들거나, 정답 표본에 규칙을 끼워 맞추는 일을 막으려고 고쳤다(EN·KO). 상류에서 가져온 것은 없다.

- `references/common/testing.md` 「정적 검사」: Lean 4 행, 빈 증명 검사, Lean의 lint 설정, 기본 빌드 대상에서 빠진 파일의 빌드를 더했다. 명령과 설정은 Lean 4.37.1에서 확인했다.
- `skills/poteto-mode/playbooks/hillclimb.md` 1단계: 정답 표본과의 일치율을 올리려고 판정 규칙, 정책, 문턱값을 바꾸는 데 쓰지 않는다. 속도·메모리·용량 측정은 그대로다.
- `skills/create-formal-verification-skill/SKILL.md` 「질문이 도구를 고르게 한다」: 검증할 제품 코드가 증명 언어면 그 언어의 증명을 먼저 쓴다.

## 2026-12-27 lo-fi 시안의 플랫폼별 크기

DS가 없을 때 플랫폼과 상관없는 크기로 그려, 구현하면 한 화면에 들어오는 양이 달라지는 일을 막으려고 고쳤다(EN·KO). 상류에서 가져온 것은 없다.

- `skills/ux-mode/playbooks/sketch.md` 2단계 「크기」: 쓰는 중인 DS, 기존 화면, 승인된 기반 DS, 플랫폼 기본값 순서로 높이·간격·글자 크기만 따른다. 색, 서체, 모양은 여전히 담지 않으며, DS 채택은 `recon`의 승인을 그대로 받는다. iOS와 Android 휴대폰은 보드 하나로 그리고, 골격이 다른 화면만 더한다.
- `skills/ux-mode/templates/sketch-board.html`: `BOARD.sizes`로 `android`(Material 3), `ios`(Apple HIG), `desktop`(shadcn/ui)을 고른다. 값은 `skills/ux-mode/references/systems/`에서 왔다. HIG는 바와 버튼의 높이를 공개하지 않아 글자 크기만 바꾼다.
