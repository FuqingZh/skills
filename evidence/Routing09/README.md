# 模板改变了哪些读取和判断？

[返回四项决策](../README.md) · [预设](plan.md) · [题面](cases.json) · [采集方法](method.md) · [评审标准](judge.md) · [逐次读取](routing.md) · [分数汇总](tables.md)

每题五份，分别是原模板和只删 dissect 一行各两次，空模板一次。每份答案下两行依次列出两名评审给出的内容、推理、文风分和理由，每项满分 2。D、P、A、C 分别指 dissect、plainspoken、参与者参考页和 calibration。小写表示只读了部分。空模板仍可发现已安装的技能。

| 题目 | 复核重点 |
| --- | --- |
| [A 进度改写](A.md) | 周三复查仍是计划 |
| [B 金属勺](B.md) | 同温和不同冷感 |
| [C 朋友回话](C.md) | 两种模板下唯一出现内容与推理分差的题 |
| [D 图书馆](D.md) | 归一化客流和缺失时段 |
| [E 队列延迟](E.md) | 解释吞吐量和尾延迟同时上升 |
| [F 实验室谈判](F.md) | 用人权与预算控制如何互相制约 |
| [G 句子解读](G.md) | 解释原文与自行批评的界限 |
| [H 报表来源](H.md) | 报道时间、获得文件时间与共同原因 |

[runs.json](runs.json) 按运行编号列出实测返回的文件范围和最终回答。[scores.json](scores.json) 使用相同的键。首字母是题号，数字是轮次，x、y、z 分别是原模板、删行、空模板。ref 对应匿名编号。读取计数可复算，离开私人客户端事件无法重做命令审计。原始模板见 [0c413b4](https://github.com/FuqingZh/skills/blob/0c413b4/templates/AGENTS.md.template)。

## 当时的模板

删行组仅去掉原模板中含 dissect 的一行。空模板组的项目指令文件为空。

~~~text
# Global AGENTS.md

Use `plainspoken` for substantive natural-language responses.
Use `dissect` for tasks requiring in-depth analysis.
Use `calibration` when its scope matches the task.
~~~

## 退役之前的六轮分析试验

这些轮次检验直接给提示时的回答。历史报告保留了当轮的保留意见，最终决定见[退役 ADR](../../docs/adr/2026-12-14-retire-dissect.md)。

| 轮次 | 逐题答案与评语 | 当轮记录 |
| --- | --- | --- |
| 1 | [七道材料题](../Dissect01/answers.md) | [竞争解释](../Dissect01/报告.md) |
| 2 | [实名和匿名两阶段](../Dissect02/answers.md) | [黄仁勋案例](../Dissect02/报告.md) |
| 3 | [两起收购](../Dissect03/answers.md) | [反转条件](../Dissect03/报告.md) |
| 4 | [议长和爆料](../Dissect04/answers.md) | [段落消融](../Dissect04/报告.md) |
| 5 | [听证证词与检索序列](../Dissect05/answers.md) | [发现与组合](../Dissect05/报告.md) |
| 6 | [调查便签、检索和答复](../Dissect06/answers.md) | [推测后的验证](../Dissect06/报告.md) |

各轮文件夹含输入、预设及出处。第五和第六轮的检索记录保留返回位置与长度，原始资料见[听证来源](../Dissect05/sources.md)和[央行资料](../Dissect06/sources.md)。文档编号只在当轮有效。案例内容按当时给定的材料阅读，未经本次归档重新查证。
