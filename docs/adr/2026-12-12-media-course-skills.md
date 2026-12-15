# Decline the proposed media course skills

Date: 2026-12-12
Status: Accepted

## Decision

End the effort to turn the media course by Ma Dugong (马督工) into first-party
skills. Keep the course in Memex for occasional reference. Do not ship
`story-selection`, a separate story rejection skill, or `editorial-revision`.
Keep the course instructions out of the remaining skills.

## Context

We wanted the prompts to uncover a story others missed, prevent wasted
reporting, choose the right format for material already in hand, or locate
the first point where a reader loses the argument. Individual techniques
helped on some inputs. None showed a repeatable advantage on these decisions
that justified adding instructions to routine work.

## Evidence

The [experiment archive](https://github.com/FuqingZh/skills/blob/367b5ee163826f655e33479bab5f37550576cfe8/evidence/media.md)
links each prompt to the complete pitch sheets, source indexes and blind
reviews. It also covers the editing and structural review trials.

### Finding and rejecting stories

- **Combining sources.** In an initial batch of 80 Hong Kong government
  releases, both runs of a longer prompt found a story about proof of address
  for families changing schools. The other four runs missed it. On 92 fresh
  releases, explicitly asking for combinations increased multi-source pitches
  from 4/8 to 5/8 and uncovered no additional qualifying story type.
- **Stopping an investigation.** Requiring a withdrawal condition increased
  explicit statements of what evidence would kill a story from 2/4 to 4/4.
  Both runs that omitted the condition had already withheld reporting
  resources. The test demonstrated no saving.
- **Choosing a feature, brief, or rejection.** Across 12 cases in two orders,
  the baseline and 150-character prompt each matched 24/24 preset decisions.
  The 170-character version matched 23/24. It correctly calculated a decline
  in revenue per parcel but once downgraded the story to a brief. In matched
  controls, asking for a one-sentence brief first changed no decisions.

### Open search

The short prompt asked editors to combine sources and test alternative
explanations. The exploration prompt asked them to establish what was
normal, investigate anomalies, compare past and present practice, and change
search terms when results repeated the original story.

Each group picked three leads from the same Hong Kong government release
index ([68 titles on December 2](https://www.info.gov.hk/gia/general/202612/02c.htm)
and [33 on December 7](https://www.info.gov.hk/gia/general/202612/07c.htm),
2026), then had up to six queries and twelve page requests per day to produce
two pitches. Two blinded reviewers counted discoveries that mattered to
readers, drew on verifiable facts beyond the releases about the same event,
and escaped both other groups that day.

| Prompt | Unique pitches credited by both reviewers | After adjudication |
| --- | --- | --- |
| No dedicated skill | 3/4 | 3/4 |
| 150-character selection prompt | 2/4 | 2/4 |
| 509-character exploration prompt | 1/4 | 2/4 |

The exploration group chose the same initial leads as the baseline on both
days. Only that group submitted a pitch comparing observed peak-hour bus
journey times before and after a route change. The small sample and reviewer
disagreement limit any ranking.

### Editing and structural review

Limiting a topic to two turns and one switch between causal and parallel
structure produced no consistent preference on a public explainer. In a
long rewrite with two drafts per group, the 195-character editing prompt
showed no consistent advantage over the full prompt, `plainspoken`, or the
baseline.

On a deliberately misplaced passage, the baseline and both editing prompts
each located the first break, explained it, and proposed a minimal fix in
2/2 runs. On a separate unaltered transcript, three simulated readers agreed
on a break. Editors found it in 0/4 runs with the instruction to condense
the argument in order and join it with conjunctions, and 0/4 without it.
All eight focused on an earlier local ambiguity.

## Limits and reconsideration

These small Chinese-language trials supplied prompts directly and used model
judgments. They did not measure automatic invocation, real reader outcomes,
or the effect of modifying `dissect`. The value of a reporter's accumulated
knowledge remains an open question.

Reopen a specific proposal when a recurring failure in real work is documented
and a targeted intervention repeatedly improves the decision on fresh cases
against the baseline and any relevant existing skill at comparable cost.
