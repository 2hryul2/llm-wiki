# -*- coding: utf-8 -*-
"""
LLM wiki Graphify식 질의 테스트 (graph.json만 읽음, LLM 불필요).

전체 검색(grep) 대신 graph.json에서 키워드와 일치하는 핵심 노드를 찾고,
타입별 이웃과 '탐색 경로'를 출력해 검색 동작을 검증한다.
핵심 로직은 graph_core.py(서버와 공유)에서 가져온다.

사용법:
    python tools/query_graph.py "검색어"
    python tools/query_graph.py "검색어" --top 5
    python tools/query_graph.py            # 인자 없으면 filled 허브 목록
"""
import sys
import graph_core as gc

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

G, nodes, edges = gc.load_graph()
KOR = gc.KOR

# 인자 파싱
args = sys.argv[1:]
top = 3
if "--top" in args:
    i = args.index("--top"); top = int(args[i + 1]); del args[i:i + 2]
query = " ".join(args).strip()

if not query:
    print("핵심 허브(filled) 목록 — 키워드를 주면 질의합니다:\n")
    for n in G["nodes"]:
        if n["status"] == "filled":
            print(f"  • {n['id']:30} {n.get('summary','')}")
    print(f"\n사용: python tools/query_graph.py \"<검색어>\"")
    sys.exit(0)

hits = gc.search(query, G, top=top)

print("=" * 64)
print(f"  질의: \"{query}\"   (graph.json {len(nodes)}노드 탐색, 전체검색 없음)")
print("=" * 64)
if not hits:
    print("  일치 노드 없음. alias/요약에 없는 새 개념일 수 있습니다 (Stub 후보).")
    sys.exit(0)

for rank, n in enumerate(hits, 1):
    tag = "✅filled" if n["status"] == "filled" else "·stub"
    print(f"\n[{rank}] {n['id']}  ({tag})")
    if n.get("aliases"): print(f"    동의어: {', '.join(n['aliases'])}")
    print(f"    요약: {n.get('summary','')}")
    print(f"    원본: {n['path']}")
    nb = gc.neighbors(n["id"], edges)
    if nb:
        by = {}
        for d, t, other, note in nb:
            by.setdefault(t, []).append(f"{d}[[{other}]]")
        print("    관계:")
        for t in ("synonym", "broader", "narrower", "related", "evidence"):
            if t in by:
                print(f"      - {KOR[t]:3}: {'  '.join(by[t])}")

print("\n" + "-" * 64)
print("  탐색 경로:", gc.explain_path(query, hits[0], edges))
print("=" * 64)
