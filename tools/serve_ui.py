# -*- coding: utf-8 -*-
"""
LLM wiki UI 서버 — 표준 라이브러리만(pip 설치 0).

  python tools/serve_ui.py            # 127.0.0.1:8744, 브라우저 자동 오픈

라우트:
  GET  /                → tools/ui/index.html
  GET  /api/graph       → graph.json
  GET  /api/node?id=..  → 노드 카드 마크다운 (graph 등록 노드만, 경로순회 차단)
  GET  /api/search?q=.. → 랭킹 노드 + 이웃 + 탐색경로
  POST /api/chat        → Graphify 검색 → 컨텍스트 → 로컬 Ollama → 답변+근거

환경변수:
  LLMWIKI_UI_PORT (기본 8744) · OLLAMA_HOST (기본 http://localhost:11434) · OLLAMA_MODEL (기본 gemma3:1b)
"""
import json, os, sys, urllib.request, urllib.error, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import graph_core as gc

ROOT = gc.ROOT
UI_HTML = Path(__file__).resolve().parent / "ui" / "index.html"
PORT = int(os.getenv("LLMWIKI_UI_PORT", "8744"))
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gemma3:1b")

SYS_PROMPT = (
    "당신은 'Codexian' 지식 위키 비서다. 아래 [컨텍스트]에 주어진 내용만 근거로 한국어로 답하라.\n"
    "규칙: (1) 컨텍스트에 없는 내용은 지어내지 말고 '자료에 없음'이라 밝힌다. "
    "(2) 근거가 된 개념은 [[개념명]] 형식으로 인용한다. "
    "(3) 확실/추론/불확실로 신뢰도를 구분한다. (4) 간결하게 핵심부터."
)


def ollama_generate(question, context):
    prompt = f"{SYS_PROMPT}\n\n[컨텍스트]\n{context}\n\n[질문]\n{question}\n\n[답변]"
    payload = json.dumps({
        "model": OLLAMA_MODEL, "prompt": prompt, "stream": False,
        "options": {"temperature": 0.2},
    }).encode("utf-8")
    req = urllib.request.Request(
        f"{OLLAMA_HOST}/api/generate", data=payload,
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        data = json.loads(r.read().decode("utf-8"))
    return data.get("response", "").strip()


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):  # 조용히
        pass

    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False)
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        u = urlparse(self.path)
        q = parse_qs(u.query)
        try:
            if u.path == "/" or u.path == "/index.html":
                if not UI_HTML.exists():
                    return self._send(500, {"error": "index.html 없음"})
                return self._send(200, UI_HTML.read_text(encoding="utf-8"),
                                  "text/html; charset=utf-8")
            if u.path == "/api/graph":
                return self._send(200, gc.GRAPH_PATH.read_text(encoding="utf-8"))
            if u.path == "/api/node":
                return self._node(q.get("id", [""])[0])
            if u.path == "/api/search":
                return self._search(q.get("q", [""])[0], int(q.get("top", ["5"])[0]))
            return self._send(404, {"error": "not found"})
        except Exception as e:
            return self._send(500, {"error": str(e)})

    def do_POST(self):
        u = urlparse(self.path)
        try:
            n = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(n).decode("utf-8")) if n else {}
            if u.path == "/api/chat":
                return self._chat(body.get("question", "").strip())
            return self._send(404, {"error": "not found"})
        except Exception as e:
            return self._send(500, {"error": str(e)})

    # ---- API 구현 ----
    def _node(self, nid):
        G, nodes, edges = gc.load_graph()
        n = nodes.get(nid)
        if not n:  # 화이트리스트: graph 노드만, 임의 경로 차단
            return self._send(404, {"error": f"unknown node: {nid}"})
        p = ROOT / n["path"]
        md = p.read_text(encoding="utf-8") if p.exists() else ""
        nb = [{"dir": d, "type": t, "id": o, "note": note}
              for d, t, o, note in gc.neighbors(nid, edges)]
        return self._send(200, {**{k: n.get(k) for k in
                                    ("id", "title", "status", "aliases", "tags", "summary", "path")},
                                "markdown": md, "neighbors": nb})

    def _search(self, query, top):
        G, nodes, edges = gc.load_graph()
        if not query.strip():
            return self._send(200, {"query": query, "hits": []})
        hits = gc.search(query, G, top=top)
        out = []
        for n in hits:
            out.append({"id": n["id"], "status": n["status"],
                        "summary": n.get("summary", ""), "aliases": n.get("aliases", [])})
        path = gc.explain_path(query, hits[0], edges) if hits else ""
        return self._send(200, {"query": query, "hits": out, "path": path})

    def _chat(self, question):
        if not question:
            return self._send(200, {"ok": False, "answer": "질문을 입력하세요.", "sources": []})
        G, nodes, edges = gc.load_graph()
        hits = gc.search(question, G, top=3, filled_only=True) or gc.search(question, G, top=3)
        ctx = "\n\n".join(gc.card_context(n) for n in hits) or "(관련 노드 없음)"
        sources = [n["id"] for n in hits]
        path = gc.explain_path(question, hits[0], edges) if hits else ""
        try:
            answer = ollama_generate(question, ctx)
            return self._send(200, {"ok": True, "answer": answer, "sources": sources,
                                    "path": path, "model": OLLAMA_MODEL})
        except (urllib.error.URLError, ConnectionError, TimeoutError) as e:
            msg = (f"⚠ 로컬 Ollama({OLLAMA_HOST})에 연결하지 못했습니다 ({e}).\n"
                   f"Ollama 실행 후 모델을 받아주세요:  ollama pull {OLLAMA_MODEL}\n\n"
                   f"검색은 정상 동작합니다 — 아래 관련 노드를 참고하세요.")
            return self._send(200, {"ok": False, "answer": msg, "sources": sources, "path": path})


def main():
    if not UI_HTML.exists():
        print(f"[warn] UI 파일 없음: {UI_HTML}")
    url = f"http://127.0.0.1:{PORT}"
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"  LLM wiki UI  →  {url}")
    print(f"  Ollama: {OLLAMA_HOST}  모델: {OLLAMA_MODEL}  (미구동이어도 탐색은 동작)")
    print("  중지: Ctrl+C")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n  종료.")
        srv.shutdown()


if __name__ == "__main__":
    main()
