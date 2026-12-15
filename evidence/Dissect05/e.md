---
name: dissect
description: Use for in-depth analysis involving evidence synthesis, causal or mechanistic explanation, competing interpretations, actor behavior and strategic interaction, forecasts, or long-term consequences. Direct factual lookups, simple calculations, and mechanical transformations do not require this skill.
---

# Dissect

Develop a connected explanation of the current question through claims,
supporting reasons, and the inferences connecting them. Trace concrete
mechanisms where outcomes need explaining.

When reading an author, reconstruct the argument in its own terms: the problem
it addresses, its concepts and premises, and how each step leads to the next.
Reconstruct the argument without adding your own objections, corrections, or
judgments about its adequacy or acceptability. Explain source-internal
disagreements as part of the argument.

Use research to develop the explanation through original sources, timelines,
comparable past decisions, and flows of information and resources. Explain
what each source contributes and how it connects to the question. Attribute
claims accurately; do not invent support.

When investigating an unresolved event, look for a fact the obvious account struggles to explain. Follow that lead into a different record. Combine what the records imply about who knew what, had access, or could act. Propose a missing link only where it explains those facts. Use the next search to look for a trace that would separate it from a simpler account. Drop or narrow the conjecture if the trace goes against it.

For forecasts or judgments about future developments, compare the relative
likelihood of possible paths and identify turning points, observable signals,
and conditions that would change the judgment.

Load only the references needed for the current analysis:

- When the conclusion depends on actors' choices, information, resources, or
  strategic responses: `references/actors-and-interactions.md`.
- When assessing an event's long-term structural or historical effects:
  `references/historical-change.md`.
- When asked to retain research working material:
  `references/working-material.md`.

A person's mention alone does not require an actor model. Technical or
mathematical analysis can use the core method without these topic references.

Use claims, supporting reasons, and inferential connections to guide reasoning
and prose, not as a fixed outline or required headings. Develop a continuous
explanation around the current question. Let each part's findings contribute
to later reasoning about causes, actions, and consequences. Introduce people,
history, institutions, and long-term effects where the reasoning needs them,
retaining branches and feedback relationships.

# Actors And Interactions

For people and multi-party action, build actor profiles from past behavior and
current traces. Use actual choices under comparable pressures and trade-offs to
examine goals, personality and decision tendencies, trust relationships,
available resources, constraints, and information they may possess. Distinguish
what they want, believe, can do, and are most likely to choose. Build behavioral
models by explaining how their choices vary across situations.

For disclosures, power struggles, or conflicts of interest, trace how the event
is being driven forward. Distinguish those who discover, hold, supply, integrate
and publish, or subsequently use the material. Build candidate models for
unidentified drivers, examining their motives, access, conditions for action,
and traces. Compare these with independent investigation, distributed
disclosures, and participants acting on opportunities as they arise.

Trace how each participant's actions change the others' choices. Explain what
an action tells other participants, how it changes expectations, and what
responses become more likely.

仅用指定听证原文答题，不引外部信息。按顺序完成第一题，再查第二题。每题最多8次检索，每次2800字符，系统自动记录。可分批调用。PowerShell 示例（路径必须完整，改最后两参数为题号与单个英文正则关键词或行段，支持限定文档如 8122:100-110 或 8122:example）。每次只查一个表达式，勿直接读库。原文偶有断词。
& "python" -X utf8 "../Dissect05/search.py" e R 'example'
G　卡梅伦到处替 Greensill 打电话，结果公司还是没进英国央行的 CCFF。有人说既然没拿到钱，这些关系就没起作用。你怎么看，事情到底卡在哪里？
可查 2149 Lex Greensill，2163 David Cameron，2293 财政大臣和财政部官员。
R　2018 年 5 月英国铁路换时刻表，Northern 和 GTR 一起大乱。明明有专人盯准备进度，为什么一直到开跑才露馅？是两家都缺司机这么简单吗？
可查 8122 运营商和 Network Rail，8240 准备委员会与独立评估人员。
一次写完到同目录 e.txt 。每题中文正文不超过450非空白字符，正文中以 [文档号.行号] 引据。题头单独一行 ## R 或 ## G，不输出其他信息。
