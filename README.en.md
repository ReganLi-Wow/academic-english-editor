# Academic English Editor

**Academic editing · Chinese-to-English translation · Manuscript revision review**　|　[简体中文](README.md)

A copyeditor corrected *was* to *were* and deleted *may* in the same passage. Which edits should you accept?

Academic English Editor turns lessons from reviewing professional edits into an AI skill. Give it a passage to translate or polish, or supply both versions to see which changes help a reader and which could alter your claim.

**[Download v3.0.2 (ZIP)](https://github.com/ReganLi-Wow/academic-english-editor/releases/download/v3.0.2/academic-english-editor-v3.0.2.zip)** · [Install](#install) · [Try it](#try-it) · [Release notes](https://github.com/ReganLi-Wow/academic-english-editor/releases/tag/v3.0.2)

## One passage, two decisions

| Teaching example | Text |
| --- | --- |
| Draft | The two groups **was** tested on different days. This **may explain** the difference in scores. |
| Proposed edit | The two groups **were** tested on different days. This **explains** the difference in scores. |
| Suggested revision | The two groups **were** tested on different days. This **may explain** the difference in scores. |

The plural subject requires *were*. The test dates are known. Their role in the score difference is still a hypothesis, so keep *may*.

## Install

Choose one method. Ordinary editing requires a compatible AI client. The optional command-line helpers run separately.

1. [Download the skill ZIP](https://github.com/ReganLi-Wow/academic-english-editor/releases/download/v3.0.2/academic-english-editor-v3.0.2.zip) and extract it. Keep the entire `academic-english-editor` directory.
2. For Codex, place the directory in `.agents/skills/` in your project or in `~/.agents/skills/` for personal use.
3. Check that `academic-english-editor/SKILL.md` sits alongside `references/`, `scripts/` and `agents/`. Reopen the session or restart the client if needed.

With Node.js and Git installed, you can also use the [Skills CLI](https://github.com/vercel-labs/skills) from the target project to select this version for Codex.

```sh
npx skills add ReganLi-Wow/academic-english-editor@v3.0.2 --skill academic-english-editor -a codex
```

For other [Agent Skills](https://agentskills.io/specification) clients, follow their instructions for installing and invoking the [skill directory](skills/academic-english-editor/).

## Try it

Paste this example into Codex.

```text
$academic-english-editor Compare these two versions. Give the final wording first. Explain the two changes separately. The test dates are known, but the reason for the score difference is uncertain.
Draft — The two groups was tested on different days. This may explain the difference in scores.
Edit — The two groups were tested on different days. This explains the difference in scores.
```

For translation, specify how much explanation you want.

```text
$academic-english-editor Translate into academic English. Return the translation only.
两组平均得分相差 2 分，差异无统计学意义。
```

> The mean scores differed by 2 points. The difference was not statistically significant.

The source leaves the direction open. Reporting a nonsignificant difference does not establish equivalence.

### More ways to use the skill

- **Light editing** — `$academic-english-editor Correct grammar and ambiguity. Preserve my voice. Return only the edited passage.`
- **Word limit** — `$academic-english-editor Cut this abstract to 180 words. Keep the main estimate, interval and comparator. Give the final word count.`
- **Terminology** — `$academic-english-editor Explain how to translate 一致性 for two raters and for items within a scale. State the condition for each term.`
- **Peer review** — `$academic-english-editor Compare the reviewer comment, draft response and revised passage. Flag any promised change you cannot find.`

## Contents

| Resource | When to use it |
| --- | --- |
| [60 original practice cases](skills/academic-english-editor/references/cases.md) | Accept, adapt or decline proposed edits |
| [180 term decisions and 48 patterns](skills/academic-english-editor/references/choices.md) | Choose words and sentence structures in context |
| [Section guide](skills/academic-english-editor/references/sections.md) | Revise titles, abstracts, captions and replies to reviewers |
| [32 source notes](skills/academic-english-editor/references/evidence.md) · [36 review tasks](skills/academic-english-editor/references/evaluation.md) | Inspect the basis of a recommendation and evaluate model output |

### Optional local helpers

Run these from the installed skill directory with Python 3.9+ and the standard library. For comparison, supply two UTF-8 plain-text files.

```sh
python -X utf8 scripts/lookup_terms.py --query agreement
python -X utf8 scripts/compare_numbers.py source.txt revision.txt
python -B -X utf8 scripts/check_resources.py
```

If a revision assigns 40% to group B and 50% to group A instead of the reverse, the same numbers still appear. The comparison can report a clean match. Check the group, time and unit behind each value yourself. Resource checks cover file integrity and script behavior only.

**Before using unpublished text**, review your AI client's data practices and your institution's requirements. Use fictional examples in public issues. All illustrative passages and figures in this release were written for teaching.

[Skill instructions](skills/academic-english-editor/SKILL.md) · [User guide](skills/academic-english-editor/README.md) · [Changelog](skills/academic-english-editor/CHANGELOG.md) · [SHA-256 checksum](https://github.com/ReganLi-Wow/academic-english-editor/releases/download/v3.0.2/academic-english-editor-v3.0.2.zip.sha256)

## 关于我们

首都医科大学宣武医院　医学影像与临床工程团队

联系邮箱　ligeng@xwhosp.org

版权所有：知乎@热干Regan · B站@热干Regan

GitHub 仓库 [ReganLi-Wow](https://github.com/ReganLi-Wow)

一起读书、玩 AI、做工具。
