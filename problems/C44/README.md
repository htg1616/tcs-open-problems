# 선형 matroid parity의 결정론적 시간

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 조합최적화 / 매트로이드·기저 교환 · 제안

우리 팀: 미기록

외부 연구자: 미기록

## 문제

임의의 체 위에 행 rank가 n인 n×2n 행렬이 있고 열이 두 개씩 짝지어져 있다. 선택한 열 전체가 선형 독립인 최대 개수의 쌍을 결정론적으로 O(n^{ω+ε})번의 체 연산과 비교로 찾을 수 있는가?

## 출처

Improved Deterministic Time Bounds for Linear Matroid Parity over Arbitrary Fields — Hexagon 2612.04817v1 · p.1  ·  Table 1, M=2n, r=n

- 원문 위치 — [Hexagon 2612.04817v1 · p.1  ·  Table 1, M=2n, r=n](<https://hexagonmath.org/pdf/2612.04817v1#page=1>)
- 추가 근거 — [arXiv 2610.03030 · p.50  ·  Hamada–Iwata, §6](<https://arxiv.org/pdf/2610.03030#page=50>)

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

**알려진 결과와 남은 차이**  ω는 행렬 곱 지수이고 ε>0은 임의다. 큰 체에서 무작위 알고리즘은 이 수준이다. 최근 초고가 결정론적 O(n^{5/2+ε})를 보고했다.

**평가 근거**  매칭과 선형 matroid 교차를 포괄한다. 지수 차이가 작아졌지만 임의의 체에서 무작위 선택을 없애야 한다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 201위 · 종합 61점 · 중요도 17/20 (위상 6, 진전 6, 범위 5) · 해결 가능성 2/5
