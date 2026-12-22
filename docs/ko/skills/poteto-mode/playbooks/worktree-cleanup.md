### 워크트리와 시뮬레이터 정리

1. 스냅샷을 찍고 감사한다. `df -h /`를 기록한 뒤 `scripts/worktree-audit.sh [-b <pr-base-ref>] [repo-path]`를 실행한다(principle-build-the-lever). `-b`가 없으면 `MERGED`를 `origin/HEAD` 기준으로 검사하므로, PR이 다른 브랜치를 향하면 `-b origin/<branch>`를 넘긴다. `git worktree list`에서 읽은 경로를 쓰며, 손으로 입력하지 않는다. 손으로 입력한 `myrepo-worktrees/x`는 도구가 자기 폴더 아래 만든 워크트리를 놓치기 때문이다(principle-encode-lessons-in-structure). 각 워크트리를 크기, 나이, 병합 상태, 미커밋 작업, PR 상태, 건드린 최신 대화로 분류하고 버킷을 제안한다. 전사(transcript) 검사는 느리므로 백그라운드로 돌린다. 지원 호스트에는 스크립트가 읽을 수 있는 대화 기록이 없으므로 최신 대화 칸이 비고, `verify-recent-chat`은 나오지 않으며, `safe`는 병합됐거나 PR이 있다는 뜻일 뿐, 대화에서 쓰이는지는 확인하지 않았다.
2. 버킷은 조언이지 허락이 아니다. 고정한 대화와 활성 대화가 진짜 산출물이다(principle-prove-it-works). 그 집합을 사용자에게서나 호스트 대화 목록에서 받아 후보마다 대조한다. 레버가 `safe`로 찍은 워크트리를 사용자가 고정해 둔 적이 있으므로, 고정 집합이 이긴다.
3. 지우기 전에 쓰임을 확인한다. 후보마다 서브에이전트를 흩뿌려 전사를 읽게 하고, 대화가 고정됐는지 진행 중인지, 어떤 워크트리를 건드리는지 보고하게 한다(principle-guard-the-context-window, 전사는 부피가 크다). 고정된 대화는 arena와 재현 트리를 백그라운드 서브에이전트로 형제 워크트리에 띄웠을 수 있으며, 이름이 호스트 대화 목록에 한 번도 안 올라도 쓰이는 중이다. Subagents 섹션대로 각 서브에이전트의 추론 수준을 일에 맞게 고른다.
4. 되돌릴 수 없는 손실 앞에서 멈춘다. `wip:N`은 추적 중인 미커밋 편집 N개다. diff를 보여 주고 먼저 결정을 받는다. 깨끗한 워크트리를 지우는 것은 브랜치에서 복구되지만 미커밋 작업은 사라지기 때문이다. `scratch:N`은 추적되지 않는 일회용이므로 버려도 되지만, 파일을 이름으로 밝힌다. Autonomy대로라면 깨끗하고 병합됐고 쓰이지 않는 것은 진행한다. `wip`과 쓰이는 중은 멈춘다.
5. 확정된 집합을 정리한다. 경로마다 `git worktree remove --force <path>`. 무시된 빌드 산출물 때문에 디렉터리가 살아남으면 `rm -rf`로 지운 뒤 `git worktree prune`. 브랜치 ref는 살아남으므로 커밋은 하나도 잃지 않는다. `df -h /`와 목록 다시 보기로 확인한다.
6. 시뮬레이터와 다른 회수 수단. 시뮬레이터가 보통 다음으로 큰 수확이다. `xcrun simctl --set testing delete all`(XCTestDevices 복제본), `xcrun simctl delete unavailable`, 그리고 `xcrun simctl runtime list` 뒤에 옛 런타임은 `runtime delete <id>`. 더 필요하면 Xcode `DerivedData`와 `iOS DeviceSupport`, 패키지 캐시(pnpm, uv, brew, yarn). 사용자가 두라고 말하지 않은 캐시만 비운다.

사용자 상태를 지우는데 코드 리뷰가 실수를 잡아 주지 않는 유일한 플레이북이므로, 위의 관문이 곧 리뷰다.

**답변:** 전후의 `df -h /`와 회수한 용량, 정리한 워크트리, 보류한 것마다 한 줄 이유(어떤 대화가 쓰는지, 또는 미커밋 작업).
