# Contributing

[한국어 안내](CONTRIBUTING.ko.md)

## Update an existing problem

1. Select the problem ID in [PROBLEMS.md](PROBLEMS.md) and edit its `README.md`.
2. Update the relevant status and document the date, authors, precise claim, source, and verification scope in the corresponding results section.
3. Open a pull request or commit if you have write access. The indexes update after the change reaches the default branch.

Status values in the problem files use Korean labels. Keep the exact labels so the index generator can read them. The two independent fields are `우리 팀` (our team) and `외부 연구자` (external researchers).

| File value | Meaning |
|---|---|
| 미기록 | No status recorded |
| 진행 중 | Work in progress |
| 후보 | Candidate proof or counterexample |
| 부분 결과 | Partial result |
| 해결 보고 | Full resolution reported, possibly unverified |
| 검토 완료 | Specific version independently reviewed |
| 철회 | Claim withdrawn |

For example, a candidate proof by our team and a full resolution reported by another group would be recorded as:

```md
우리 팀: 후보

외부 연구자: 해결 보고
```

Record supporting evidence under `## 우리 팀 결과` and `## 외부 연구자 결과`, respectively. Existing bounds and related work belong in the background. Cite external authors, papers, and exact theorem numbers, and preserve changes in the history. Credit joint work accurately.

## Add a new problem

Copy the [problem template](problems/_template/README.md) to a new directory, such as `problems/A163/README.md`. Keep the template field names. Use the next available ID after the largest assigned ID in the appropriate category. Preserve existing IDs and gaps.

| Prefix | Required category in the `분류` field |
|---|---|
| A | 근사 알고리즘 (approximation algorithms) |
| C | 조합최적화 (combinatorial optimization) |
| G | 그래프 이론 (graph theory) |

Fill in the title, precise statement, assumptions, and sources. Separate the question from established results. Contributions may be written in Korean or English.

## Record proofs and formalizations

- Credit the original proposer, problem selector, proof contributors, and their roles. State which AI tools or models were used and for what purpose.
- Preserve versioned manuscripts under `pdf/` (e.g., `pdf/v1.pdf`) and Lean sources under `lean/`. Include the relevant toolchain, lake configuration, and dependencies. Exclude caches and credentials.
- Obtain the reviewer's agreement before marking a claim reviewed. Identify the reviewer, date, version, assumptions, and remaining gaps. For a Lean formalization, record the build command, exact theorem, and `#print axioms` output. A successful Lean build alone does not certify every claim in a paper.
- Only submit material you have permission to publish. See [LICENSE.md](LICENSE.md) for licensing scope. Authors should specify a separate license for each research manuscript if desired. By submitting original code or documentation intended for the shared project, you agree to its applicable license.

## Regenerate the indexes locally

Python 3.9 or newer is sufficient. No third-party packages are required.

```sh
python3 scripts/build.py
python3 scripts/build.py --check
```

`PROBLEMS.md` and the marked index section of the root README are generated files. Edit the individual problem files instead. Pull requests validate the catalog, while updates on the default branch regenerate and commit the indexes when workflow permissions allow.
