# 반지름 3인 이분그래프의 Disconnected Perfect Matching

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 조합최적화 / 매칭·선호·안정성 · 문헌

우리 팀: 미기록

외부 연구자: 미기록

## 문제

반지름 3인 연결 이분 그래프에서 완전 매칭 M을 골라 M의 간선을 모두 지웠을 때 그래프가 끊어지게 할 수 있는지 다항시간에 판정할 수 있는가?

## 출처

Matching Cut and Variants on Bipartite Graphs of Bounded Radius and Diameter — [arXiv 2501.08735](https://arxiv.org/abs/2501.08735) · p.16  ·  Open Problem 1, Disconnected Perfect Matching

- 원문 위치 — [arXiv 2501.08735 · p.16  ·  Open Problem 1, Disconnected Perfect Matching](<https://arxiv.org/pdf/2501.08735#page=16>)
- 추가 근거 — [arXiv 2501.08735 · p.2  ·  정의와 분류, Table 1](<https://arxiv.org/pdf/2501.08735#page=2>)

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

**알려진 결과와 남은 차이**  절단의 모든 간선이 M에 포함되면 충분하다. 반지름 2 이하에서는 다항시간이고 반지름 4에서는 NP-완전이다.

**평가 근거**  매칭을 연장하면서 연결을 끊는 조건의 복잡도 경계다. 절단 밖의 정점까지 매칭해야 해 두 조건을 함께 다뤄야 한다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 21위 · 종합 67점 · 중요도 14/20 (위상 5, 진전 5, 범위 4) · 해결 가능성 3.5/5
