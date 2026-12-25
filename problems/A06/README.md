# 그룹 수로 매개화한 Partition Vertex Cover

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 근사 알고리즘 / 집합 피복·패킹 · 특수

우리 팀: 미기록

외부 연구자: 미기록

## 문제

단순 그래프의 비가중 hard-capacitated Partition Vertex Cover에서 ω개 그룹의 할당량을 지키는 (2+ε)-근사를 f(ω,ε) n^O(1) 시간에 구할 수 있는가?

## 출처

Capacitated Partition Vertex Cover and Partition Edge Cover — [arXiv 2512.17844](https://arxiv.org/abs/2512.17844) · p.4  ·  Thm. 3

- 원문 위치 — [arXiv 2512.17844 · p.4  ·  Thm. 3](<https://arxiv.org/pdf/2512.17844#page=4>)
- 추가 근거 — [arXiv 2512.17844 · p.20  ·  §5](<https://arxiv.org/pdf/2512.17844#page=20>)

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

**알려진 결과와 남은 차이**  정점은 한 번만 산다. 기존 n^O(ω/ε)의 지수에서 매개변수를 없애는 문제다.

**평가 근거**  그룹 수를 매개변수로 한 근사 알고리즘의 사용 범위가 달라진다. 실행시간 지수 전체를 바꿔야 한다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 365위 · 종합 53.5점 · 중요도 14.5/20 (위상 4.5, 진전 5, 범위 5) · 해결 가능성 2/5
