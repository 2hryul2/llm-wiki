---
type: concept
status: filled
aliases: ["LLM 위키", "연결된 위키", "Interlinked Wiki", "Karpathy Wiki"]
tags: ["AI", "Obsidian", "Knowledge_Base", "meta"]
created: 2026-06-14
updated: 2026-06-14
---

# LLM wiki

> [[Andrej Karpathy]]가 제안한 방식으로, 파일 전체를 매번 읽는 대신 요약된 위키 형태의 노드를 재사용하여 유지보수 비용과 토큰을 절감하는 지식 관리 시스템.

## 개요

[[Andrej Karpathy]]가 제안한 개념으로, 도서관 사서처럼 AI가 한 번 읽은 내용을 위키 형태로 정리해두고 재사용하는 시스템이다. 질문마다 원본 파일을 다시 읽지 않고 요약된 위키 카드만 확인하므로 토큰 소비와 지연 시간을 크게 줄일 수 있다. 새로운 자료가 들어오면 기존 위키 페이지를 업데이트하거나 새 페이지를 생성하여 지식을 누적한다. 이 과정에서 존재하지 않는 개념에 대한 빈 노트인 [[Stub]]을 생성하고 이를 다시 LLM으로 채우며 자연스럽게 지식을 확장할 수 있다 (추론).

## 관계
- 상위: [[Knowledge Management]]
- 하위: [[Graphify]], [[Graph-RAG 재사용 패턴]]
- 관련: [[Andrej Karpathy]], [[Obsidian]], [[Stub]], [[Claudian]], [[백링크]]
- 동의어: LLM 위키, 연결된 위키, Interlinked Wiki, Karpathy Wiki

## Facts
- 2026-06-14 · AI가 기존 문서를 읽을 때마다 전체를 읽지 않고 위키 형태의 요약 카드를 재사용하여 토큰 낭비를 막는다 · 출처: 카파시 wiki 구축법 스크립트
- 2026-06-14 · 인간이 포기했던 위키 내용 업데이트 및 유지보수를 AI가 대신 수행하여 유지보수 비용이 거의 제로에 가깝다 · 출처: 카파시 wiki 구축법 스크립트
- 2026-06-14 · 본 Vault(`D:\source\llm-wiki`)는 GPU 없는 CPU/RAM 제한 환경에서 [[Ollama]] 경량 모델로 운영하는 것을 전제로 한다 · 출처: 프로젝트 역할 정의
- 2026-06-14 · 신규 사실은 새 노트를 만들지 않고 기존 카드의 `## Facts`에 한 줄씩 추가해 복리 성장시킨다 · 출처: 운영 규칙

## 출처
- 카파시가 공개한 wiki 구축법 / 스크립트 중반부
- 프로젝트 'Codexian' 역할 정의 (2026-06-14)
