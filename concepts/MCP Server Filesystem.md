---
type: concept
status: filled
aliases: ["MCP 서버 파일시스템", "Filesystem extension"]
tags: ["AI_Integration", "Anthropic", "Claude"]
created: 2026-06-14
updated: 2026-06-14
---

# MCP Server Filesystem

> [[Claude Desktop]]에 [[Obsidian]] 볼트에 대한 직접적인 읽기 및 쓰기 권한을 부여하는 프로토콜 확장.

## 개요

[[Anthropic]]의 [[Claude Desktop]]이 사용자의 [[Obsidian]] 볼트에 직접 접근하여 파일을 자율적으로 읽고 쓸 수 있게 해주는 가장 강력한 연결 방식이다. 이 확장을 설정하면 AI는 매번 텍스트를 복사-붙여넣기 할 필요 없이 사용자의 명령에 따라 여러 노트를 한 번에 검색하고 분석할 수 있다. 이를 통해 거대한 노트 더미를 하나의 구조화된 학습 가이드나 리포트로 자동 편성할 수 있으나, 민감한 노트 보호를 위해 명확한 디렉토리 권한 제어(Tool permissions)가 필수적이다.

## 관계
- 상위: [[MCP(Model Context Protocol)]]
- 하위: 
- 관련: [[Claude Desktop]], [[Obsidian]], [[Claude Code]]
- 동의어: MCP 서버 파일시스템, Filesystem extension

## Facts
- 2026-05-31 · 복사-붙여넣기 없이 AI가 볼트 내부의 마크다운 파일을 자율적으로 직접 읽고 수정할 수 있다 · 출처: Pairing Obsidian and Claude
- 2026-05-31 · 여러 개의 파편화된 노트를 스캔하여 공통된 주제를 찾아내고 하나의 학습 가이드로 자동 편성할 수 있다 · 출처: Pairing Obsidian and Claude
- 2026-05-31 · 파일시스템 확장 사용 시 민감한 노트가 노출될 수 있으므로 확장 설정에서 Tool permissions를 관리해야 한다 · 출처: Pairing Obsidian and Claude

## 출처
- Pairing Obsidian and Claude was the best thing that happened to my note-taking / Connecting Obsidian and Claude, Claude can see your notes, Find hidden links, Build your own learning path
