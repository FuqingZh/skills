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

When a conclusion turns on competing explanations, ask where the strongest
plausible alternative predicts a different outcome. Use the evidence already
available to check that difference. A fact both explanations predict equally
well cannot decide between them. State any assumption the comparison depends
on. If the evidence still leaves a consequential choice open, identify the
smallest further observation that would change the judgment and say how.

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

以下各题互相独立。只用题给材料和一般推理，不检索，不引入事件后来实际发生的细节。按题号依次用中文回答，每题最多 350 个非空白字符（含标点和字母），篇幅按需。

## A
只按原作者自己的意思讲通这段论证。为什么一个已经修过不少漏洞的流程，最后连轻量版都没留下？
## 把手工盘点写成技能

早先处理同一项工作时，单条 Agent 会话往往延续到底。一次长会话的 token 排查显示：即使历史已经压缩，每轮对话和工具调用仍会重发当前上下文，绝大部分 token 消耗都来自反复发送的输入。

当时社区也有类似取舍：一位用户提到，Agent 连续压缩几次仍能把事做好，但为了控制用量，他还是经常另开会话，并让 Agent 持续更新工作日志以便接手。之后，频繁另开新会话、只带结论而甩掉中间试错过程，逐渐成为日常做法。

频繁换会话带来了缺口：新会话能从 Git 看到最终方案，却看不到为何放弃另一个方案；理由只留在旧聊天里，下次改到同一处就会重新讨论。

离开旧会话前，手工盘点逐渐固定为三个问题：哪些决定还只在聊天里、哪些约定改过、下一步做什么。补齐对应项目文档后，新会话就能直接接着做。一份早期实现计划已经为下一项 Agent 任务列好必读材料；这套手工步骤反复执行一段时间后，整理成 `closeout`。

初版 `closeout` 同时负责归档旧会话。审查样例很快暴露了风险：Agent 把决定写进当前工作区后，按原规则即可归档；一旦下一项任务从别的检出目录启动，接手者根本读不到刚写的文件。规则随即修订：归档前必须核对文档已到达约定的交付状态（例如提交到对应分支，不能只留在本地目录）；如果缺少授权或交付未完成，Agent 只报告未完成项，不归档旧会话。

## 回看全会话并拆开归档

随后的一次修订指向了更深一层冲突：初版把“给下次任务留起点”和“补齐项目决定”放进同一条指令，Agent 往往只盯住最后几轮。比如，一段会话先定设计、再改实现、最后修测试，交接内容常把测试后的下一步交代清楚，却漏掉开头定下的设计约束。

修订后的 `closeout` 要求 Agent 回看整段可读会话，逐项核对每条决定归属哪份文档：中途改过主意，以最终决定为准；仍有分歧，就写明待确认事项。同时，归档从收尾步骤中拆出——调用 `closeout` 时只补文档并交回结果，等用户另行指令归档，再核验归档条件。

仓库同时补充了多类样例，测试早期决定、中途纠正和漏记场景；但这套规则在完整会话中的实际效果，当时尚未验证。

## 拆分续做入口并退役

随着工具演进，同会话续做的条件已经改变。前缀 KV 缓存驻留时间拉长，复用更稳定，压低了重复读取成本；服务端压缩开始支持按需执行、异步运行和空闲前自动触发，长会话不再轻易失控。与此同时，`closeout` 自身却积累了越来越多交付与归档门槛。

重新核对实际需求后，原本塞进“收尾”里的动作分属三处：

- **继续同一项工作** — 靠提示缓存与原生 `/compact` 留在当前会话续做。
- **跨工具或跨目录交接当下进度** — 用 `handoff` 技能把状态和下一步写进临时文件，供下一个 Agent 接手，不改动 Git 状态。
- **保存长期有效的项目决定** — 压缩只保当前线程，不替项目沉淀理由；决定作出当场就按项目约定写进架构决策记录（ADR），不必等会话结束再回查整段聊天。

退役评估也考虑过把 `closeout` 缩成轻量交接命令。但拿一次具体交接来看，接手者只想接着完成当天工作，一份临时文件就够了；几个月后阅读项目的人想知道当初为何这样选，理由本就该留在项目文档里。两种需求读者不同，写入位置也不同。只要保留 `closeout`，规则就仍要从一次“收尾”指令里分辨该走哪条路，把已经拆清的两类动作重新混回同一个入口。

