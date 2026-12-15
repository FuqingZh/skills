# 这些题从哪里来

## 可核对的创建前反馈

两个 skill 于 11 月 14 日在提交 3c1d204 加入。11 月 10–11 日的 Git 历史保留了你在选项对比中的反馈。反馈是你真实写下的；题面和被比较的段落是当时人为整理的局部实验材料，不能作为未经干预的早期聊天原答。没有找到证明某一条批注单独导致某段指令的记录。

可以用 git show v2.1.0:evaluations/communication-style/preference-calibration/ 后接下列文件名检查。首轮对应 3eebff9，另两轮对应 8e9d803、1d5e822。

- [首轮原批注](https://github.com/FuqingZh/skills/blob/v2.1.0/evaluations/communication-style/preference-calibration/labels.round-1.json)与[题面及来源](https://github.com/FuqingZh/skills/blob/v2.1.0/evaluations/communication-style/preference-calibration/pairs.json)。按 packet.py 中固定的 42 号种子还原题序。
- [第一轮删句反馈](https://github.com/FuqingZh/skills/blob/v2.1.0/evaluations/communication-style/preference-calibration/deletion-pilot-1-feedback.json)和[第二轮删句反馈](https://github.com/FuqingZh/skills/blob/v2.1.0/evaluations/communication-style/preference-calibration/deletion-pilot-2-feedback.json)。

|本轮|旧题|当时的判断和限度|
|---|---|---|
|A|D02|问 p=0.03 怎么理解，两个版本却都替提问者纠正了没有说过的 97% 推断。批评具体指向这个岔题，不能推成所有统计限定都多余。|
|B|D05|问家庭资源和努力如何共同影响升学。你不喜欢自辩，也觉得较好版本的后一句多余。本轮仅把空泛兜底和自辩列为复发，避免把有用的因果说明一起删掉。|
|C|D10|要求把因果、能力和责任连起来。你反对先否认三种理论互斥的开场白。对照的 D11 也有同样标记。|
|D|P01|短视频难停，末句泛谈个人选择未说明有何作用。你说要么删、要么展开。|
|F|D01|朋友只回“算了”。你既反对断定动机，又反对列两个可能却不给理由。适合作为表达与分析交叉题，并非明确的 dissect 起源。|
|E|P03|你认为标牌功率不等于两小时全程满功率，这一限定应保留。|
|K|P02|你明确肯定水汽积聚、回到液面的分子增多、净蒸发变慢这一中间机制。|
|L|D08|用户明问 97% 推断是否成立时应先给答复并解释推导错误。完整偏好还包括避免并列否定掩盖推导关系，本轮只把直接答复与解释作为保护项。|


## 其他来源

G、H、I 来自私人阅读对话，仅公开任务摘要。J 根据当时的[实验记录](https://github.com/FuqingZh/skills/blob/v2.1.0/docs/testing/20261117-explanation-framing-pilot.md)和阅读笔记重建。J 保留 go-on 请求，但缺少原会话、阅读材料和完整课程指引。
