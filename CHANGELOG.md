# Changelog

## 4.1.0 — 2026-12-14

Add guidance to `calibration` on writing commit messages that explain the
reason for a change to future maintainers and PR descriptions that help
reviewers decide whether to accept it.

Skill triggers, global instructions, ADR guidance, and the installer are
unchanged.

## 4.0.0 — 2026-12-14

### Breaking change

Retire `dissect` and remove its shared instruction. Explicit invocation and
the three reference paths under `skills/dissect/references/` for actor
interactions, historical change, and research notes are no longer available.
There is no replacement skill. The other three skills and installer interface
are unchanged. See the [decision and evidence](docs/adr/2026-12-14-retire-dissect.md).

### Upgrade from v3

1. Check personal and project instructions for `dissect` calls and references.
   Describe the analysis you need directly. Specify a location if you want
   research notes saved. Existing notes remain yours.
2. Review local edits and update the remaining skills. Check `skills list -g`
   for an old copy of `dissect`. Use `skills remove` to select that copy and
   the intended installation scope if it remains. Check project-local copies
   separately. An old copy may still be discovered by a client.
3. From the v4 checkout, [preview and refresh global instructions](docs/installation.md)
   for your selected clients. Updating skills alone leaves the old managed
   block in place. The installer does not remove skills or edit personal rules.

If you depend on the old entrypoint, pin the skills and matching template to
`v3.0.2` using the [release instructions](docs/releases.md).

## 3.0.2 — 2026-11-25

Tighten `calibration` routing and ADR-deletion fallback, remove shipped
`test-prompts.json` files from distributed skill directories, and slim static
tests to mechanical invariants. Skill names, reference paths, global routing,
and installer interfaces are unchanged.

### Changed

- Route Python linter selection and Ruff rule defaults directly from
  [`skills/calibration/SKILL.md`](skills/calibration/SKILL.md) to
  `references/linters/ruff.md`; existing routes from `naming.md` and
  `discipline/README.md` remain.
- Align the scope line of `calibration`'s `workspace-ownership.md` with its
  body after the v3.0.0 trim (ownership preservation and background cleanup
  instead of ownership transfer and runtime release).
- Scope `calibration`'s ADR-deletion fallback in
  [`skills/calibration/references/docs/project-layout.md`](skills/calibration/references/docs/project-layout.md)
  to repositories without an existing ADR retention convention; repositories
  with retained or sequentially numbered ADRs keep superseded files marked
  `Superseded`.
- Enforce unreachable-Markdown (orphan reference) detection directly in
  `scripts/validate_skills.py` and replace verbatim prose-mirror tests with
  mechanical repository invariants in `tests/test_repository_invariants.py`.
- Replace shipped `skills/*/test-prompts.json` files with a compact manual
  smoke-check checklist in `tests/smoke-prompts.md` outside distributed skill
  directories.

### Removed

- Remove the leftover `.traces/` retrospective records from `HEAD`; they
  described retired `retrospect`, AO, and Symphony workflows and remain in Git
  history at `v3.0.1`.

## 3.0.1 — 2026-11-25

Tighten `writing-code-docs` around on-demand examples and remove external
reference fetches. Skill names, reference paths, global routing, and installer
interfaces are unchanged.

### Changed

- Make caller-facing examples in
  [`skills/writing-code-docs/SKILL.md`](skills/writing-code-docs/SKILL.md)
  on-demand (add examples when usage, parameter interactions, boundary results,
  exceptions, or side effects are not obvious from the signature and summary,
  or when repository rules require them), avoiding ceremonial or unverified
  examples while preserving shared-example guidance.
- Remove the external Polars documentation lookup fallback, merge duplicate
  standalone-snippet guidance, and drop the redundant `## Completion` summary
  section.

## 3.0.0 — 2026-11-25

Four implicitly invocable first-party skills, Antigravity CLI global-instruction
support, a code-first minimal documentation model, and removal of archived
historical trees from `HEAD`. This is a major release because `closeout` and
`retrospect` are retired and several published `calibration` reference paths
have been consolidated.

### Added

- Support Antigravity CLI (`--agent agy`) in `install.sh`, managing
  `~/.gemini/AGENTS.md` without touching `~/.gemini/GEMINI.md`.
- Add an optional `mise.toml` `install` task with Usage completion forwarding
  to `install.sh`.

### Changed

