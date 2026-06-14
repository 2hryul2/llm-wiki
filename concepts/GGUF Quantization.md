---
type: concept
status: filled
aliases: ["GGUF 양자화", "GGUF"]
tags: ["Technology", "Optimization"]
created: 2026-06-14
updated: 2026-06-14
---

# GGUF Quantization

> 거대한 언어 모델의 가중치를 압축하여 메모리가 적은 CPU 및 구형 노트북 환경에서도 구동 가능하게 해주는 최적화 포맷.

## 개요

무거운 언어 모델을 고가의 GPU 없이 일반 노트북의 CPU와 RAM만으로도 실용적으로 실행할 수 있게 돕는 압축 기술이다. [[llama.cpp]] 런타임을 통해 작동하며, 모델을 4-bit 등 낮은 정밀도로 양자화(Quantization)하여 차지하는 디스크 공간과 필요 RAM 용량을 대폭 줄인다. 특히 [[Q4_K_M]] 양자화 방식은 속도(초당 토큰 생성 수)와 텍스트 출력 품질 사이에서 가장 훌륭한 균형점을 제공하는 것으로 평가받으며, 이를 통해 [[Qwen]], [[TinyLlama]], [[Gemma 3]] 등 소형 모델의 성능을 극대화한다.

## 관계
- 상위: [[Model Optimization]]
- 하위: [[Q4_K_M]]
- 관련: [[Local LLM]], [[llama.cpp]], [[Ollama]]
- 동의어: GGUF 양자화, GGUF

## Facts
- 2026-05-15 · 모델의 정밀도를 낮춰 크기를 줄이면서도 구형 CPU 환경에서 빠르게 작동하도록 지원하는 기술 포맷이다 · 출처: Can You Run LLMs Locally Without a GPU?
- 2026-05-15 · Q4_K_M 양자화 변형은 속도와 메모리 사용량, 출력 품질의 최적 균형을 맞춰 일상적인 사용에 적합하다 · 출처: Can You Run LLMs Locally Without a GPU?
- 2026-05-15 · 양자화를 통해 1B~3B 파라미터 크기의 모델을 8GB RAM 환경에서도 여유롭게 구동할 수 있다 · 출처: Can You Run LLMs Locally Without a GPU?

## 출처
- Can You Run LLMs Locally Without a GPU? I Tested 8 Models on Linux / Main Content, What "Runs well on CPU" actually means, Phi4 3.8B
