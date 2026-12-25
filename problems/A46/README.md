# CPU와 GPU 수의 비가 4인 스케줄링

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 근사 알고리즘 / 자원 배정·일정 · 특수

우리 팀: 미기록

외부 연구자: 미기록

## 문제

CPU가 4m개, GPU가 m개이며 m은 입력이다. 작업별로 두 종류의 처리 시간이 주어지고 작업 하나는 프로세서 하나를 중단 없이 쓴다. 선행 제약이 있는 작업들의 최대 완료 시각을 다항시간에 3배 이내로 근사할 수 있는가?

## 출처

Approximation Algorithms for Scheduling Task Graphs on CPU/GPU Platforms: Sharper Bounds for Sequential Tasks and First Bounds for Moldable Tasks — [arXiv 2612.19823](https://arxiv.org/abs/2612.19823) · p.31  ·  §7 Concluding Remarks

- 원문 위치 — [arXiv 2612.19823 · p.31  ·  §7 Concluding Remarks](<https://arxiv.org/pdf/2612.19823#page=31>)
- 추가 근거 — [arXiv 2612.19823 · p.2  ·  같은 논문, §1.1 및 직전의 하한](<https://arxiv.org/pdf/2612.19823#page=2>)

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

**알려진 결과와 남은 차이**  두 종류의 수가 같으면 3배, 비가 4이면 약 3.80배가 알려졌다. Bazzi–Norouzi-Fard 가정 아래 두 경우 모두 하한이 3이다.

**평가 근거**  이종 프로세서 수가 불균형할 때의 핵심 격차다. 수량 비를 고정해도 현재 상한과 조건부 하한의 차이가 크다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 384위 · 종합 52점 · 중요도 14/20 (위상 5, 진전 5, 범위 4) · 해결 가능성 2/5
