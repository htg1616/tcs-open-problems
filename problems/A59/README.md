# 짧은 사이클 성분을 금지한 2-Edge-Cover

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 근사 알고리즘 / 연결망 설계·보강 · 문헌

우리 팀: 미기록

외부 연구자: 미기록

## 문제

무향 단순그래프에서 간선을 골라 모든 정점의 차수를 2 이상으로 만들되 연결 성분 자체가 길이 3, 4, 6인 사이클인 경우를 모두 금지한다. 선택한 간선 수를 최소화하는 PTAS가 있는가?

## 출처

An Approximation Algorithm for 2-Vertex-Connectivity via Cycle-Restricted 2-Edge-Covers — [arXiv 2605.10058](https://arxiv.org/abs/2605.10058) · p.3  ·  §1, Technical Challenges and Key Ideas

- 원문 위치 — [arXiv 2605.10058 · p.3  ·  §1, Technical Challenges and Key Ideas](<https://arxiv.org/pdf/2605.10058#page=3>)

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

**알려진 결과와 남은 차이**  삼각형 전부와 특정 구조를 갖는 길이 4, 6 사이클만 성분으로 금지하면 최적값의 1+ε배 해를 다항시간에 구할 수 있다.

**평가 근거**  2-정점 연결 신장 부분그래프의 근사에 쓰이는 하위 문제다. 선행 결과가 금지하는 성분과의 차이가 구체적이다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 21위 · 종합 67점 · 중요도 14/20 (위상 5, 진전 5, 범위 4) · 해결 가능성 3.5/5
