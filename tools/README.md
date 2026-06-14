# tools/ — 검증 & 테스트 도구

Python만 있으면 됩니다(LLM·GPU 불필요). 모든 경로는 어디서 실행하든 자동으로 Vault 루트를 찾습니다.

## 1. 그래프 무결성 검증 — `validate_graph.py`

```powershell
python tools\validate_graph.py
```

검사: graph.json 파싱 · 중복 id · **stats 일치** · 노드 path 파일 존재 · **concepts/stubs 폴더 ↔ 노드 양방향 일치** · 엣지 양끝·타입 · 자기참조/중복 엣지 · **고아 노트** · alias 중복 · **본문 `[[ ]]` 링크 해석**.

- `❌ 오류` 있으면 **종료코드 1** (CI/커밋 훅에 걸기 좋음)
- `⚠ 경고`는 정상 흐름: 미해결 링크 = 아직 안 만든 Stub/Link Prediction 후보
- 자료 이관·Stub 채우기 후 **매번 이걸 돌려 그래프가 깨지지 않았는지** 확인하세요.

## 2. 질의 테스트 — `query_graph.py`

```powershell
python tools\query_graph.py "검색어"
python tools\query_graph.py "검색어" --top 5
python tools\query_graph.py                # 인자 없으면 filled 허브 목록
```

graph.json만 읽어(전체 grep 없이) 키워드와 맞는 핵심 노드 + **타입별 이웃(동의어/상위/하위/관련/근거)** + **탐색 경로**를 출력합니다. Graphify 효율성과 동의어 자동 병합(예: "코덱시안"→Claudian)을 직접 검증할 수 있습니다.

## 3. 웹 UI (그래프 탐색기 + Ollama 챗) — `serve_ui.py`

```powershell
python tools\serve_ui.py        # http://127.0.0.1:8744 자동 오픈
```

표준 라이브러리만 사용(pip 설치 0). 단일 `ui/index.html`(외부 CDN 0)을 띄워:
- **SVG 지식그래프** — 노드 클릭→카드, 드래그·휠 줌, status/tag 필터, 엣지 타입별 색
- **카드 패널** — 마크다운 렌더 + `[[링크]]` 클릭 이동 + 그래프 관계
- **검색** — 동의어 자동매칭(예: "코덱시안"→Claudian) → 그래프 하이라이트
- **Ollama 챗** — 그래프 검색으로 컨텍스트를 모아 로컬 Ollama에 질의(RAG), 답변+근거+탐색경로

환경변수:
- `LLMWIKI_UI_PORT` (기본 `8744`)
- `OLLAMA_HOST` (기본 `http://localhost:11434`) · `OLLAMA_MODEL` (기본 `gemma3:1b`)
- Ollama 미구동이어도 **탐색·검색은 정상 동작**(챗만 안내 메시지). 모델 받기: `ollama pull gemma3:1b`

`graph_core.py` — 위 3개 도구가 공유하는 코어(로드·매칭·이웃·검색·카드 컨텍스트). 직접 실행하지 않음.

## 무엇을 "검증/테스트" 하는가
- **구조 정합성** → `validate_graph.py` (결정론적, 항상 같은 결과)
- **검색 동작** → `query_graph.py` / 웹 검색창 (원하는 노드가 잡히는지, 관계가 맞는지)
- **시각 탐색·RAG** → `serve_ui.py` (그래프·카드·Ollama 챗)
- **사실 정확성(내용)** → 각 개념카드 하단 `## Facts`의 `· 출처:` 로 원본 대조 (사람 검수)
