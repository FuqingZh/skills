# Concise explanation-first framing for plainspoken

Date: 2026-11-17
Status: Accepted

## Context

The original decision covered `plainspoken` and the subsequently
[retired `dissect`](2026-12-14-retire-dissect.md). Earlier wording encouraged
models to add their own objections and counterexamples, which produced
unsolicited proof demands, acceptance warnings, and corrective detours
during pure explanation tasks. Multiple pilots tested
shorter wording, request-scoped evaluation branches, and automated LLM
preference judges (archived in Git history at `v2.1.0` and commit `179747a`).

## Decision

- Keep the concise prohibition against assistant-added objections, corrections,
  acceptance warnings, and proof demands in
  [`skills/plainspoken/SKILL.md`](../../skills/plainspoken/SKILL.md).
  Preserve the examples and conditions needed to explain the answer.
- Treat this wording as an explicit user preference decision, not a claimed
  cross-model quality gain.

## Rejected Alternatives

- **Proactive constructive-objection guidance**: Consistently triggered
  unsolicited cautions and proof-gap disclaimers across GPT, Qwen, Grok, and
  DeepSeek samples (`v2.1.0` framing pilot, 23 generations).
- **Paired request-scoping clauses ("evaluate/correct directly when asked")**:
  Tested in 64 fresh generations (`179747a`). It made GPT more direct on one
  explicit evaluation prompt (coverage 0.77–0.88 to 0.99), but did not fix
  repeated known-limit reminders in completion reports (still 2/3 usable
  reports plus 1 pseudo-tool output failure) and did not reliably reduce
  unsolicited commentary.
- **Automated LLM preference judges as adoption gates**: Earlier v3/v4 judge
  runs exhibited order conflicts and high contract-invalidity rates (19/24
  invalid in v4), and the request-scoping aside judge missed subtle completion
  reminders (0.02–0.04 on known-limit repetitions). Automated judges cannot
  replace human review for subtle style preferences.

## Consequences

- High-frequency explanation and reporting tasks avoid defensive disclaimers,
  at the small cost that explicit textual critique prompts may occasionally
  need direct user framing.
- Future wording changes must be evaluated one skill at a time on fresh
  representative tasks rather than relying on static checks or automated judges.

## December 14, 2026 review

Retain `plainspoken` for the maintainer's preference for concise answers.
The [retirement decision](2026-12-14-retire-dissect.md) covers the analysis
trials and the later routing comparison. The original joint review remains
available at commit `409ecb3`.

### Replaying earlier corrections

