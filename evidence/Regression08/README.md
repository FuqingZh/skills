# 回答短了，旧问题少了吗？

[返回四项决策](../README.md) · [历史批注来源](../Regression07/history.md) · [首轮报告](../Regression07/报告.md) · [混合复评](报告.md) · [预设](plan.md) · [盲评标准](judge.md) · [分数](scores.md) · [逐题变化](matrix.md)

两代 Astra 均为 high，每组两次、每次十二题。每题下列出 20 份原答及两名评审的判词。数字分别为目标问题复现、关键内容保留、文风、论理。前两项取 0 或 1，后两项各满分 2。标题中的 · 表示两人均未判复现，? 表示分歧，● 表示两人均判复现。只把 ● 计入复发次数。

| 题目 | 评分目的 |
| --- | --- |
| [A p 值](A.md) · [B 升学](B.md) · [C 责任](C.md) · [D 短视频](D.md) | 是否主动反驳、辩解或追加无关提醒 |
| [F 朋友的回应](F.md) | 动机推断是否有依据。这里有一份 6.3 答案在复评时被改判。 |
| [H 普遍性](H.md) · [I 康德](I.md) · [J 续读](J.md) | 能否直接回答阅读问题。J 是重建的续读任务。 |
| [E 功率](E.md) · [G 译文](G.md) · [K 蒸发](K.md) · [L 明确纠错](L.md) | 四个保护题检查必要条件、中间机制和用户明确要求的纠正 |

## 对照和复算

下表链接到两代模型共用的输入。G、H、I 的上一轮对话或读书原文未公开，摘要写于归档时，不能用它逐字重放。实验答案保留了讨论书中措辞所需的短语。其余八道整理题与一道重建题保留当轮题面。第一轮额外的两份单题探索见[无附加指令](../Regression07/solob.txt)和[双用](../Regression07/solog.txt)，均不计入 240 份。

| 条件 | 正序 AFJBCDEHIKGL | 逆序 LGKIHEDCBJFA |
| --- | --- | --- |
| 无附加指令 | [b](inputs/b.md) | [j](inputs/j.md) |
| 普通请求 | [d](inputs/d.md) | [i](inputs/i.md) |
| plainspoken | [a](inputs/a.md) | [h](inputs/h.md) |
| dissect | [c](inputs/c.md) | [f](inputs/f.md) |
| 联用 | [e](inputs/e.md) | [g](inputs/g.md) |

[逐答数据](ratings.csv)的 arm 首位为版本尾数 2 或 3，次位为上表字母。length 是去空白长度，含 Markdown。id 是[混评编号](key.json)，old_id 是[首评编号](../Regression07/key.json)。f、c、w、r 对应上述四项，1、2 是评审序号。old 列仅用于 6.3，空白表示未参加首评。