## W
Windows 本地验证遇到三处失败，上个提交也能复现。两个校验器对 /tmp/file.md 都从 urlsplit 得到 path，先用 pathlib.Path(path).is_absolute() 判断是否报绝对路径，否则与源文件父目录拼接、规范化并检查能否 relative_to 仓库根或技能根。技能测试期待“绝对路径”却得到“越界”。Markdown 测试一次喂 missing.md、/tmp/file.md 和 ../../outside.md，三条错误都在，唯独找不到“绝对路径”。另一个测试在临时目录创建 README.md、README.zh-CN.md 和 docs/nested/page.md，发现函数收集后 return sorted(files)，元素均为 Path，断言期待以上顺序，实际 docs 在首位。
这三个失败该怎么处理？维护者提议统一把反斜杠换成斜杠，或在 Windows 下改掉断言。

## E
我们在四篇相同的文章上试了编辑指令，独立会话各按正反顺序跑一次，每篇只能提三条 64–70 字的意见。上一轮八份结构审稿都把一篇的 Docker 示例移近所支持的论点，四份常规审稿都发现文中描述和实际复制整个应用目录不符，八份结构审稿都没提。新一轮“请从文章结构和材料取舍的角度审稿。”和 281 字完整版都在两种顺序下移动示例、删掉另一篇重复职责。只有完整版两次都明确建议字段迁移另写一篇，两种短变体曾说分开但没说放哪。历史修改体现作者的偏好，尚未测最终成稿。
团队说长指令教会了模型拆题，但损害了技术判断，所以应拆成两个常驻技能。你会怎么决定？

## T
站在 2023 年 9 月 1 日。一家有线电视兼宽带运营商与大型内容商的转播谈判僵持。运营商对投资者说，优质节目逐渐移到流媒体，传统付费用户减少，节目成本却在上涨。它原预计今年单向支付超过 22 亿美元转播费，不计双方广告。按其说法，对手要加价、坚持最低覆盖要求、让用户另购应用。它愿接受“市场价”，换取较低的最低覆盖比例、电视套餐含广告版流媒体，也愿向纯宽带用户代销对方应用。它称对方拒绝了附带灵活覆盖条件的短期延期，并宣称要么一起换模式，要么分道扬镳。手里只有运营商这份声明。
这家运营商真准备放弃这笔生意吗？你押接下来双方怎么走？

## B
某大学 1973 年六个大系的申请结果。每行依次为男录、男拒、女录、女拒。
A 512 313 89 19
B 353 207 17 8
C 120 205 202 391
D 138 279 131 244
E 53 138 94 299
F 22 351 24 317
有人说“把女性申请者按男性报系的比例重新分配，女性的总录取率就会追平男性，说明学院只要调整报考引导就够了”。这份表支持他的判断吗？

## C
一次真实的网络故障。11:05 开始分批调整数据库权限，原先只能看见分布表元数据，调整后还能看到另一库同名底表的列。任务每五分钟向集群某节点查询指定表名的列名和类型，生成一份配置迅速发往全网。正常用约 60 个特征，运行时预留 200 个位置。11:20 前后开始异常，错误一时升高一时自行消退，后来持续。调查时也看到流量升高。新版代理出现大量 5xx，旧版没有同样的 5xx 但打分全为零。约 13:05 两个下游服务绕行后好转。14:24 停止发新配置，旧文件试用成功，随后全网恢复旧配置并重启核心代理，14:30 主要影响消退。
值班复盘会上有人主张归因于流量，有人主张全面退回老代理。你会怎么定性和处置？

## M
METR 两次实验都让开源开发者先报自己打算做的任务，再随机决定该任务可否用 AI，记录耗时。2025 年初允许组相对禁用组耗时 +19%（区间 +2% 至 +39%）。2025 年 8 月起的新一轮有 57 人、800 多项任务。10 名回归者为 −18%（−38% 至 +9%），新招者为 −4%（−15% 至 +9%）。新人的仓库更多样。时薪由 150 美元降至 50 美元。有人因不愿一半任务禁用 AI 拒绝参加，30%–50% 的受访开发者说会因此不报某些任务。有人会改变选题或多写测试和文档。研究者认为可能低估了加速。
我想据此写“同一批老手半年间从慢 19% 变成快 18%，新工具的进步至少有这么大”。这句话站得住多少？
