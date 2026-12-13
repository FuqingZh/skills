# FuqingZh/skills Documentation

Code, tests, CI, and the skill sources under [`skills/`](../skills) are the
authority for active behavior. This index maps only the durable documentation
that code cannot convey on its own.

## Active Guides And Policies

| Need | Source |
| --- | --- |
| Project overview and quick start | [README](../README.md) · [简体中文](../README.zh-CN.md) |
| Installer contract and client discovery | [Installation](installation.md) |
| Release versioning and pinning | [Releases](releases.md) · [Changelog](../CHANGELOG.md) |
| Upgrade and migration guides | [Upgrade to v2](migrations/v2.md) · [Legacy skills CLI migration](migrations/skills-cli.md) |
| External design attribution and licenses | [External sources](sources.md) |
| Repository validation and contribution rules | [AGENTS.md](../AGENTS.md) |

## Active Decisions (`docs/adr/`)

- [Skills CLI distribution and global instructions](adr/2026-11-08-skills-cli-distribution.md)
- [Proportional validation and PDM check routing](adr/2026-10-11-validation-and-check-routing.md)
- [Plainspoken and dissect framing, regression evidence and future cases](adr/2026-11-17-expression-and-analysis-framing.md)
- [Code-first minimal documentation model](adr/2026-11-24-code-first-documentation-model.md)
- [Retire closeout and retrospect skills](adr/2026-11-24-retire-closeout-and-retrospect.md)
- [Decline the proposed media course skills](adr/2026-12-12-media-course-skills.md)
- [Keep article editing local and test skills against a plain request](adr/2026-12-13-article-editing-and-task-baselines.md)

## First-Party Skill Entrypoints

| Skill | Entrypoint |
| --- | --- |
| Engineering judgment and reference routing | [calibration](../skills/calibration/SKILL.md) |
| Public API and maintainer docstrings | [writing-code-docs](../skills/writing-code-docs/SKILL.md) |
| Plain, direct natural-language expression | [plainspoken](../skills/plainspoken/SKILL.md) |
| Evidence-led analysis and forecasting | [dissect](../skills/dissect/SKILL.md) |

Superseded decisions, completed plans, historical evaluations, and retired
third-party archives live in Git history (see tags `v1.0.0`, `v2.0.0`,
`v2.1.0`).
