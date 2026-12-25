# 단말 컷의 다항 크기 근사 보존

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 근사 알고리즘 / 컷·압축·그래프 분할 · 문헌

우리 팀: 미기록

외부 연구자: 미기록

## 문제

고정 ε>0과 단말이 k개인 임의의 무향 용량 그래프가 주어진다. 보조 정점을 허용하면 모든 단말 이분할의 최소 간선 컷 값을 동시에 1+ε배 이내로 보존하는 poly(k)개 정점의 그래프가 항상 존재하는가?

## 출처

Quasi-polynomial-sized vertex multicut-mimicking networks and kernelization for Vertex Multiway Cut — [arXiv 2611.07880](https://arxiv.org/abs/2611.07880) · p.6  ·  §1, approximate cut sparsifiers

- 원문 위치 — [arXiv 2611.07880 · p.6  ·  §1, approximate cut sparsifiers](<https://arxiv.org/pdf/2611.07880#page=6>)
- 추가 근거 — [arXiv 2407.10852 · p.4  ·  평면 그래프, Thm. 1](<https://arxiv.org/pdf/2407.10852#page=4>)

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

**알려진 결과와 남은 차이**  평면 그래프에서는 O(k·poly(log k/ε))개 정점이 충분하다. 2026년 11월 논문은 일반 그래프에서 상수배 보장도 열려 있다고 설명한다.

**평가 근거**  단말 수만으로 네트워크를 근사 압축하는 대표 문제다. 일반 용량의 그래프에서는 정성적 격차부터 크다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 146위 · 종합 62점 · 중요도 19/20 (위상 6, 진전 7, 범위 6) · 해결 가능성 1.5/5
