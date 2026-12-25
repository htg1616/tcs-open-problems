# 가중 k-Set Packing의 오차항

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 근사 알고리즘 / 집합 피복·패킹 · 제안

우리 팀: 미기록

외부 연구자: 미기록

## 문제

크기 k 이하의 비음수 가중 집합들 중 서로소인 부분족의 가중치 합을 최대화한다. 입력 길이 N에 대해 f(k)·N^O(1) 시간에 k/4+O(√k)배 근사가 가능한가?

## 출처

Settling the Approximability of k-Set Packing, k-Dimensional Matching, and k-Matroid Intersection — [arXiv 2612.07662](https://arxiv.org/abs/2612.07662) · p.5  ·  Remark 1.3

- 원문 위치 — [arXiv 2612.07662 · p.5  ·  Remark 1.3](<https://arxiv.org/pdf/2612.07662#page=5>)
- 추가 근거 — [arXiv 2612.07662 · p.4  ·  같은 논문, Thm. 1.1](<https://arxiv.org/pdf/2612.07662#page=4>)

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

**알려진 결과와 남은 차이**  비가중 경우에는 이 비율이 달성됐다. 가중 경우의 무작위 알고리즘은 k/4+O(k/log k)를 보장한다.

**평가 근거**  가중 패킹 전반에서 주항 다음의 손실을 줄이는 문제다. 비가중 결과가 있지만 가중치별 분석의 차이가 크다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 334위 · 종합 55점 · 중요도 15/20 (위상 6, 진전 4, 범위 5) · 해결 가능성 2/5
