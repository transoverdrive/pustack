### PR 열기

trunk에서 딴 브랜치에서 작업하고, 무관한 작업을 섞지 않는다. 작고 반영 가능한 커밋들로 rebase한다. 다른 세션과 작업 트리를 함께 쓰는 동안에는 공유 브랜치를 rebase하지 않는다. 커밋 전에 diff에 `/deslop`을 실행한다. poteto-mode 「양보 불가 항목」에 따라 이미 정리한 줄은 뺀다. 다른 세션과 같은 작업 트리를 쓰면 자기가 바꾼 것만 커밋한다. 먼저 `git diff --cached -- <경로>`로 공유 index에 그 경로의 남이 staged한 변경이 있는지 본다. 있으면 그 경로는 커밋하지도 reset하지도 않고 그 세션에 알린다. 없으면 작업 트리 밖의 임시 index를 `GIT_INDEX_FILE=<임시 파일> git read-tree HEAD`로 HEAD에서 만들고, 자기 변경(새 파일, 같은 파일의 자기 hunk)만 올려 커밋한 뒤 임시 파일을 지운다. 커밋 직후 `GIT_INDEX_FILE` 없이(export했으면 해제하고) `git reset -q -- <경로>`로 공유 index의 그 경로를 HEAD에 맞춰, 다음 공유 커밋이 방금 커밋을 되돌리지 않게 한다. 같은 파일에 남의 미커밋 hunk가 있다는 이유로 자기 커밋을 미루지 않는다.

제목: `type(scope): subject` 형식으로, 변경을 대표하는 실제 심볼이 있으면 명명한다. 본문: 40줄 미만의 1분 브리핑으로, 아래 `##` 제목들을 순서대로 쓰고 비어 있는 것은 뺀다: `## Why`, `## What changed`, `## Scope`, `## Tradeoffs`(리뷰어가 어차피 물을 기각된 대안에만), `## Blast Radius`, `## Verification`.

후속 작업은 베이스 브랜치로 스택한다. PR은 실행의 PR 도구로 `draft: false` 상태로 연다. 그런 도구가 없으면 `gh pr create`를 `--draft` 없이 쓰고, Origin CLI가 저장소를 해석하면 `origin pr create --status open`을 쓴다. PR을 연다고 babysit이 시작되지는 않는다.
