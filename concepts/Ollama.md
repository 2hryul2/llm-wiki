---
type: concept
status: filled
aliases: ["올라마"]
tags: ["Local_LLM", "Inference"]
created: 2026-06-14
updated: 2026-06-14
---

# Ollama

> 오프라인 환경(로컬)에서 [[오픈소스 LLM]]을 실행할 수 있게 해주는 경량화된 추론 도구.

## 개요

인터넷 연결 없이 사용자의 기기에서 로컬로 오픈소스 AI 모델을 구동할 수 있도록 지원하는 도구이다. [[Obsidian]]과 결합하면 민감한 노트 데이터가 클라우드 서버로 전송되지 않아 완벽한 프라이버시를 보장한다. [[Gemma]], [[Phi 4 Mini]], [[Qwen]] 등 다양한 경량 모델을 [[GGUF]] 양자화 방식으로 CPU 또는 제한된 RAM 환경에서도 구동 가능하게 해준다. 로컬 HTTP API(http://localhost:11434)를 열어 [[Smart Connections]], [[Obsidian Copilot]], [[Text Generator]] 등의 플러그인과 원활하게 연동된다.

## 관계
- 상위: [[Local LLM]]
- 하위: [[Gemma]], [[Phi 4 Mini]], [[Qwen]]
- 관련: [[Obsidian]], [[GGUF]], [[Smart Connections]], [[Obsidian Copilot]], [[Text Generator]]
- 동의어: 올라마

## Facts
- 2026-06-14 · 인터넷 연결 없이 로컬에서 모델을 실행하여 민감한 노트 데이터의 클라우드 유출을 원천 차단한다 · 출처: Can You Run LLMs Locally Without a GPU?
- 2026-06-14 · 1B~3B 파라미터 크기의 경량 모델을 사용하면 GPU 없는 CPU 환경에서도 구동할 수 있다 · 출처: Can You Run LLMs Locally Without a GPU?
- 2026-06-14 · 기본적으로 http://localhost:11434 주소로 로컬 API 서버를 구동하여 외부 앱과 통신한다 · 출처: Running a Local AI Inside Obsidian

## 출처
- Can You Run LLMs Locally Without a GPU? / 본문 내용
- Local AI + Obsidian: A Second Brain That Thinks / 본문 내용
- Running a Local AI Inside Obsidian / 본문 내용
