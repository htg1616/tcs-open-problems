# 구간 초그래프의 안정 b-매칭

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 조합최적화 / 매칭·선호·안정성 · 문헌

우리 팀: 미기록

외부 연구자: 미기록

## 문제

점마다 정수 용량과 자신을 덮는 구간의 엄격한 선호 순서가 있다. 용량을 지키며 구간을 골라, 미선택 구간마다 그 안의 어떤 점이 더 선호하는 구간들로 가득 차게 하는 해를 다항시간에 찾을 수 있는가?

## 출처

Finding Integral Stable Matchings is PPAD-Complete: Unimodular Hypergraphs, Network b-Matchings, and Kernels in Perfect Graphs — [arXiv 2611.28976](https://arxiv.org/abs/2611.28976) · p.16  ·  §6, subpath hypergraphs

- 원문 위치 — [arXiv 2611.28976 · p.16  ·  §6, subpath hypergraphs](<https://arxiv.org/pdf/2611.28976#page=16>)
- 추가 근거 — [arXiv 2502.08827 · p.11  ·  구간 길이에 따른 상한, Thm. 4.4](<https://arxiv.org/pdf/2502.08827#page=11>)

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

**알려진 결과와 남은 차이**  구간당 점 수가 상수면 최대 가중치 해까지 다항시간에 찾는다. 일반적인 유향 트리 경로에서는 안정해 하나를 찾는 일도 PPAD-완전이다.

**평가 근거**  선형 순서와 용량 제약을 함께 다루는 핵심 사례다. 구간 길이에 따라 시간이 급증하는 기존 알고리즘이 있다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 287위 · 종합 57점 · 중요도 14/20 (위상 5, 진전 5, 범위 4) · 해결 가능성 2.5/5
