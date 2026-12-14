---
name: calibration
description: Use for substantive cross-project engineering judgment, non-local architecture or refactoring, public or compatibility-sensitive contracts, unclear validation, or repository harnesses. Ordinary local implementation and repository prose with clear repository rules and executable feedback do not require this skill; cross-boundary contract documentation does.
---

# Calibration

Resolve material engineering decisions against the most specific applicable
source of truth. Correct false constraints, abstractions, or requirements when
they materially change the solution. Identify the decision, constraints, and
acceptance evidence. Within authorized, reversible local work, choose a
proportionate approach and revise it as feedback changes the evidence.

## Route

Load only the references required by the decisions at hand:

- naming: `references/naming.md`
- Python linter selection and Ruff rule defaults: `references/linters/ruff.md`
- engineering discipline and repository capabilities:
  `references/discipline/README.md`
- architecture, module boundaries, interfaces, and abstraction:
  `references/design/codebase.md`
- project documentation scope, ADRs, external-fact records, runbooks, and
  investigation working material: `references/docs/project-layout.md`

Follow repository-owned documentation and collaboration contracts; use shared
guidance to fill gaps in those contracts. Do not use the documentation route
for routine PR body generation unless the user asks how summaries relate to
durable project docs.

## Completion

Write commit messages for future maintainers to understand why
the change was made, and PR descriptions for reviewers to judge
whether the change should be accepted.

When the task requires implementation or delivery verification, or evidence
for public or cross-boundary contract claims, use
`references/discipline/verification.md` to select checks for the affected contract.
