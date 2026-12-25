# Soft-capacitated Partition Vertex Cover

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 근사 알고리즘 / 집합 피복·패킹 · 문헌

우리 팀: 미기록

외부 연구자: 미기록

## 문제

최대 간선 크기 f인 hypergraph에서 각 그룹의 간선을 할당량 이상 덮는다. 정점을 여러 번 구매하며 각 사본에 용량이 있을 때, 그룹 수가 고정이면 최소 비용 f-근사가 가능한가?

## 출처

Capacitated Partition Vertex Cover and Partition Edge Cover — [arXiv 2512.17844](https://arxiv.org/abs/2512.17844) · p.20  ·  §5

- 원문 위치 — [arXiv 2512.17844 · p.20  ·  §5](<https://arxiv.org/pdf/2512.17844#page=20>)
- 추가 근거 — [arXiv 2512.17844 · p.4  ·  Thm. 2](<https://arxiv.org/pdf/2512.17844#page=4>)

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

**알려진 결과와 남은 차이**  가중 soft capacity의 보장은 f+1이다. 중복 구매와 그룹별 할당량을 동시에 다룬다.

**평가 근거**  한 가지 구매 방식에서 초간선의 크기와 근사비를 일치시키는 목표다. 여러 그룹의 할당량까지 동시에 지켜야 한다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 95위 · 종합 63.5점 · 중요도 14.5/20 (위상 5, 진전 5, 범위 4.5) · 해결 가능성 3/5