Each Astra version answered eight target questions and four controls in both
orders per condition at high reasoning effort. The twelve questions comprised
eight authored cases with real feedback, three historical reading questions
and one reconstructed continuation. Both skills were available at the time.
Two model reviewers per answer saw shuffled, anonymous responses in opposite
orders. Counts require agreement
that the unwanted behavior recurred. The second review mixed the original
6.3 answers with fresh 6.2 answers.
The [replay archive](https://github.com/FuqingZh/skills/blob/367b5ee163826f655e33479bab5f37550576cfe8/evidence/Regression08/README.md)
includes all 240 answers and both rounds of scoring. It summarizes the
private reading prompts for G, H and I, so those inputs cannot be replayed
verbatim.

| Condition | 6.3 first review | 6.2 mixed review | 6.3 mixed review |
| --- | ---: | ---: | ---: |
| No added instruction | 3/16 | 1/16 | 3/16 |
| Ordinary request for reasons | 2/16 | 2/16 | 2/16 |
| `plainspoken` | 2/16 | 1/16 | 2/16 |
| `dissect` | 1/16 | 0/16 | 0/16 |
| Both | 3/16 | 0/16 | 3/16 |

- No unassisted 6.2 failure occurred in both orders. Neither version reproduced
  several old habits, including preemptive self-defense and unrelated closing
  advice about self-discipline. This leaves little evidence that upgrading to
  6.3 removed the need for either skill. The original client context was
  unavailable. Two orders of one question give limited evidence of recurrence.
- Compared with unassisted answers, `plainspoken` shortened 19/24 answers on
  6.2 and 18/24 on 6.3. Mean non-whitespace length fell 10.7% and 9.4%.
  All 80 control answers preserved the tested explanations and corrections.
- On a reading question, the ordinary request prompted unsolicited evaluation
  in one order on each model. Either skill alone avoided it. One ambiguous
  social reply accounted for 9 of 14 confirmed failures in the mixed review.
  Both first reviewers faulted a 6.3 `dissect` answer for listing motives
  without evidence. Both later reviewers credited its distinction between
  literal meaning and emotion. That reversal changed the 6.3 `dissect` count
  from one to zero. Excluding this question leaves both unassisted models at
  1/14 in the mixed review.

### Collecting the next cases

When a user corrects a real answer, keep a private record of the request and
necessary preceding turns, model, client, active instructions and available
tools. Separately save the disputed passage, the user's correction, what it
cost them and what a better answer must preserve. Keep private transcripts
out of Git. Distinguish observed corrections from reviewer hypotheses.

Replay up to the request, withholding the answer and correction. Pair it
with a case where the disputed move is useful, such as explicitly asking
whether a statistical inference is valid. Apply the
[comparison rules](../../AGENTS.md#review-guidelines) on fresh cases.
Count both fixes and new failures. Keep the strongest counterexample.

One lead emerged after scoring. All 20 responses to the ambiguous reply
suggested the same rescheduling time although the user asked about meaning.
Check whether unsolicited advice displaces explanation in unrelated cases.
Score the use of evidence separately from offering advice.

## December 27, 2026 review: when shorter answers lose a step

Keep `plainspoken` unchanged. A table can repeat an explanation
or supply the comparison the reader asked for. A follow-up question can
start an unwanted detour or fulfill an earlier agreement. Check the request
and that agreement before scoring either as a defect. Set format and pacing
preferences where the task is defined.

We replayed eight follow-ups twice per condition, keeping the immediately
preceding exchange fixed and withholding the original answer. The comparison
used Pi 1.12.0 and GPT-6.3 Astra at high reasoning effort and low verbosity,
with tools disabled and instructions supplied directly. The combined variant
asked for concise prose with a worked example or intermediate steps and
discouraged headings, tables, closing summaries and follow-up exercises
unless requested.

| Condition | Confirmed repetition | Repetition disputed | Essential content retained |
| --- | ---: | ---: | ---: |
| No added guidance | 14/16 | 1/16 | 14/16 |
| Plain request for clarity, brevity and depth | 2/16 | 2/16 | 11/16 |
| Current `plainspoken` | 14/16 | 0/16 | 14/16 |
| Add only the format and exercise restrictions | 8/16 | 1/16 | 15/16 |
| Add both instructions | 2/16 | 2/16 | 13/16 |

The same model scored anonymized answers twice in opposite orders. We
counted repetition only on agreement. Both passes had to credit the facts,
reasoning and necessary qualifications for an answer to count as complete.
The combined variant matched the plain request on confirmed repetition and
retained essential content more often. But it lost a step the current skill
preserved: one answer gave a changed input and the expected result without
showing how the fault would change the observed result.

The restrictions alone looked promising. On seven follow-ups, three new,
confirmed repetition fell from 14/14 to 9/14, but both runs of a new case
omitted a required operating condition. The current skill missed it once.
A global restriction would also apply where the reader benefits from a
comparison or recap without knowing to ask for it.

In a separate comparison starting from empty histories, four topics ran
for two turns, twice each. Confirmed repetition occurred in 11 of 16
unassisted replies, 4 with a plain request and 4 with `plainspoken`.
The tasks differed from the replays, so these counts cannot isolate a
history effect. Neither test measured automatic selection or reader effort.

Before changing the global default, compare fresh starts with follow-ups
and vary surrounding instructions separately. Include a task where the
reader needs the disputed format. Check which reasoning steps survive,
not just how many words disappear.

## Reopen When

- Repeated real-session use shows `plainspoken` suppressing
  explicitly requested criticism, teaching corrections, or code reviews.
- Independent corrections reveal a recurring failure and a targeted change
  prevents it more consistently than an ordinary request without losing the
  useful behavior in paired controls.
