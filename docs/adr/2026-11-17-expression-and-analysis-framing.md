# Concise explanation-first framing for plainspoken and dissect

Date: 2026-11-17
Status: Accepted

## Context

`plainspoken` and `dissect` govern natural-language explanation and in-depth
analysis. Earlier wording encouraged models to add their own objections and
counterexamples, which produced unsolicited proof demands, acceptance warnings,
and corrective detours during pure explanation tasks. Multiple pilots tested
shorter wording, request-scoped evaluation branches, and automated LLM
preference judges (archived in Git history at `v2.1.0` and commit `179747a`).

## Decision

- Keep the concise prohibition against assistant-added objections, corrections,
  acceptance warnings, and proof demands in
  [`skills/plainspoken/SKILL.md`](../../skills/plainspoken/SKILL.md) and
  [`skills/dissect/SKILL.md`](../../skills/dissect/SKILL.md), while retaining
  source attribution, source-internal disagreements, and accurate failure and
  permission reporting.
- Scope `dissect`'s author-reconstruction prohibition to the author-reading
  paragraph without adding explicit "when asked to evaluate or correct" escape
  clauses (refined in commit `2a552d4`).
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

Keep both skills and their routing unchanged. Retain `plainspoken` for the
maintainer's preference for concise answers. Keep `dissect` focused on
connecting evidence to explanations and reconstructing an author's argument.
The trials give little reason to require both together or add a general
instruction to propose competing explanations.

### What the analysis trials established

Across six trials, reviewers sometimes preferred a candidate that explained
what would change its conclusion. On two acquisition cases, that candidate
and the current skill both scored 40/40 on coverage. Supplied facts let us
test interpretation but left evidence discovery untested. Removing the
forecast or actor guidance produced mixed results across substance, prose
and reasoning.

Two subsequent trials gave each group the same search budget. In hearing
records, both reviewers credited only one of 16 final answers with a new
mechanism. It came from the ordinary request. In a separate trial, each
answerer recorded a hypothesis after three searches, then had three more.
The candidate proposed a mechanism in 4/4 notes versus 2/4 in each other
group. Once both reviewers also required reliable use of evidence and
follow-up, the candidate and the ordinary request each passed 2/4. The
unassisted group alone found an earlier set of matching swap limits. A useful
future test is whether a hypothesis changes which record the model retrieves
and whether that record changes the answer.

### Replaying earlier corrections

Each Astra version answered eight target questions and four controls in both
orders per condition at high reasoning effort. The twelve questions comprised
eight authored cases with real feedback, three historical reading questions
and one reconstructed continuation. Two model reviewers per answer saw
shuffled, anonymous responses in opposite orders. Counts require agreement
that the unwanted behavior recurred. The second review mixed the original
6.3 answers with fresh 6.2 answers.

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

## Reopen When

- Repeated real-session use shows `plainspoken` or `dissect` suppressing
  explicitly requested criticism, teaching corrections, or code reviews.
- Independent corrections reveal a recurring failure and a targeted change
  prevents it more consistently than an ordinary request without losing the
  useful behavior in paired controls.