- Adopt a code-first documentation model in
  [`skills/calibration/references/docs/project-layout.md`](skills/calibration/references/docs/project-layout.md):
  code, types, tests, and CI own current behavior and verification; durable docs
  cover `docs/adr/` decisions (compacting superseded rationales with Git
  references instead of keeping stale files on `HEAD`), flat on-demand
  outside-the-code references, and runbooks; plans stay ephemeral and Git
  history serves as the archive.
- Consolidate `skills/calibration/references/naming/` (four files) into
  [`skills/calibration/references/naming.md`](skills/calibration/references/naming.md)
  and route linter defaults directly to
  [`skills/calibration/references/linters/ruff.md`](skills/calibration/references/linters/ruff.md).
- Convert `calibration` sub-router entries to standard Markdown links so static
  skill validation traverses every first-party skill Markdown file, and surface
  reproducible benchmark/seed defaults in `discipline/README.md`.
- Trim retired orchestrator control-plane jargon from `harness.md` and
  `workspace-ownership.md`, drop `.traces/` migration boilerplate from
  working-material guidance, and scope `dissect/SKILL.md`'s author-reconstruction
  prohibition to the author-reading paragraph without weakening it.
- Slim repository `docs/` to active contracts and live ADRs under `docs/adr/`.

### Breaking changes and retirement

- Retire `closeout` and `retrospect`. First-party distribution now consists of
  `calibration`, `writing-code-docs`, `plainspoken`, and `dissect`, with no
  `agents/openai.yaml` policy files required. Use native `/compact` and `/clear`
  for routine session management, upstream `handoff` (`mattpocock/skills`) for
  cross-harness context transfer, and `calibration`'s ADR/harness guidance for
  durable decisions and capability fixes.
- Remove `skills/calibration/references/docs/document-types/*`,
  `skills/calibration/references/naming/*`, and
  `skills/calibration/references/linters/README.md`. Direct consumers must
  update paths to `references/docs/project-layout.md`, `references/naming.md`,
  and `references/linters/ruff.md`.
- Remove historical repository trees `docs/archive/`, `docs/decisions/`,
  `docs/implementation-plans/`, `docs/testing/`, `thirdparty/`, and
  `evaluations/` from `HEAD`. Complete historical snapshots remain preserved at
  tags `v1.0.0`, `v2.0.0`, and `v2.1.0`.

### Upgrade notes

- `templates/AGENTS.md.template`, managed markers (`FuqingZh/skills:begin/end`),
  and existing `install.sh` flags are unchanged from v2.1.0.
- Update installed skills explicitly (`skills add FuqingZh/skills#v3.0.0 ...`)
  and remove retired `closeout` and `retrospect` installations via
  `skills remove` if you no longer want stale local copies.
- Static validation and contract tests cover packaging, link integrity,
  installer safety, and skill reachability; no new model-quality gain is claimed.

## 2.1.0 — 2026-11-17

Adopt the concise explanation-first guidance. Skill names, discovery metadata,
reference paths, installer interfaces, and the global router are unchanged.
This changes analytical defaults; consumers expecting proactive objections
should review the new wording before upgrading.

### Changed

- Replace proactive objection and correction guidance in `plainspoken` and
  `dissect` with an explicit prohibition on model-added rebuttals, acceptance
  warnings, and proof demands. Preserve source attribution, source-internal
  disagreements, and accurate failure and permission reporting.
- Remove the actor-profile counterexample instruction and update static
  contract checks to the adopted behavior.

### Evaluation

