# Retire dissect

Date: 2026-12-14
Status: Accepted

## Decision

Remove `dissect`, its three reference pages, and its shared trigger in v4.
Keep no manual-only copy, alias, or substitute rules in another skill.
The last release with the original files is `v3.0.2`.

Apply Occam's razor to the catalog. When a plain request and existing skills
repeatedly support the same decision, prefer the smaller set of instructions.
Keeping a skill adds a name to discover, material to load, and behavior to
maintain. A distinctive user preference or a repeatable improvement can
justify that cost. For this skill the evidence fell short.

## What changed our decision

The earlier review at `409ecb3` kept both skills after six analysis trials
and a replay of historical corrections. The trials found promising individual
answers. A competing-explanations prompt won more reviewer preferences on
two acquisitions but tied the existing skill at 40/40 for coverage. Given
facts can test interpretation while hiding whether a model finds new evidence.

In a search trial the candidate proposed a mechanism in four of four investigation
notes, twice as often as each other group. Once reviewers required reliable
follow-up as well, the candidate and an ordinary request each passed two of
four. The unassisted group alone found an earlier matching set of swap limits.
The [correction replays](2026-11-17-expression-and-analysis-framing.md) also
gave little evidence that routinely adding `dissect` to `plainspoken` prevented
recurring mistakes. A second review cleared one previously flagged answer.

We then ran 40 fresh, single-question Codex CLI 0.177.4 sessions with GPT-6.3
Astra at high reasoning effort. Eight questions ran twice per template in
opposite template order, plus once each with an empty instruction file.
We loaded the template as a project `AGENTS.md` in isolated directories,
leaving the installed skills discoverable. The questions named no skills.
We checked file contents returned by tools and had two model reviewers per
answer independently score shuffled final answers in opposite orders.
The [experiment archive](https://github.com/FuqingZh/skills/blob/367b5ee163826f655e33479bab5f37550576cfe8/evidence/Routing09/README.md)
pairs all 40 answers with observed file reads and both reviews. It also
includes the six earlier analysis trials.

| Instruction file | Full dissect reads | Partial reads | Actor page reads | Full plainspoken reads |
| --- | ---: | ---: | ---: | ---: |
| v3 template | 10/16 | 1/16 | 4/16 | 16/16 |
| Only the dissect line removed | 0/16 | 0/16 | 0/16 | 16/16 |
| Empty | 2/8 | 0/8 | 1/8 | 0/8 |

In the ten pairs where only the original template elicited a full read,
both versions earned 20/20 for content and 20/20 for reasoning. Prose scored
19/20 with the original and 20/20 without the line. Both versions spotted that
budget control could undermine staffing autonomy in a negotiation. The only
content and reasoning difference across all 16 pairs occurred on a social
question where neither answer read the skill.

The strongest case for keeping the trigger came from a disclosure question.
Both answers with the actor page distinguished when a reporter obtained a
document from when it appeared in print and proposed a common cause for an
investor's exit and the disclosure. One of two answers without the line also
made both points. This may matter for consistency. The small sample, high
ratings, and one client leave rare losses and open investigations
unresolved. Removing the files themselves was outside this routing test.

## Alternatives and consequences

- **Keep the automatic trigger.** It reliably changed what the model read.
  We found no repeated improvement in the decisions those readings supported.
- **Keep the skill for manual use.** An explicit request still loaded it
  after deleting the line. No recurring task demonstrated a need for that
  separate interface. The release history preserves the material.
- **Fold the guidance into plainspoken.** This would spread analysis rules
  to ordinary writing tasks despite the limited evidence for them.

Existing callers must [migrate](../../CHANGELOG.md) or remain on v3.
Reconsider a narrower intervention if independent real corrections show
repeated missed evidence, unsupported attribution, or unsolicited criticism.
Replay the request before the correction and compare with a plain request
on fresh cases, including a control where the disputed behavior is useful.
