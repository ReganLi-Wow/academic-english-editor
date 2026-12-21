# Academic English Editor

**一款用于英文论文润色和中文论文英译的 AI Skill**　·　[English](README.en.md)

我把 **6 份专业英文润色稿** 里的编辑经验整理成了这个 Skill。你可以让它润色一句英文、把中文稿译成学术英语，也可以交给它一段方法、一篇摘要或整篇论文，连同术语、图表和审稿回复一起处理。

[**下载完整 Skill（ZIP）**](https://github.com/ReganLi-Wow/academic-english-editor/releases/download/v3.1.0/academic-english-editor-v3.1.0.zip)　·　[安装方法](#安装方法)　·　[试用示例](#试用示例)　·　[完整演示](skills/academic-english-editor/references/walkthrough.md)

## 它是怎么做出来的

最初的材料是 6 份带修订记录的 Word 文件。整理时，我把批注和对应的正文放在一起看，追踪编辑怎样把句子写短、怎样安排一段话的顺序，以及同一个中文词在不同语境下为什么要换一种译法。

| 整理过程 | 实际内容 |
| --- | --- |
| 逐份阅读 | 6 份专业润色稿，43 条批注，524 个有文字变化的段落位置 |
| 对照分析 | 整理出 39 组修订前后对照，对 22 个典型案例做了深入分析 |
| 提炼方法 | 最初形成 95 条带语境的术语选择和 24 条句式，随后结合新的写作任务、论文和写作规范继续扩充 |

524 统计的是文字发生变化的位置。一个段落中可能有多处修改，也可能只是调整了语序。对照与深析会涉及同一个问题，两项数量不宜相加。

公开版保留了从中提炼的方法。下文和安装包里的例句均为教学重新编写，原稿、批注和原始修订记录均未收录。

## 试用示例

用一项虚构的作文研究，看看它怎样处理论文里的不同部分。下列英文是示例写法，实际输出会随上下文和所用模型变化。

### 1. 英文润色，先把动作写清楚

**原句**

> An assessment of the clarity of each essay was carried out independently by two reviewers.

**润色后**

> Two reviewers independently assessed the clarity of each essay.

原句用了 15 个词。把 `An assessment … was carried out` 改成一个动词 `assessed`，再把评阅人放回主语位置，9 个词就说清楚了。两名评阅人、独立评阅、每篇作文和评价内容都保留了下来。

### 2. 方法段落，按研究过程组织信息

原稿先写学生交初稿，接着跳到评分，又回头解释学生什么时候修改。把写作和评分各放进一句，读者就能顺着过程读下去。

> Students wrote a first draft, received written feedback, and revised their essays. Two reviewers scored both versions of each essay without knowing which was the first draft.

[查看完整原段、两种改写和具体提示词](skills/academic-english-editor/references/walkthrough.md)

### 3. 中文论文英译，保留每个数字对应的对象

> 80 篇作文中，52 篇在修改后得分提高，20 篇得分不变，8 篇得分下降。

> Of the 80 essays, 52 scored higher after revision, 20 scored the same, and 8 scored lower.

这里统计的是作文篇数。把 `essays` 换成 `students`，读者会以为研究记录了 80 名学生的情况。

### 4. 术语和图注，按用途选词

写“模型的预测效果”时，可以用 `predictive performance`。写“课程在日常教学中的实施效果”时，如果评价的是课程在真实使用条件下能否达到预期目标，可以用 `effectiveness`。术语表里给出了适用条件、常见误用和例句。

给它图中元素的含义，还可以生成能独立阅读的图注。

> Figure 1. Essay scores before and after revision. Each line connects the two scores for one of the 80 essays.

## 可以交给它哪些工作

| 任务 | 可以直接提出的要求 |
| --- | --- |
| 英文校对与润色 | 只改语法，或在保留原意和语气的前提下改写生硬句子 |
| 中文论文英译 | 按英文表达习惯重组信息，保留对象、时间、比较方向、数值和限定条件 |
| 段落与全文 | 调整方法和结果的叙述顺序，核对摘要、正文和图表是否一致 |
| 摘要与题目 | 按目标期刊要求压缩字数，保留主要发现及其不确定性 |
| 图注与表注 | 交代分组、单位、图例和缩写，让读者能看懂图表 |
| 审稿回复与修订复核 | 对照审稿意见和正文，核查回复里提到的修改是否已经落实 |

## 安装方法

以 Codex 为例，以下两种方式任选一种。

**下载 ZIP。** [下载并解压安装包](https://github.com/ReganLi-Wow/academic-english-editor/releases/download/v3.1.0/academic-english-editor-v3.1.0.zip)，将完整的 `academic-english-editor` 文件夹放到项目的 `.agents/skills/` 目录。如需跨项目使用，可放在个人目录 `~/.agents/skills/`。安装好以后，目录结构如下。

```text
.agents/skills/academic-english-editor/
├── SKILL.md
├── agents/
├── references/
└── scripts/
```

**使用命令行。** 已安装 Node.js 和 Git 的用户，可以在项目中运行 [Skills CLI](https://github.com/vercel-labs/skills)。

```sh
npx skills add ReganLi-Wow/academic-english-editor --skill academic-english-editor -a codex
```

重新打开会话后，在 Codex 输入 `$academic-english-editor`，接上任务和原文。其他支持 [Agent Skills](https://agentskills.io/specification) 的客户端可按各自的安装方式使用[完整技能目录](skills/academic-english-editor/)。

## 复制这段就能试

```text
$academic-english-editor
请润色下面这句论文方法部分的英文。保留原意和专业术语，先给定稿，再用一句中文解释最重要的修改。
An assessment of the clarity of each essay was carried out independently by two reviewers.
```

如果只想拿到英文，可以直接说“只给润色后的英文”。处理整篇论文时，建议附上已定稿的术语、目标期刊的要求和相关图表。

## 公开版包含什么

| 资源 | 内容 |
| --- | --- |
| [贯穿一篇小型研究的完整演示](skills/academic-english-editor/references/walkthrough.md) | 从原句、段落到摘要、图注、术语和回复信 |
| [60 个新编教学案例](skills/academic-english-editor/references/cases.md) | 原句、背景、改写、理由及适用边界 |
| [180 条术语选择和 48 条句式](skills/academic-english-editor/references/choices.md) | 语境、适用条件、易混表达与例句 |
| [论文章节写作指南](skills/academic-english-editor/references/sections.md) | 标题、摘要、方法、结果、讨论和审稿回复 |
| [32 条文献与资料说明](skills/academic-english-editor/references/evidence.md) | 具体方法、写作规范、适用范围和阅读说明 |
| [36 道行为测试题](skills/academic-english-editor/references/evaluation.md) | 供使用者和维护者检查模型输出 |

普通润色和翻译无需安装 Python。可选的本地工具用 Python 3.9 及以上版本的标准库即可运行。在技能目录内可以检索术语，或比较两份 UTF-8 纯文本中的数字表达。

```sh
python -X utf8 scripts/lookup_terms.py --query 效果
python -X utf8 scripts/compare_numbers.py source.txt revision.txt
```

数字相同也可能对应了错误的组别。涉及研究设计、数据和结论的内容仍需作者确认。处理未发表材料前，请先了解所用 AI 客户端的数据处理方式及所在机构的要求。公开反馈请使用虚构示例。

[查看使用指南](skills/academic-english-editor/README.md)　·　[版本记录](skills/academic-english-editor/CHANGELOG.md)　·　[下载与校验](https://github.com/ReganLi-Wow/academic-english-editor/releases/latest)

## 关于我们

首都医科大学宣武医院　医学影像与临床工程团队

联系邮箱　ligeng@xwhosp.org

版权所有：知乎@热干Regan · B站@热干Regan

GitHub 仓库 [ReganLi-Wow](https://github.com/ReganLi-Wow)

一起读书、玩 AI、做工具。
