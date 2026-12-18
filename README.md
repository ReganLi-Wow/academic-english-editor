# Academic English Editor

**学术英文润色 · 中文论文英译 · 修订稿复核**　｜　[English](README.en.md)

论文润色稿把 `was` 改成了 `were`，又删掉了 `may`。这两处改动，值得一起接受吗？

我把复盘专业英文润色稿时积累的判断方法，整理成了一个 AI Skill。把原稿和修订稿一起交给它，可以逐处判断哪些修改解决了阅读问题，哪些会改变论文的结论。

**[下载 v3.0.2 安装包（ZIP）](https://github.com/ReganLi-Wow/academic-english-editor/releases/download/v3.0.2/academic-english-editor-v3.0.2.zip)**　·　[安装](#安装)　·　[试用](#试用)　·　[版本与校验](https://github.com/ReganLi-Wow/academic-english-editor/releases/tag/v3.0.2)

## 同一句话，分开看两处改动

| 教学示例 | 英文 |
| --- | --- |
| 原稿 | The two groups **was** tested on different days. This **may explain** the difference in scores. |
| 润色稿 | The two groups **were** tested on different days. This **explains** the difference in scores. |
| 建议定稿 | The two groups **were** tested on different days. This **may explain** the difference in scores. |

主语 `groups` 是复数，应该用 `were`。两组在不同日期参加测试，这一点已知。日期能否解释分数差异，现有材料只提出了一种可能，所以保留 `may`。

## 安装

选一种方式即可。常规润色和翻译只需要支持 Skill 的 AI 客户端。

### 直接下载

1. [下载并解压安装包](https://github.com/ReganLi-Wow/academic-english-editor/releases/download/v3.0.2/academic-english-editor-v3.0.2.zip)。保留完整的 `academic-english-editor` 文件夹。
2. 以 Codex 为例，将这个文件夹放进项目的 `.agents/skills/`。如需在多个项目中使用，可放进个人目录 `~/.agents/skills/`。
3. 确认 `SKILL.md` 直接位于 `academic-english-editor` 内，旁边有 `references`、`scripts` 和 `agents` 文件夹。若客户端没有识别到，请重新打开会话或重启客户端。

### 用命令安装

已装好 Node.js 和 Git 的用户，可以在目标项目中运行 [Skills CLI](https://github.com/vercel-labs/skills) 命令。它会选择 v3.0.2 的 Codex 项目安装方式。

```sh
npx skills add ReganLi-Wow/academic-english-editor@v3.0.2 --skill academic-english-editor -a codex
```

其他客户端可按其 [Agent Skills](https://agentskills.io/specification) 安装说明，使用同一个[技能目录](skills/academic-english-editor/)。调用方式以客户端为准。

## 试用

在 Codex 里复制下面这一段，就能试试开头的例子。所有例句和数据均为教学示例。

```text
$academic-english-editor 请对照两版英文。先给建议定稿，再分别说明两处修改是否值得接受。现有证据只说明两组测试日期不同，原因尚未确定。
原稿：The two groups was tested on different days. This may explain the difference in scores.
润色稿：The two groups were tested on different days. This explains the difference in scores.
```

### 中文论文英译

```text
$academic-english-editor 请译成学术英语，只给译文。两组平均得分相差 2 分，差异无统计学意义。
```

> The mean scores differed by 2 points. The difference was not statistically significant.

原文没有写哪组得分高。译文保留这个信息边界，也没有把差异无统计学意义解释成两组等效。

### 按任务控制改动幅度

- **单句润色**　`$academic-english-editor 只改语法和会造成误读的措辞。保留我的语气，直接给英文。`
- **摘要压缩**　`$academic-english-editor 将这份摘要压到 180 个英文词以内，保留主要估计值、区间和比较对象。报告词数。`
- **术语选择**　`$academic-english-editor 文中有两名评分者，也有一份多题量表。请分别说明“一致性”怎么译，列出判断依据。`
- **回复审稿人**　`$academic-english-editor 对照意见、回复草稿和实际修订，标出哪些承诺在正文里还找不到依据。`

## 包里有什么

| 内容 | 用法 |
| --- | --- |
| [60 个原创教学案例](skills/academic-english-editor/references/cases.md) | 对照原意、改法与取舍理由，学习怎样处理一句话里的多处修改 |
| [180 条术语选择与 48 条句式](skills/academic-english-editor/references/choices.md) | 结合语境选词，查看适用条件和容易混淆的表达 |
| [章节与审稿回复](skills/academic-english-editor/references/sections.md) | 分别处理标题、摘要、图表说明、正文和回复信 |
| [32 条资料说明](skills/academic-english-editor/references/evidence.md) · [36 道行为测试](skills/academic-english-editor/references/evaluation.md) | 追溯规则依据，复核输出是否忠实于原稿 |

### 可选的本地工具

进入 `academic-english-editor` 技能目录。以下脚本使用 Python 3.9 或更新版本的标准库。数字对照需要自行准备两份 UTF-8 纯文本。

```sh
python -X utf8 scripts/lookup_terms.py --query 一致性
python -X utf8 scripts/compare_numbers.py source.txt revision.txt
python -B -X utf8 scripts/check_resources.py
```

假设原稿写 A 组 40%、B 组 50%，修订稿把两组数值对调。两边仍然都有 40% 和 50%，脚本就可能没有提示。请把每个数字连同组别、时间和单位一起复核。资源检查的结果只说明文件和脚本通过了相应检查。

**处理未发表稿件前**，请先确认所用客户端的数据处理方式和所在机构的要求。示例可以直接试用。反馈问题时，请用虚构数据复现，避免将未发表内容放入公开 Issue。

[查看 SKILL.md](skills/academic-english-editor/SKILL.md)　·　[完整使用指南](skills/academic-english-editor/README.md)　·　[更新记录](skills/academic-english-editor/CHANGELOG.md)　·　[校验文件](https://github.com/ReganLi-Wow/academic-english-editor/releases/download/v3.0.2/academic-english-editor-v3.0.2.zip.sha256)

## 关于我们

首都医科大学宣武医院　医学影像与临床工程团队

联系邮箱　ligeng@xwhosp.org

版权所有：知乎@热干Regan · B站@热干Regan

GitHub 仓库 [ReganLi-Wow](https://github.com/ReganLi-Wow)

一起读书、玩 AI、做工具。
