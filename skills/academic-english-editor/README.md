# Academic English Editor

**v3.0.2** · English editing and Chinese-to-English translation for research writing

A skilled editor should be able to explain what a reader might misunderstand. This skill uses that question to decide which sentences to revise, which to leave alone and which need a factual check.

It helps with a sentence, a full manuscript, a figure legend, an abstract under a word limit or a response to reviewers. It can also compare editorial suggestions, keep the useful part of a mixed change and explain why another part would alter the evidence.

## A short example

**Input**

> 两组的平均得分相差 2 分，差异无统计学意义。请只给出英文译文。

**Output**

> The mean scores differed by 2 points. The difference was not statistically significant.

The direction is unspecified. The translation leaves it open and preserves the result of the test. It makes no claim of equivalence.

**Review request**

> An editor changed “The delay may reflect limited seating” to “Limited seating caused the delay.” Should I accept the change?

**Response**

> Keep “The delay may reflect limited seating.” The proposed edit turns a possible explanation into an established cause. If the study identified the cause, cite that evidence before strengthening the sentence.

## Install and invoke

Keep the folder named `academic-english-editor`, with `SKILL.md` directly inside. To install in Codex, place the whole folder in `$HOME/.agents/skills/` for personal use or in a project's `.agents/skills/` for that project. Use one copy in the intended scope. If your client uses another skill directory, follow its instructions. See the [Codex skills guide](https://developers.openai.com/codex/skills/) and the [Agent Skills specification](https://agentskills.io/specification).

Invoke it as `$academic-english-editor`. The version appears in the display name and metadata. The invocation stays stable between versions. No external service, API key or Python package is required by the bundled helpers. The host assistant's own access and data policies still apply.

## Prompts to try

- `$academic-english-editor Polish the following paragraph. Keep my voice and return only the edited text.`
- `$academic-english-editor 把下面这段译成学术英语，按原文保留分母、比较对象和不确定性。只在有实质疑点时用中文提问。`
- `$academic-english-editor Shorten this abstract to 160 words, including headings. Keep the primary estimate and its interval. Give the final count.`
- `$academic-english-editor Compare the draft and proposed edit. Show the final sentence first, then explain only edits that affect the claim.`
- `$academic-english-editor 请从这组修订里整理可复用的术语表，列出适用条件、易混概念、例句和证据。`

Supply the passage and relevant definitions. For a local edit, a neighboring sentence or a table note may suffice. Specify the target journal, English variety or word limit only if it matters. A current author decision takes precedence over an older suggestion.

## Resources

| Need | Open |
| --- | --- |
| See the editing instructions | [SKILL.md](SKILL.md) |
| Choose the right depth of revision | [Editing examples](references/polishing.md) |
| Understand why a revision helps or fails | [60 practice cases](references/cases.md) |
| Look up Chinese cues and conditional English choices | [180 term decisions and 48 patterns](references/choices.md) |
| Translate longer passages | [Chinese-to-English examples](references/translation.md) |
| Work on a particular section or a reviewer reply | [Section guide](references/sections.md) |
| Check quantities, uncertainty or a change across sections | [Fact checks](references/facts.md) |
| Learn from edited drafts | [Revision guide](references/revisions.md) |
| Inspect the reading scope and limits | [32 source notes](references/evidence.md) |
| Test or update the skill | [Behavioral checks](references/evaluation.md) · [Changes](CHANGELOG.md) |

The core decisions were distilled from a comparison of professionally edited manuscripts. Examples are fictional and newly written. The Chinese terms serve as search cues. The source papers support specific distinctions and do not supply a universal style. The skill cannot certify scientific validity or guarantee publication.

## Optional local tools

Run the following commands from this folder with Python 3.9 or later. They use only the standard library. Reading the Markdown files is sufficient for normal use.

```sh
python -X utf8 scripts/lookup_terms.py --query 一致性
python -X utf8 scripts/lookup_terms.py --query CI
python -X utf8 scripts/lookup_terms.py --query 效果 --profile prediction
python -X utf8 scripts/lookup_terms.py --kind pattern --query 比较 --limit 3
python -X utf8 scripts/lookup_terms.py --kind all --query C20 --json
python -X utf8 scripts/compare_numbers.py source.txt revision.txt --json
python -B -X utf8 scripts/check_resources.py
```

Lookup supports `term`, `pattern` and `all`. The default is `term`. Omit the profile to see competing senses first. Available profiles are `general`, `methods`, `prediction`, `statistics`, `quantities`, `evidence`, `writing` and `reporting`. A profile limits results to that task. A match is a candidate, never an automatic substitution.

For numeric comparison, replace the two example paths with your own UTF-8 plain-text excerpts. The helper reads only those inputs and reports token differences and candidate lines without reproducing the passage. It compares occurrences irrespective of order. The tokens themselves can be sensitive. Keep the output private when appropriate.

The helper recognizes ordinary decimal numbers, some adjacent labels, inequalities, signs, percentages and selected time units. It preserves displayed decimal precision. Formatting differences can trigger alerts, especially dates, spaced hyphens, decimal commas, ranges and formulas. Swapped groups, omitted qualifications, number words, unsupported units and changes of interpretation can escape detection. Always compare the meaning. Exit status 0 indicates that the comparison ran, even if it found differences.

The resource check verifies files, version metadata, internal references and representative tool behavior. It also flags new numeric literals and display numbers in the practice decisions and verifies the calculated percentages in C46. It cannot establish whether an edit assigns every value to the right group. The [manual cases](references/evaluation.md) are separate.

---

## 关于我们

首都医科大学宣武医院　医学影像与临床工程团队

联系邮箱　ligeng@xwhosp.org

版权所有：知乎@热干Regan · B站@热干Regan

GitHub 仓库 [ReganLi-Wow](https://github.com/ReganLi-Wow)

一起读书、玩 AI、做工具。
