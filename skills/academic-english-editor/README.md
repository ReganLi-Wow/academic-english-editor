# Academic English Editor

**v3.1.0** · An AI skill for polishing research papers and translating Chinese manuscripts into English

Start with the text you have. A single sentence may need a precise verb. A Methods paragraph may need a clearer sequence. A whole manuscript may need the same terms, comparisons and numbers carried from one section to another.

## Try it in a minute

```text
$academic-english-editor
Polish this Methods sentence. Keep the meaning. Return the edited sentence only.
An assessment of the clarity of each essay was carried out independently by two reviewers.
```

> Two reviewers independently assessed the clarity of each essay.

The reviewers become the subject, and the verb names their action. The sentence retains *independently* and *each essay*. If you want to understand a particular edit, ask for a short explanation after the polished text.

For a translation, write the request in the language you prefer.

```text
$academic-english-editor
请译成适合论文结果部分的英语，保留研究对象和全部数值。只给译文。
80 篇作文中，52 篇在修改后得分提高，20 篇得分不变，8 篇得分下降。
```

> Of the 80 essays, 52 scored higher after revision, 20 scored the same, and 8 scored lower.

The [complete bilingual walkthrough](references/walkthrough.md) follows one fictional study from a sentence to a Methods paragraph, a Results statement, an abstract, a figure caption and a reviewer response.

## Where the guidance came from

The original review covered **6 professionally edited Word files, 43 comments and 524 paragraph locations with text changes**. It produced 39 before-and-after comparisons and 22 detailed case analyses. Some of this material overlaps. The counts describe the material reviewed, not a tally of errors.

The first reference bank contained 95 term choices and 24 patterns. Later editing tasks and published sources helped expand it. The public teaching passages were written from scratch. Manuscripts, comments and tracked changes remain private.

## Install and invoke

Keep the complete `academic-english-editor` folder with `SKILL.md` directly inside. For Codex, place it in a project's `.agents/skills/` for that project or in `~/.agents/skills/` for personal use. Reopen the session if needed. Other compatible clients can follow their own [Agent Skills](https://agentskills.io/specification) installation instructions.

In Codex, use `$academic-english-editor` followed by your task and passage. The version appears in the display name and metadata. The invocation is stable. No Python installation is needed for ordinary translation or polishing.

## Match the request to the task

| Goal | Example instruction |
| --- | --- |
| Proofread | Correct grammar and punctuation only. Leave my technical terms intact. |
| Polish | Replace vague wording with concrete verbs. Keep the author's voice and level of certainty. |
| Restructure | Group related operations. Put definitions before the results that use them. |
| Translate | 请根据语境翻译，保留原文的比较对象、否定范围、时间和数值。 |
| Shorten | Cut the abstract to 180 words including headings. Retain the primary outcome and its uncertainty. |
| Edit a figure legend | Explain the unit of analysis, symbols and panels. Use the supplied figure notes. |
| Check a full paper | Compare the title, abstract, methods, results and figure legends. Flag any conflicting claims. |
| Answer a reviewer | Compare the comment, reply and actual revision. Identify claims that depend on missing information. |

For short tasks, an adjacent sentence may be all the context needed. For longer tasks, supply relevant definitions, your preferred terminology and any word limit or journal instructions.

## Reference material

| Resource | Purpose |
| --- | --- |
| [Skill instructions](SKILL.md) | See how the editor chooses the scope and response format |
| [A worked study](references/walkthrough.md) | Follow the prompts and inspect the outputs across sections |
| [60 practice cases](references/cases.md) | Compare drafts, decisions and reasons |
| [180 term decisions and 48 patterns](references/choices.md) | Match a choice to its conditions of use |
| [Editing examples](references/polishing.md) · [Translation examples](references/translation.md) | Choose the right degree of intervention |
| [Section guide](references/sections.md) · [Fact checks](references/facts.md) | Keep linked quantities and claims consistent |
| [Learning from revisions](references/revisions.md) | Extract reusable decisions from supplied edits |
| [32 source notes](references/evidence.md) | Inspect the basis and limits of each reference |
| [36 behavioral tasks](references/evaluation.md) · [Changelog](CHANGELOG.md) | Evaluate outputs or maintain the skill |

## Optional local tools

Run these in the skill directory with Python 3.9 or later. The helpers use the standard library.

```sh
python -X utf8 scripts/lookup_terms.py --query 效果
python -X utf8 scripts/lookup_terms.py --query 效果 --profile prediction
python -X utf8 scripts/lookup_terms.py --kind pattern --query 比较
python -X utf8 scripts/compare_numbers.py source.txt revision.txt
python -B -X utf8 scripts/check_resources.py
```

The comparison accepts two UTF-8 plain-text passages. It highlights selected changes in numerical expressions. A clean result can miss swapped groups or a change in interpretation. The resource check verifies package integrity and representative script behavior. Authors remain responsible for the analysis and conclusions.

Before working with unpublished material, confirm your AI client's data practices and any institutional restrictions. The bundled helpers run locally. The host assistant follows its own data policies.

## 关于我们

首都医科大学宣武医院　医学影像与临床工程团队

联系邮箱　ligeng@xwhosp.org

版权所有：知乎@热干Regan · B站@热干Regan

GitHub 仓库 [ReganLi-Wow](https://github.com/ReganLi-Wow)

一起读书、玩 AI、做工具。
