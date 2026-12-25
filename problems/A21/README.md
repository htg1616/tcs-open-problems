# Flow-expander 분해

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 근사 알고리즘 / 컷·압축·그래프 분할 · 문헌

우리 팀: 미기록

외부 연구자: 미기록

## 문제

0<φ≤1인 유리수 φ와 비가중 n정점 m간선 그래프가 주어진다. O(φm log n)개 이하의 간선을 지워 각 성분을 φ-flow expander로 만드는 다항시간 알고리즘이 있는가?

## 출처

Greedy Region Growing: Improved Approximations for Cutwidth, Pathwidth, Flow-Expander Decomposition, and More — [arXiv 2610.17237](https://arxiv.org/abs/2610.17237) · p.39  ·  §8

- 원문 위치 — [arXiv 2610.17237 · p.39  ·  §8](<https://arxiv.org/pdf/2610.17237#page=39>)
- 추가 근거 — [arXiv 2610.17237 · p.6  ·  Thm. 1.4](<https://arxiv.org/pdf/2610.17237#page=6>)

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

**알려진 결과와 남은 차이**  정점별 총수요가 차수 이내인 모든 다품종 수요를 혼잡도 1/φ 이하로 라우팅해야 한다. 기존 삭제 수 상한에는 log log n이 더 붙는다.

**평가 근거**  그래프 분해에 필요한 삭제량의 최적 차수를 가른다. 작은 로그 항을 없애면서 모든 수요에 대한 보장을 유지해야 한다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 334위 · 종합 55점 · 중요도 15/20 (위상 5, 진전 5, 범위 5) · 해결 가능성 2/5
