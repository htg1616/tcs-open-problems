# 단위 원판 그래프의 정점 가중 Steiner Tree

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 근사 알고리즘 / 연결망 설계·보강 · 문헌

우리 팀: 미기록

외부 연구자: 미기록

## 문제

평면에서 중심 좌표가 주어진 단위 원판들의 교차 그래프에 비음수 정점 비용과 임의의 단말 집합이 주어진다. 모든 단말을 포함하는 연결 부분그래프의 정점 비용 합을 최소화하는 PTAS가 있는가?

## 출처

A Deterministic Polynomial-Time Approximation Scheme for Minimum-Weight Connected Dominating Set on Unit Disk Graphs — [arXiv 2612.22616](https://arxiv.org/abs/2612.22616) · p.29  ·  §6 Conclusion, 임의 단말 집합

- 원문 위치 — [arXiv 2612.22616 · p.29  ·  §6 Conclusion, 임의 단말 집합](<https://arxiv.org/pdf/2612.22616#page=29>)
- 추가 근거 — [Springer  ·  Li 외, c-local 단말에 대한 제한](<https://link.springer.com/chapter/10.1007/978-3-642-02026-1_4>)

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

**알려진 결과와 남은 차이**  비가중 경우에는 PTAS가 있다. 정점 비용이 1 이상이고 단말 간 내부 정점 비용 거리로 만든 최소 신장 트리의 최대 간선 비용이 상수 이하면 PTAS가 있다.

**평가 근거**  기하 연결망의 가중 비용을 다루는 핵심 확장이다. 비용과 단말 분포를 각각 제한한 두 선행 결과가 있다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 95위 · 종합 63.5점 · 중요도 14.5/20 (위상 5.5, 진전 5, 범위 4) · 해결 가능성 3/5
