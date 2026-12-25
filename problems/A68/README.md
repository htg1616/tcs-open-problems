# 토너먼트 Feedback Vertex Set의 실행 시간

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 근사 알고리즘 / 경로·사이클 · 특수

우리 팀: 미기록

외부 연구자: 미기록

## 문제

각 정점 쌍에 정확히 한 방향의 호가 있는 n정점 토너먼트에서 비음수 정점 가중치는 O(log n)비트 정수다. 모든 유향 사이클을 없애는 최소 가중치 정점 삭제 집합의 결정론적 2-근사를 O(n³) 시간에 구할 수 있는가?

## 출처

A Deterministic 2-Approximation for Feedback Vertex Set in Tournaments — [arXiv 2612.13172](https://arxiv.org/abs/2612.13172) · p.23  ·  Open problem, Running time

- 원문 위치 — [arXiv 2612.13172 · p.23  ·  Open problem, Running time](<https://arxiv.org/pdf/2612.13172#page=23>)
- 추가 근거 — [arXiv 2612.15472 · p.1  ·  Ghorbani–Mnich, Abstract](<https://arxiv.org/pdf/2612.15472#page=1>)

## 우리 팀 결과

—

## 외부 연구자 결과

—

## 기여 및 검증

- 문제 선정자 —
- 증명 발견자와 역할 —
- AI 모델과 용도 —
- PDF 및 Lean —
- 검토자, 버전, 검증 범위 —

## 변경 이력

—

## 선정 당시의 근거

**알려진 결과와 남은 차이**  2026년 12월 결정론적 다항시간 2-근사가 보고됐다. 별도 LP 기반 알고리즘의 시간 상한은 가중치 인코딩 인자를 제외하면 O(n⁷⁰¹)이다.

**평가 근거**  정확한 2배 보장을 유지한 채 실행 시간을 줄이는 문제다. 독립적인 두 알고리즘이 있지만 세제곱 시간까지의 차이가 크다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 398위 · 종합 48.5점 · 중요도 14.5/20 (위상 5, 진전 5.5, 범위 4) · 해결 가능성 1.5/5
