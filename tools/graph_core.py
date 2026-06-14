# -*- coding: utf-8 -*-
"""
LLM wiki 그래프 공용 코어 (CLI·서버 공유 SoT, 표준 라이브러리만).

graph.json 로드 + 키워드 매칭(score) + 이웃 탐색(neighbors) + 검색(search) +
노드 카드 마크다운에서 개요/Facts 추출(card_context). LLM·외부 의존성 불필요.
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GRAPH_PATH = ROOT / "graph.json"

KOR = {"synonym": "동의어", "broader": "상위", "narrower": "하위",
       "related": "관련", "evidence": "근거"}


def load_graph():
    """graph.json 을 읽어 (G, nodes_by_id, edges) 반환."""
    G = json.loads(GRAPH_PATH.read_text(encoding="utf-8"))
    nodes_by_id = {n["id"]: n for n in G["nodes"]}
    return G, nodes_by_id, G["edges"]


def neighbors(nid, edges):
    """nid 에 연결된 (방향, 타입, 상대id, note) 목록."""
    out = []
    for e in edges:
        if e["from"] == nid:
            out.append(("→", e["type"], e["to"], e.get("note", "")))
        if e["to"] == nid:
            out.append(("←", e["type"], e["from"], e.get("note", "")))
    return out


def score(n, q):
    """노드 n 과 질의 q 의 일치 점수. 완전일치(id/alias)=100, 부분=70, 요약=40, 토큰=20."""
    ql = q.lower().strip()
    if not ql:
        return 0
    hay_id = n["id"].lower()
    aliases = [a.lower() for a in (n.get("aliases") or [])]
    summ = (n.get("summary") or "").lower()
    if ql == hay_id or ql in aliases:
        return 100
    if ql in hay_id or any(ql in a for a in aliases):
        return 70
    if ql in summ:
        return 40
    if any(tok in hay_id or tok in summ for tok in ql.split()):
        return 20
    return 0


def search(query, G, top=3, filled_only=False):
    """질의로 노드 랭킹 → 상위 top 개 반환(점수>0)."""
    cands = G["nodes"]
    if filled_only:
        cands = [n for n in cands if n.get("status") == "filled"]
    ranked = sorted(((score(n, query), n) for n in cands), key=lambda x: -x[0])
    return [n for s, n in ranked if s > 0][:top]


def explain_path(query, node, edges, hops=2):
    """설명가능 탐색 경로 문자열 구성."""
    parts = [f'질의 "{query}"', f'[[{node["id"]}]] 식별']
    for d, t, other, note in neighbors(node["id"], edges)[:hops]:
        parts.append(f"'{KOR[t]}' 엣지 → [[{other}]]")
    parts.append(f'원본 {node["path"]} 참조')
    return " ➔ ".join(parts)


# ---- 카드 본문 추출 (RAG 컨텍스트용) ----
_SEC = re.compile(r"^##\s+(.+?)\s*$", re.M)


def card_context(node, max_chars=900):
    """노드 카드 파일에서 정의(인용)+개요+Facts 를 뽑아 컨텍스트 문자열로."""
    p = ROOT / node["path"]
    if not p.exists():
        return node.get("summary", "")
    text = p.read_text(encoding="utf-8")
    # frontmatter 제거
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            text = text[end + 4:]
    # 섹션 분해
    sections, cur, buf = {}, "_head", []
    for line in text.splitlines():
        m = _SEC.match(line)
        if m:
            sections[cur] = "\n".join(buf).strip()
            cur, buf = m.group(1), []
        else:
            buf.append(line)
    sections[cur] = "\n".join(buf).strip()
    head = sections.get("_head", "")
    overview = sections.get("개요", "")
    facts = sections.get("Facts", "")
    ctx = f"[{node['id']}] {node.get('summary','')}\n{head}\n{overview}\nFacts:\n{facts}".strip()
    ctx = re.sub(r"\n{3,}", "\n\n", ctx)
    return ctx[:max_chars]
