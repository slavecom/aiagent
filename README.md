# itedunet AI 광고팀

AI 에이전트 협업 프로젝트를 단계별로 설계하고, 목적 → 대화 → 결정 → 프롬프트 변경 → 작업 → 검증 → 교육과정으로 연결하는 공개용 설계 저장소입니다.

- [통합 설계도 (GitHub Pages)](https://slavecom.github.io/aiagent/)
- [현재 HTML 파일](index.html)
- [작업·기록 규칙](AGENTS.md)
- [데이터 및 배치 플로우 규격](docs/record-model.md)

> 공개 저장소입니다. 여기에 저장되는 모든 내용 및 커밋 이력은 공개됩니다. 원본 대화, 계정 정보, 비밀번호, 토큰, 개인 정보, 고객 자료 및 비공개 업무 내용은 등록하지 않습니다. 승인된 공개 요약만 저장합니다. HTML에서 추가한 기록은 로컬 초안이며 GitHub에 자동 저장되지 않습니다.

## 구조
| 경로 | 내용 |
|---|---|
| `index.html` | 7개 화면의 공개 설계 스냅샷 |
| `data/project.json` | 목적·구축 단계·운영 흐름·시험·요일 테마 기준 |
| `data/goals/` | 목적 기록 지침 및 양식 |
| `data/agents/` | 에이전트 역할·상태·실행 후보 |
| `data/prompts/` | 공개 가능한 버전별 프롬프트 기준선 |
| `data/discussions/` | 공개용 토론 요약 양식 |
| `data/decisions/` | 의사결정 및 근거 양식 |
| `data/development/` | 개발 작업·검증 기록 양식 |
| `data/events/` | 배치/변경 계보의 단일 기준 이벤트(1건 1파일) |
| `curriculum/` | 개발 단계별 교육과정 모듈 |
| `web/` / `scripts/` | HTML 템플릿 및 스냅샷 생성기 |

## 현재 상태
v0.3 · Antigravity가 조사하고 Codex가 총괄·제작하며 Claude CLI가 독립 검토한다. 기본 매체 4곳과 추가 매체는 LMS 일지에서 관리한다. 동일 원고도 계정별 원장 승인이 필요하다. 자동 발행은 운영 검증 전이다.

## HTML 갱신
승인된 공개용 데이터 파일을 편집한 후 로컬에서 `python3 scripts/build_snapshot.py`를 실행하면 `index.html`이 갱신됩니다. 데이터와 HTML을 함께 커밋합니다. 자동 빌드, 서버 자동 실행, Slack 또는 게시 연동은 아직 설정하지 않았습니다.

### 개발 배치 플로우
[개발 배치 플로우](https://slavecom.github.io/aiagent/#trace)는 주제와 세부 개발 작업별 카드를 시간순으로 보여준다. [flow.json](data/development/flow.json)에서 작업 구성을 관리하고 [이벤트](data/events/)에서 날짜·발신자·수신자·원인·수정 전후·검증·후속 관계를 보존한다.