- Record a [15-generation explanation-framing pilot](https://github.com/FuqingZh/skills/blob/v2.1.0/docs/testing/20261117-explanation-framing-pilot.md)
  across GPT, Qwen, Grok, and DeepSeek. Results vary by model and context;
  adoption follows user preference, not demonstrated general quality gains.
  Private inputs and outputs are not published.
  Eight fresh follow-up generations compare the longer prohibition with its
  concise replacement; outcomes remain mixed.
- Record a [repeated cross-task pilot](https://github.com/FuqingZh/skills/blob/v2.1.0/docs/testing/20261117-explanation-transfer-pilot.md):
  48 attempts, including incomplete answers and provider/harness failures;
  no demonstrated stable improvement or general regression.

## 2.0.0 — 2026-11-17

Six first-party skills, a minimal global router, and consolidated engineering
references. This is a major release because published reference paths, global
instruction behavior, and historical execution entrypoints have changed.
See the [v2 migration guide](docs/migrations/v2.md) before upgrading.

### Added

- `plainspoken` for substantive natural-language expression and `dissect` for
  in-depth analysis, with English instructions and task-specific references.
- A [release evidence summary](https://github.com/FuqingZh/skills/blob/v2.0.0/docs/testing/20261117-v2.0-release-evidence-summary.md)
  linking measured repository reductions, original human feedback, comparisons,
  failed attempts, and untested boundaries.
- A dedicated [installation reference](docs/installation.md), reached from the
  simplified English and Chinese READMEs.

### Changed

- Move the shared template from `codex/AGENTS.md.template` to
  `templates/AGENTS.md.template`. It now contains only three skill routes:
  `plainspoken`, `dissect`, and `calibration`. Install skills before refreshing it.
- Make calibration routing conditional on the task. Consolidate substantive
  ownership across naming, design, verification, debugging, workspace ownership,
  document types, and project layout; defer to repository and consumer contracts.
- Simplify document guidance without compulsory planning stages or document
  bundles. Use the stable `references/docs/project-layout.md` entrypoint.
- Keep Ruff defaults with linter guidance and diagnostic exceptions with
  verification. Retain narrow authorization, review, and runtime-release boundaries.
- Separate formal project documents, task working material, and requested
  retrospectives. Scope retrospective depth to evidence-comparison needs and
  dissect's future-path analysis to forecasting questions.
- Clarify code-documentation conventions and distinct caller-facing examples;
  retain disclosure of material behavior and contract gaps.
- Remove duplicate OpenAI display metadata and default prompts. Only closeout
  and retrospect retain `agents/openai.yaml`, enforcing explicit invocation;
  validators check supplied metadata and effective cross-client invocation policy.

### Breaking changes and retirement

- Stop discovering or rendering private host-profile paths in the installer.
  Existing private files and text outside managed blocks remain untouched.
- Remove superseded guidance, compatibility pointers, and forwarding anchors.
  External consumers must update links using the migration guide; no compatibility
  stubs remain. Historical snapshots and frozen evidence retain their original bytes.
- Retire `scripts/run_writable_agent_eval.py` and
  `scripts/run_progressive_validation_selection_eval.py` with their dedicated
  runtime tests. Preserve all 20 original source files as byte-identical text in
  the [runtime archive](https://github.com/FuqingZh/skills/blob/v2.0.0/evaluations/archive/writable-agent-runtime/README.md),
  with independent evidence and provenance checks. Runtime compatibility failures
  were retired, not repaired.

### Validation and evidence

- Preserve installer home selection, verified backups, marker migration,
  foreign-file protections, idempotency, and isolated preview behavior.
- Isolate OpenEvals test scratch directories from local development environments.
  Keep required coverage thresholds and CI protections unchanged.
- The evidence snapshot reports 591 passing tests and 100% line coverage of
  maintained Python tools. Final-package answer-quality, native routing, cost,
  and latency improvements have not been established. Early writing feedback is
  scoped to its frozen candidates; static checks are not model-quality evidence.

## 1.0.0 — 2026-11-09

First repository-level versioned distribution.

- Rename the repository to `FuqingZh/skills`; preserve skill names, private
  calibration configuration, and historical provenance.
- Emit `FuqingZh/skills:begin/end` global markers and migrate valid legacy
  `calibration:begin/end` blocks with backups. Reject mixed or mismatched markers.
- Distribute `calibration`, `writing-code-docs`, `closeout`, and `retrospect`
  through upstream skills CLI.
- Limit `install.sh` to global instructions, with managed blocks for Codex,
  Grok Build, and Pi. Preserve block-external text and ordinary refresh backups.
- Require explicit `--force` and a verified backup for replacing an unmarked
  Codex regular file. Reject malformed blocks and nonregular targets.
- Keep `./install.sh` as the executable Bash entrypoint with four options:
  `--agent`, `--dry-run`, `--force`, and `--help`. Existing changed files are
  always backed up; custom homes use environment variables.
- Retire `--skills-only`, `--instructions-only`, `--profile`, `--no-backup`,
  and the three `--*-home` options with explicit errors.
- Add ownership-limited `scripts/cleanup-legacy-links.sh` for legacy links.
  Normal installation performs no skill cleanup; no uninstall wrapper is kept.
- Archive patched `teach` and `grilling` with byte-integrity manifests and
  historical provenance. Upstream Matt grilling is an independent user choice.
- Provide English and Simplified Chinese README entrypoints, with both covered
  by Markdown lint and link validation.

See [migration instructions](docs/migrations/skills-cli.md) and
[release policy](docs/releases.md). These lifecycle changes do not establish
improved model behavior or compatibility for upstream grilling's subagents.
