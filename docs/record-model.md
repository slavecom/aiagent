# 배치 흐름과 변경 계보

운영 배치: 조사 → 매체별 토론 → 합의 정리 → 초안 및 이미지 → 검수 및 수정 → 대표 승인 → 게시 및 평가. 실제 자동 실행은 아직 구축되지 않았다.

설계 추적: 목적(goal) → 논의(dialogue) → 결정(decision) → 프롬프트 변경(prompt) → 작업(task) → 검증(verification) → 교육자료. 이 순서는 예시이며 parent는 실제 근거를 가리킨다.

## 단일 기준 데이터

`data/events/EV-*.json`: 기록마다 파일 한 개. ID는 불변이며 parent에서 실제 앞선 기록을 찾을 수 있다. 같은 목표에서 여러 후속 기록이 갈라질 수 있다. 여러 근거가 필요한 경우 공개 가능한 참조를 reason 또는 source에 기록한다.
- `kind`: goal, dialogue, decision, prompt, task, verification, general
- `stage`: data/project.json의 S00~S09
- `status`: 제안, 확인, 합의, 검증 대기, 검증 통과, 실패, 보류
- `before`, `after`: 공개 가능한 원문 또는 요약. 실제 원문이 없으면 미확인으로 표시.
- `source`: 공개용 근거 요약만. 내부 메시지/접근 제한 URL은 제외.
- `evidence`: 검증 결과 및 후속 작업.
- `promptId`, `version`: 프롬프트 수정이면 기존 버전 및 새 버전에 대응한다.
- `run`: 실제 배치 ID일 때만 입력. 설계 작업 ID는 DESIGN 접두어를 사용한다.

작업 기록과 프롬프트 적용 결과는 다른 개념이다. 설계 제안만으로 실제 배포를 완료 처리하지 않는다. 로컬 HTML 초안은 JSON 내보내기를 통해 검토하고 공개 가능한 부분만 GitHub 이벤트로 옮긴다.

## 개발 지도 데이터

`data/development/flow.json`은 주제 및 개발 작업을 정의한다. 각 작업은 고유 `WS-*` ID, 해당 단계, 초기 이벤트 순서, 다음 확인 문구를 가진다. 각 이벤트는 선택적으로 `workstream` ID를 가지고, 초기 목록에 없는 이벤트는 이를 우선 적용하며 없는 경우 부모/단계로 분류한다. 작업별 타임라인의 순서와 실제 parent 인과를 구별한다. `다음 확인` 카드는 계획으로만 표시한다.
