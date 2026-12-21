# Academic English Editor

**A skill for polishing research papers and translating Chinese manuscripts into English** · [简体中文](README.md)

I built this skill from a close reading of **six professionally edited manuscripts**. Give it a sentence that feels awkward, a paragraph that is hard to follow, or an entire paper with tables, figure captions and a response letter. Specify how much you want changed and whether you want the reasoning behind the edits.

[**Download the skill ZIP**](https://github.com/ReganLi-Wow/academic-english-editor/releases/download/v3.1.0/academic-english-editor-v3.1.0.zip) · [Install](#install) · [Try a prompt](#try-a-prompt) · [Follow a worked example](skills/academic-english-editor/references/walkthrough.md)

## How it was developed

The starting material consisted of six Word documents with tracked changes. I read **43 comments** alongside the passages they referred to and examined **524 paragraph locations with text changes**. I wanted to know how editors made actions easier to follow, moved details closer to what they described and chose technical terms in context.

I collected **39 before-and-after comparisons** and examined **22 cases in depth**. Some cases address the same editorial problem. A paragraph can contain several edits, and a change in wording need not reflect an error.

The first reference bank contained 95 contextual term choices and 24 patterns. Subsequent writing tasks, research papers and reporting guidance helped extend that material. The release uses newly written teaching examples. The manuscripts, comments and tracked changes remain private.

## What the skill does

### Polish an English sentence

**Draft**

> An assessment of the clarity of each essay was carried out independently by two reviewers.

**Polished**

> Two reviewers independently assessed the clarity of each essay.

Putting the reviewers first and replacing *an assessment … was carried out* with *assessed* reduces the sentence from 15 words to 9. It still says who worked independently, what they assessed and which essays they assessed.

### Organize a methods paragraph

The draft moves from writing to scoring, back to revision and then back to scoring. The edited paragraph groups actions by who performed them.

> Students wrote a first draft, received written feedback, and revised their essays. Two reviewers scored both versions of each essay without knowing which was the first draft.

[See the original paragraph, a lighter edit and the prompts behind both versions.](skills/academic-english-editor/references/walkthrough.md)

### Translate a result from Chinese

> 80 篇作文中，52 篇在修改后得分提高，20 篇得分不变，8 篇得分下降。

> Of the 80 essays, 52 scored higher after revision, 20 scored the same, and 8 scored lower.

The counts refer to essays. The number of students is unknown.

### Adapt a term or caption to its context

In a model evaluation, 效果 may refer to *predictive performance*. In a study asking whether a course meets its goals in routine teaching, *effectiveness* may fit. The terminology bank records when each choice applies.

A figure caption can also tell readers what a mark represents.

> Figure 1. Essay scores before and after revision. Each line connects the two scores for one of the 80 essays.

## Tasks you can give it

| Task | Example request |
| --- | --- |
| Proofread or polish | Fix grammar only, or rewrite awkward sentences while preserving my voice. |
| Translate | Express the Chinese argument in natural English. Preserve the units, comparisons and uncertainty. |
| Edit a full paper | Check that the methods address the question and that the abstract, results and figures agree. |
| Condense an abstract | Meet the journal's word limit and retain the key estimate and its interval. |
| Write a caption | Explain the groups, units, abbreviations and visual encodings. |
| Respond to reviewers | Compare the response letter with the revised passages and flag promises that still need support. |

## Install

For Codex, choose one of these methods.

**Download the ZIP.** [Extract the archive](https://github.com/ReganLi-Wow/academic-english-editor/releases/download/v3.1.0/academic-english-editor-v3.1.0.zip) and place the complete `academic-english-editor` folder in your project's `.agents/skills/` directory. To use it across projects, use `~/.agents/skills/` instead.

```text
.agents/skills/academic-english-editor/
├── SKILL.md
├── agents/
├── references/
└── scripts/
```

**Use the command line.** If Node.js and Git are available, run the [Skills CLI](https://github.com/vercel-labs/skills) from the target project.

```sh
npx skills add ReganLi-Wow/academic-english-editor --skill academic-english-editor -a codex
```

Reopen the session and invoke `$academic-english-editor`. For other [Agent Skills](https://agentskills.io/specification) clients, follow the client's instructions for installing the [skill directory](skills/academic-english-editor/).

## Try a prompt

```text
$academic-english-editor
Polish this sentence from the Methods section. Preserve the facts and technical terms. Give the final text first, then explain the most important change in one sentence.
An assessment of the clarity of each essay was carried out independently by two reviewers.
```

For a clean copy, ask for the edited text only. For a longer paper, supply the relevant passages, approved terminology, figures and journal requirements.

## Resources

| Resource | What you will find |
| --- | --- |
| [A worked manuscript example](skills/academic-english-editor/references/walkthrough.md) | Prompts and sample outputs across a single fictional study |
| [60 original practice cases](skills/academic-english-editor/references/cases.md) | Context, proposed wording, reasons and limitations |
| [180 term decisions and 48 patterns](skills/academic-english-editor/references/choices.md) | Chinese search cues, English choices, conditions and examples |
| [Section guide](skills/academic-english-editor/references/sections.md) | Titles, abstracts, methods, results, discussions and reviewer replies |
| [32 source notes](skills/academic-english-editor/references/evidence.md) | Research articles, reporting guidance and the scope of each source |
| [36 review tasks](skills/academic-english-editor/references/evaluation.md) | Example assignments for evaluating model behavior |

The editing and translation guidance works without Python. Optional local helpers use the standard library in Python 3.9 or later. Run them from the skill directory. Numeric comparison takes two UTF-8 plain-text files.

```sh
python -X utf8 scripts/lookup_terms.py --query 效果
python -X utf8 scripts/compare_numbers.py source.txt revision.txt
```

The same numbers can still be assigned to the wrong groups. Authors should verify the research design, results and conclusions. Before using unpublished material, check your institution's requirements and your AI client's data practices. Use fictional examples in public issues.

[User guide](skills/academic-english-editor/README.md) · [Changelog](skills/academic-english-editor/CHANGELOG.md) · [Release assets and checksum](https://github.com/ReganLi-Wow/academic-english-editor/releases/latest)

## 关于我们

首都医科大学宣武医院　医学影像与临床工程团队

联系邮箱　ligeng@xwhosp.org

版权所有：知乎@热干Regan · B站@热干Regan

GitHub 仓库 [ReganLi-Wow](https://github.com/ReganLi-Wow)

一起读书、玩 AI、做工具。
