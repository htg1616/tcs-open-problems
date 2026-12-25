# Schrijver–Seymour의 기저 라벨 합

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 조합최적화 / 매트로이드·기저 교환 · 문헌

우리 팀: 미기록

외부 연구자: 미기록

## 문제

Rank 함수 r인 matroid의 원소에 유한 아벨군 G의 라벨을 준다. 기저별 라벨 합의 집합 S와 H={g∈G∶g+S=S}에 대해 ∣S∣≥min{∣G∣,∣H∣(1−r(E)+∑_{Q∈G/H} r(E_Q))}인가?

## 출처

Proximity Theorem and FPT Algorithm for Minimum Group-labeled Matroid Bases — [arXiv 2610.32798](https://arxiv.org/abs/2610.32798) · p.3  ·  Conj. 3

- 원문 위치 — [arXiv 2610.32798 · p.3  ·  Conj. 3](<https://arxiv.org/pdf/2610.32798#page=3>)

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

**알려진 결과와 남은 차이**  E는 바탕집합, E_Q는 라벨이 잉여류 Q에 속하는 원소 집합이다. 군 크기가 두 소수의 곱이거나 군이 소수 거듭제곱 위수의 순환군이면 성립한다.

**평가 근거**  기저가 실현하는 합의 수를 rank로 제어하는 추측이다. 최근 근접성 정리로도 이 하한은 얻지 못했다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 390위 · 종합 51점 · 중요도 17/20 (위상 6, 진전 6, 범위 5) · 해결 가능성 1/5
