# Graph Report (전체 요약)

> Codexian이 질문을 받을 때 **가장 먼저 읽는 요약본**입니다. 무거운 검색 대신 이 페이지와 `graph.json`만으로 핵심 노드 2~3개를 식별합니다.

- **최종 갱신:** 2026-06-14
- **노드(개념카드):** 69개 (filled 22 / stub 47)
- **엣지(관계):** 87개
- **Stub(빈 노트):** 47개
- **고아 노트(Orphan):** 0개
- **출처:** NotebookLM 1·2·3차 이관 + Link Prediction 1·2차 + Gemma 온톨로지 정리
- **검수 대기(Pending):** 0건 (진실의 원천 동의어 건 → A 별도 유지로 해결)

## 핵심 개념 지도 (filled 22)

### A. LLM wiki 방법론
- **[[LLM wiki]]** — 루트. ↓[[Graphify]]·[[Graph-RAG 재사용 패턴]]
- **[[Graphify]]** · **[[Graph-RAG 재사용 패턴]]** — 지식지도 구축·설명가능 검색

### B. 로컬 실행 / 모델 / 최적화
- **[[Ollama]]** ↓[[Gemma]](→[[Gemma 3]]·[[Gemma 4]])·[[Phi 4 Mini]]·[[Qwen]] · **[[LM Studio]]** · **[[DeepSeek R1]]**
- **[[GGUF Quantization]]** ↓[[Q4_K_M]] / ↔[[llama.cpp]]·[[Model Optimization]]

### C. 옵시디언 플러그인 (↑[[Obsidian Plugin]] → [[Obsidian]])
- **[[Smart Connections]]** · **[[Obsidian Copilot]]** · **[[Text Generator]]** · **[[Local GPT]]** · **[[Smart Composer]]**

### D. 에이전트 / 연결
- **[[Claudian]]** · **[[MCP Server Filesystem]]** ↑[[MCP(Model Context Protocol)]] / ↔[[Anthropic]]·[[Claude Code]]

### E. 앤스로픽 데이터 분석 프레임워크 (신규 클러스터, 4층)
- **[[앤스로픽 데이터 분석 프레임워크]]** — ↑[[데이터 분석 자동화]] / ↔[[Anthropic]]·[[AI Agent]]
  - 1층 **[[표준 데이터셋]]** ↓[[메타데이터]] / ↔[[CICD 훅]]
  - 2층 **[[진실의 원천]]** · **[[시멘틱 레이어]]** _(stub)_
  - 3층 **[[스킬]]** ↓[[지식 스킬]](↔[[참고 문서]])·[[언북 스킬]](↓[[적대적 검토]])
  - 4층 **[[검증]]** ← [[적대적 검토]]
  - 거버넌스 **[[CICD 훅]]** — 문서·코드 동시 수정 강제

## Stub 대기 목록 (47)

(기존 41) + 데이터 분석 자동화 · 메타데이터 · 시멘틱 레이어 · 검증 · 참고 문서 · 진실의 원천

## 검수 대기 (Pending)

_없음._ ✅ 표준 데이터셋 ↔ 진실의 원천 → **A) 별도 유지 확정**(2026-06-14). `pending/`에 해결 기록 보관.

## 고아 노트 / 링크 제안 (Link Prediction)

3차 본문에 등장하나 매니페스트 엣지에 없어 미등록한 개념(자동생성 보류):
- [[데이터 사이언티스트]] — 프레임워크 본문 언급 (편입 검토)

### 교차 배치 병합 처리 (P5/P2)
- `앤스로픽` → [[Anthropic]] alias 흡수 · `AI 에이전트` → [[AI Agent]] alias 흡수
- `절차적 지식` → [[스킬]] 동의어(alias) · `실시간 검증` → [[적대적 검토]] 동의어(alias) — 별도 노드 생성 안 함
- `CI/CD 훅` → 파일명 `CICD 훅`(슬래시 회피), `CI/CD 훅`은 alias

---

### 운영 메모
- 신규 사실은 새 노트 남발 대신 기존 개념카드 하단 `## Facts`에 한 줄씩 추가(복리 성장).
- 대규모 구조 개편/태깅은 `pending/`에 두고 사용자 승인(👍/👎) 후 반영.
- 동의어(aliases) 자동 병합 예: "앤스로픽"→[[Anthropic]], "AI 에이전트"→[[AI Agent]], "절차적 지식"→[[스킬]], "GGUF"→[[GGUF Quantization]].
