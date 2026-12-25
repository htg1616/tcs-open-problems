# Matroid 연결성의 선형 질의 판정

[문제 목록](../../PROBLEMS.md) · [기록 방법](../../CONTRIBUTING.md)

분류: 조합최적화 / 매트로이드·기저 교환 · 문헌

우리 팀: 미기록

외부 연구자: 미기록

## 문제

원소 n개인 matroid에 각 부분집합이 독립인지 묻는 질의만 허용한다. 이 matroid가 두 비어 있지 않은 matroid의 직합으로 분해되지 않는지 최악 O(n)회 질의로 판정할 수 있는가?

## 출처

- Matroid Connectedness and Component Decomposition: Breaking the Quadratic Barrier — [arXiv 2611.23624 · p.12  ·  명제 2, Final remarks](<https://arxiv.org/pdf/2611.23624#page=12>)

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

**알려진 결과와 남은 차이**  일반적으로 O(n log n)회면 충분하고 Ω(n)회가 필요하다. Paving matroid와 균일 matroid의 직합에는 선형 상한이 있다.

**평가 근거**  연결성 판정이 전체 성분 출력보다 쉬운지 가른다. 두 상한의 차이가 로그 인자이고 선형으로 처리되는 입력족이 넓다.

[기본 목록 평가 기준](../../BASE.md) · 400개 중 95위 · 신규 200개 중 55위 · 종합 63.5점 · 중요도 14.5/20 (위상 5, 진전 5, 범위 4.5) · 해결 가능성 3/5
