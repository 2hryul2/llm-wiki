# -*- coding: utf-8 -*-
"""
LLM wiki 지식 그래프 무결성 검증기 (결정론적, LLM 불필요).

사용법:
    python tools/validate_graph.py

검사 항목:
  [구조]   graph.json 파싱 / 필수 필드 / 중복 노드 id
  [통계]   stats(nodes/edges/stubs/orphans)가 실제와 일치하는가
  [파일]   노드 path 파일 존재 / concepts·stubs 폴더 ↔ 노드 양방향 일치 / status·폴더 일치
  [엣지]   양끝 노드 존재 / 엣지 타입 유효 / 자기참조 / 중복 엣지
  [고아]   연결 0인 노드
  [별칭]   동일 alias가 여러 노드에 중복(자동병합 충돌)
  [링크]   개념 본문 [[ ]] 가 노드 id/alias로 해석되는가 (미해결은 경고=Stub 후보)

종료코드: 오류 있으면 1, 없으면 0.
"""
import json, re, sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[1]
GRAPH = ROOT / "graph.json"
VALID_EDGE_TYPES = {"synonym", "broader", "narrower", "related", "evidence"}

errors, warns, oks = [], [], []
def err(m): errors.append(m)
def warn(m): warns.append(m)
def ok(m): oks.append(m)

# ---- [구조] graph.json ----
if not GRAPH.exists():
    print("❌ graph.json 없음:", GRAPH); sys.exit(1)
try:
    G = json.loads(GRAPH.read_text(encoding="utf-8"))
except Exception as e:
    print("❌ graph.json 파싱 실패:", e); sys.exit(1)
ok("graph.json 파싱 성공")

nodes = G.get("nodes", [])
edges = G.get("edges", [])
stats = G.get("stats", {})

ids = [n.get("id") for n in nodes]
idset = set(ids)
# 중복 id
dups = sorted({i for i in ids if ids.count(i) > 1})
if dups: err(f"중복 노드 id: {dups}")
else: ok("중복 노드 id 없음")
# 필수 필드
for n in nodes:
    for f in ("id", "title", "path", "status"):
        if not n.get(f):
            err(f"노드 필수 필드 누락({f}): {n.get('id', n)}")
    if n.get("status") not in ("filled", "stub"):
        err(f"status 값 오류: {n.get('id')} -> {n.get('status')}")

# ---- [파일] 노드 path 존재 + 폴더/상태 일치 ----
for n in nodes:
    p = ROOT / n.get("path", "")
    if not p.exists():
        err(f"노드 파일 없음: {n.get('id')} -> {n.get('path')}")
    st, path = n.get("status"), n.get("path", "")
    if st == "filled" and not path.startswith("concepts/"):
        warn(f"filled 인데 concepts/ 아님: {n.get('id')} ({path})")
    if st == "stub" and not path.startswith("stubs/"):
        warn(f"stub 인데 stubs/ 아님: {n.get('id')} ({path})")

# ---- [파일] 폴더 ↔ 노드 양방향 ----
def md_titles(folder, *exclude):
    d = ROOT / folder
    if not d.exists(): return set()
    return {f.stem for f in d.glob("*.md") if f.name not in exclude}

concept_files = md_titles("concepts", "_TEMPLATE.md")
stub_files = md_titles("stubs", "README.md")
node_by_id = {n["id"]: n for n in nodes if n.get("id")}

for t in concept_files:
    n = node_by_id.get(t)
    if not n: err(f"concepts/{t}.md 에 대응하는 노드 없음")
    elif n["status"] != "filled": warn(f"concepts/{t}.md 인데 노드 status={n['status']}")
for t in stub_files:
    n = node_by_id.get(t)
    if not n: err(f"stubs/{t}.md 에 대응하는 노드 없음")
    elif n["status"] != "stub": warn(f"stubs/{t}.md 인데 노드 status={n['status']}")
if not [m for m in errors if ".md 에 대응" in m]:
    ok(f"파일↔노드 양방향 일치 (concepts {len(concept_files)} / stubs {len(stub_files)})")

# ---- [엣지] ----
seen_edges = set()
for e in edges:
    fr, to, ty = e.get("from"), e.get("to"), e.get("type")
    if fr not in idset: err(f"엣지 from 노드 없음: {fr} -> {to}")
    if to not in idset: err(f"엣지 to 노드 없음: {fr} -> {to}")
    if ty not in VALID_EDGE_TYPES: err(f"엣지 타입 오류: {fr}->{to} ({ty})")
    if fr == to: err(f"자기참조 엣지: {fr}")
    key = (fr, to, ty)
    if key in seen_edges: warn(f"중복 엣지: {fr} -{ty}-> {to}")
    seen_edges.add(key)
if not [m for m in errors if m.startswith("엣지")]:
    ok(f"엣지 {len(edges)}개 양끝·타입 정상")

# ---- [고아] ----
deg = {i: 0 for i in idset}
for e in edges:
    if e.get("from") in deg: deg[e["from"]] += 1
    if e.get("to") in deg: deg[e["to"]] += 1
orphans = sorted([k for k, v in deg.items() if v == 0])
if orphans: warn(f"고아 노트(연결 0): {orphans}")
else: ok("고아 노트 없음")

# ---- [통계] ----
real = {
    "nodes": len(nodes),
    "edges": len(edges),
    "stubs": sum(1 for n in nodes if n.get("status") == "stub"),
    "orphans": len(orphans),
}
for k, v in real.items():
    if stats.get(k) != v:
        err(f"stats.{k} 불일치: 기록={stats.get(k)} 실제={v}")
if not [m for m in errors if m.startswith("stats")]:
    ok(f"stats 일치 {real}")

# ---- [별칭] 충돌 ----
alias_map = {}
for n in nodes:
    for a in (n.get("aliases") or []):
        alias_map.setdefault(a.lower(), []).append(n["id"])
for a, owners in alias_map.items():
    if len(owners) > 1:
        warn(f"alias 중복 '{a}' -> {owners}")
    if a in {i.lower() for i in idset} and owners and owners[0].lower() != a:
        warn(f"alias '{a}' 가 다른 노드 id와 충돌")

# ---- [링크] 본문 [[ ]] 해석 ----
resolve = {i.lower() for i in idset} | set(alias_map.keys())
link_re = re.compile(r"\[\[([^\[\]]+?)\]\]")
unresolved = {}
for f in (ROOT / "concepts").glob("*.md"):
    if f.name == "_TEMPLATE.md": continue
    text = f.read_text(encoding="utf-8")
    for m in link_re.findall(text):
        target = m.split("|")[0].split("#")[0].strip()
        if not target:
            continue  # `[[ ]]` 같은 예시 표기 무시
        if target.lower() not in resolve:
            unresolved.setdefault(target, set()).add(f.stem)
if unresolved:
    warn(f"미해결 위키링크 {len(unresolved)}종 (Stub/Link Prediction 후보):")
    for t, srcs in sorted(unresolved.items()):
        warns.append(f"    [[{t}]]  ← {', '.join(sorted(srcs))}")
else:
    ok("모든 본문 위키링크가 노드/alias로 해석됨")

# ---- 출력 ----
print("=" * 60)
print(f"  LLM wiki 그래프 검증  ({GRAPH})")
print("=" * 60)
for m in oks:   print("  ✅", m)
for m in warns: print("  ⚠ ", m)
for m in errors:print("  ❌", m)
print("-" * 60)
print(f"  통과 {len(oks)} / 경고 {len(warns)} / 오류 {len(errors)}")
print("=" * 60)
sys.exit(1 if errors else 0)
