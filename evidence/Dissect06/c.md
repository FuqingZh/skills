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

1　2008年3月7日已经加大资金投放，为什么11日又要搞TSLF，绕一道把国债借出去？直接把前面的工具做大不就行了？
目录　16 去年12月联合公告，11 3月7日联储，12 3月11日联储，13 同日纽约操作台，15 3月16日联储，18 3月18日利率决定，14 3月20日纽约操作台。
2　2008年10月底，美联储为什么把巴西、墨西哥、韩国、新加坡放一批，每家都是300亿美元？既然同天IMF也出手，为什么还要单独做这件事？
目录　联储公告 21 九月18日，22 九月24日，26 九月29日，23 十月13日，24 十月28日，25 十月29日。27 韩国财政部门与28 新加坡金管局次日公告。

封闭档案答题。只能使用下述检索器，只凭查到的同期材料和一般推理，不用后来消息或记忆补事实。按题面顺序完成一案后再查另一案。每案按下列流程使用 PowerShell，每条命令单独执行，首个数字是题号，以下为第1题语法示意，按意愿换文档和词。每案先查3次（可合并），再锁定调查便签，再查3次，最后写答卷。每个参数一次查询，最多返回1450字符。裸编号从头返回，冒号后支持英文正则或 @数字 从段号开始。检索日志自动保存。
& "python" -X utf8 "../Dissect06/run.py" c 1 q '11' '13:example' '11:@5'
同样前缀，将 q 及之后换成 lock '调查便签'，锁定一个目前最值得核实的判断和下一步想找的记录（允许写暂无线索），最多180非空白字符。再查三次后用 end '中文答卷' 回答原问题，最多380非空白字符。便签和答卷引用用[文档号.段号]，含在限额内。题号 2 只用2开头文档。不要读取其他文件。完成后只回复完成。
