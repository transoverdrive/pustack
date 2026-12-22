---
name: principle-migrate-callers-then-delete-legacy-apis
description: "구 호출자가 남은 상태에서 새 내부 API를 도입할 때 적용한다. 호환 레이어를 유지하지 말고 같은 흐름에서 호출자를 마이그레이션하고 구 API를 삭제한다."
disable-model-invocation: true
---

# 호출자를 마이그레이션한 뒤 레거시 API를 삭제한다

- 새 계약을 단언하도록 테스트를 갱신하고, 리팩터 전 구현 세부사항만 지키는 테스트는 삭제한다

**적용 시점:**
- 외부 사용자가 하위 호환성에 의존하지 않는다
- 프로젝트가 조율된 호환성 파괴 변경을 감당할 수 있다
- 새 API가 단순화 또는 리팩터 작업의 일부이다
