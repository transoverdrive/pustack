# registry: <제품>

> DS 정의 위치(AGENTS 선언)의 registry에 둔다. 파일 형식은 프로젝트가 정하며(기본 `registry.json`), 기존 ID·형식이 있으면 매핑해 쓴다. 늘 현재 상태로 고쳐 쓴다.

## 항목

| id | name | status | contract_ref | canon | uses | used_in | since | changelog_ref |
|---|---|---|---|---|---|---|---|---|
| <id> | <이름> | <`active`·`deprecated`> | <계약 경로> | <표면: 구현 경로> | <조합이면 안에서 쓰는 공유 컴포넌트의 id 목록. 없으면 빈칸> | <직접 쓰는 screen_id 목록> | <추가된 DS 버전> | <DS 결정 로그 항목> |
