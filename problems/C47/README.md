# 대학과 학과의 이중 선발

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 조합최적화 / 매칭·선호·안정성 · 특수

우리 팀: 미기록

외부 연구자: 미기록

## 문제

대학별로 여러 학과가 있고 학과 정원은 1이다. 학생은 최대 한 학과에 배정되며 학생·대학·학과의 선호는 각각 엄격하다. 안정 배정 탐색이 PPAD-hard가 되는 최소 대학 정원 상한은 얼마인가?

## 출처

Finding Integral Stable Matchings is PPAD-Complete: Unimodular Hypergraphs, Network b-Matchings, and Kernels in Perfect Graphs — [arXiv 2611.28976](https://arxiv.org/abs/2611.28976) · p.16  ·  §6, University Dual Admission

- 원문 위치 — [arXiv 2611.28976 · p.16  ·  §6, University Dual Admission](<https://arxiv.org/pdf/2611.28976#page=16>)
- 추가 근거 — [arXiv 2611.28976 · p.4  ·  안정성 정의, Def. 2](<https://arxiv.org/pdf/2611.28976#page=4>)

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

**알려진 결과와 남은 차이**  학생이 바라는 이동 중 학과와 대학이 함께 받아들일 수 있는 것이 없어야 안정적이다. 빈자리나 후순위자 대체를 허용하며 같은 대학 내 이동은 대학이 자동 동의한다.

**평가 근거**  정원 1의 선형시간과 상한 9의 PPAD-완전 사이를 가른다. 학과 정원을 고정해 대학 정원의 영향만 본다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 255위 · 종합 58.5점 · 중요도 14.5/20 (위상 5, 진전 5.5, 범위 4) · 해결 가능성 2.5/5
