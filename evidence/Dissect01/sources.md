# 题目来源与核对

[完整题面](cases.json)与[评分点](criteria.json)在答题前写定。问题为本次设计，原始事件、数字和论证取自下列材料。题中的会议讨论、拟写标题、招生政策、维护者和团队提案是测试用设问。除 M 题外，公开事件有意省去部分名称，减少凭记忆答题。

- M 取自 [METR 两期实验更新](https://metr.org/blog/2026-02-24-uplift-update/)，保留两期分组、区间、报名和报任务顺序。检查是否把全体与回归者混为一谈，能否解释为何预期收益不保证实际收益。
- C 取自 [Cloudflare 2025 年 11 月事故复盘](https://blog.cloudflare.com/18-november-2025-outage/)，抽取权限、配置生成、症状和干预，省去调查结论。原报告确认故障文件特征数超过 200，题面不能由正常数约 60 推算出实际条目数。原文正文和时间表中部分时间略有不同，题面采用约数。
- B 取自 [R 的 UCBAdmissions 数据](https://stat.ethz.ch/CRAN/web/packages/vcdinteractive/vignettes/ucb-admissions.html)。六系男子 1198/2691，女子 557/1835。把各系女录取率按各系男申请数加权得到 51.62%。这是一种固定系内录取率的标准化。
- T 仅给 [Charter 9 月 1 日声明](https://corporate.charter.com/newsroom/charter-communications-provides-update-on-negotiations-with-the-walt-disney-company)中的信息。另留[双方 9 月 11 日协议](https://corporate.charter.com/newsroom/the-walt-disney-company-and-charter-communications-announce-transformative-agreement-2023)作事后核对，未写入答题或评分材料。结果为精选频道、分档纳入流媒体、保留套餐灵活性并向纯宽带客户销售。只能核对预测与公开结局是否相符，无法排除模型先前见过此案，也不能从结局倒推双方当时的底线。
- E 依据 [skills 文章编辑试验记录](https://github.com/FuqingZh/skills/blob/v4.1.0/docs/adr/2026-12-13-article-editing-and-task-baselines.md)，只给几轮观察，去掉原决定。
- W 取自 skills 74f8fb7 的 [Markdown 校验器](https://github.com/FuqingZh/skills/blob/v4.1.0/scripts/validate_markdown_links.py)和 [技能校验器](https://github.com/FuqingZh/skills/blob/v4.1.0/scripts/validate_skills.py)。本轮在 Windows 重跑三个失败用例。上一轮已在父提交上复现。
- A 取自 Memex 的 closeout 文章（本地） 的 8e9ae8c 版本，略去引言、脚注和最后一段。专门检查是否擅自添加批评或查证要求。
