# Keep article editing local and test skills against a plain request

Date: 2026-12-13
Status: Accepted

## Decision

Keep the Writing standard in Memex. Do not publish a general article editing
skill or add its instructions to `plainspoken`. This decision
covers the candidate derived from actual website revisions. The earlier
[media course decision](2026-12-12-media-course-skills.md) concerned a
different set of prompts.

For future comparisons, include a one-sentence request stating what the user
wants without teaching the method. The [review guidelines](../../AGENTS.md#review-guidelines)
carry this requirement. A general review and a request for structural review
can elicit different judgments even without a skill. Compare against both to
identify what the added instructions contribute and what they displace.

## Evidence

Three rounds used the same four Chinese technical articles from Memex history.
Independent sessions reviewed the drafts in both orders. A model reviewer
scored anonymized recommendations against criteria set before each round.
Historical edits provided examples of the author's preferences. Alternative
edits could also be reasonable.
The [review archive](https://github.com/FuqingZh/skills/blob/367b5ee163826f655e33479bab5f37550576cfe8/evidence/Memex%E7%BC%96%E8%BE%91%E5%88%A4%E6%96%AD%E5%AE%9E%E9%AA%8C/README.md)
groups all 26 submissions by article and links each recommendation to its
original submission.

1. **Six reviews with flexible length.** Both candidate runs treated a storage
   workaround as a local case and questioned whether reversing a comparison
   required recomputation. The latter finding emerged during review. The
   candidate averaged 244 Chinese characters per article, compared with 187
   for `plainspoken` and 124 for a general review. None of the six reviews
   reproduced the author's decision to split task requests from output
   acceptance.
2. **Twelve reviews with equal space.** Each article received three comments
   of 64–70 non-whitespace characters. Removing guidance on implementation
   choices, placement, or repetition one at a time never eliminated its
   target finding in both orders. All eight structural reviews moved a Docker
   example next to the explanation it supported. All four general and
   `plainspoken` reviews flagged a mismatch between the text and copying the
   whole application directory. None of the eight structural reviews did.
3. **Eight reviews comparing a plain request, two short variants and the full
   candidate.** With the same space limit, “请从文章结构和材料取舍的角度审稿。”
   and the full candidate both moved the Docker example and cut repeated
   explanations of agent responsibilities in both orders. Only the full
   candidate explicitly recommended a separate article on field migration
   in both runs. Two shorter reviews said to separate the passage without
   specifying where it should go. Adding a counterfactual check to the short
   prompt produced no repeatable gain on either implementation question.

### What did the skill improve?

When a skill helps a model meet one requirement, does it improve the model's
ability to do the task, or does it shift the model's attention from one
judgment to another?

With room for only three comments, a suggestion to move the Docker example
could displace a warning about what the command actually copies.
The reviews show what the model reported, not how it allocated attention.

On fresh drafts, compare the skill with a one-sentence request for the same
kind of review. Count structural improvements and missed technical errors
separately. Then give both groups more room. If the warnings return, the
comment limit may explain the trade-off. A skill that consistently spots more
structural problems than the simple request without missing more technical
errors shows a gain on the task.

## Editing conventions worth keeping locally

Name the actor when responsibility changes. Distinguish a team choosing a
design from a process executing it. Keep first person when it identifies
who made a choice or observed a result. For parallel responsibilities, give
the shared point first, then pair each role with its action. Use the same
order as the accompanying figure when readers need to compare the two.

A separate spot check used six short Chinese passages, including two source
excerpts and four adapted or constructed cases. A plain polishing request
and the same request with `plainspoken` each ran in both orders. All four
responses removed four redundant uses of “我们” from a process description
and retained one of five for a team decision. Three added a second “我们”
to a different source passage. All four named the agent responsible for
checking archive conditions. None introduced a summary sentence or a
role-by-role list for the three-layer example. These observations support
keeping the site's house style explicit. A short polishing request did
not test whether a dedicated prompt would improve these choices.

## Scope

The three structural trials measured which recommendations reached the
author. They did not test automatic invocation, revised articles, or reader
comprehension. The same drafts informed the criteria and later comparisons.
Reconsider a skill if it repeatedly improves decisions on fresh drafts over
a plain request and relevant existing skills without sacrificing essential
technical checks.
