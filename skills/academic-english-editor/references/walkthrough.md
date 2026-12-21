# One study, from a first draft to a response letter

这组示例用同一项虚构研究，展示如何把英文润色、中文英译、摘要压缩和图表说明连起来。可以复制任一段提示词试用。输出措辞可以不同，请检查信息是否完整。

All facts and passages below are fictional teaching material. This walkthrough supplements the [60 practice cases](cases.md). The prompts are examples for the reader to try.

## Study notes · 已知事实

- Students submitted 80 essays. The writer count is unspecified. Each essay has a first draft and a revised version.
- Students received written feedback before revising their work. Two reviewers independently assessed clarity. They did not know which version they were reading.
- The analysis reports one clarity score for each version of each essay. The method of combining the reviewers’ assessments is unspecified.
- After revision, the clarity score was higher for 52 essays, unchanged for 20 and lower for 8. The only comparison is between the two versions of each essay.
- In the proposed figure, each line links the scores for the same essay. The first draft appears on the left.

## 1. Polish a sentence · 句子润色

```text
$academic-english-editor
请润色这句方法部分的英文。把评阅人放在句首，先给定稿，再简要解释。
An assessment of the clarity of each essay was carried out independently by two reviewers.
```

> Two reviewers independently assessed the clarity of each essay.

The draft hides the action in *an assessment … was carried out*. The verb *assessed* makes the action direct. The sentence goes from 15 words to 9 under a whitespace count. Both the number of reviewers and their independence survive the edit.

如果上文一直在讲作文的清晰度，下一句可以继续以它为主语。

> The clarity of each essay was assessed independently by two reviewers.

Choose the subject that connects the sentence to its neighbors. Shortness is useful only when it helps the reader.

## 2. Reorder a methods paragraph · 方法段落

```text
$academic-english-editor
请调整这段英文。先给一版只调整句序的，再给一版可以合并句子的。不要补充评分细节。
Students wrote a first draft. Two reviewers scored both versions of each essay. Students revised their drafts after receiving written feedback. The reviewers did not know which version they were reading.
```

**Light edit**

> Students wrote a first draft. Students revised their drafts after receiving written feedback. Two reviewers scored both versions of each essay. The reviewers did not know which version they were reading.

**Combined version**

> Students wrote a first draft, received written feedback, and revised their essays. Two reviewers scored both versions of each essay without knowing which was the first draft.

The first sentence follows the student from drafting through revision. The second keeps the scoring procedure and the reviewers’ knowledge together. No assignment mechanism, scoring formula or new study design has been introduced.

## 3. Translate a result · 中文结果英译

```text
$academic-english-editor
把这句话译成英文结果段，只给译文。上文已经说明评分对象是作文的清晰度。
80 篇作文中，52 篇在修改后得分提高，20 篇得分不变，8 篇得分下降。
```

> Of the 80 essays, 52 scored higher after revision, 20 scored the same, and 8 scored lower.

**Author check.** The counts sum to 80. Each essay contributes once. Nothing establishes a one-to-one relationship between essays and students. If the Chinese source specified the initial score or an effect size, that quantity would need to be preserved too.

## 4. Compress an abstract · 压缩摘要

```text
$academic-english-editor
用上面的研究事实写一段不超过 55 个英文词的摘要。说明目的、评分过程和结果。保留 80、52、20 和 8，不推断因果。附上按空格统计的词数。
```

> We compared clarity scores for 80 essays before and after revision. Students received written feedback before revising their drafts. Two reviewers independently scored both versions without knowing which was the first draft. Scores rose for 52 essays, remained unchanged for 20, and fell for 8.

**Word count** — 45 words, counting whitespace-separated tokens and excluding this note.

The passage reports observed score changes. These observations alone cannot determine the effect of feedback. To meet a different word limit, specify whether the title and headings count.

## 5. Prepare a title and figure legend · 标题与图注

**Possible title**

> Clarity Scores for First and Revised Drafts of 80 Essays

**Figure request**

```text
$academic-english-editor
请写一则能独立阅读的英文图注。图 1 展示了 80 篇作文修改前后的得分。每条线连接同一篇作文的两次得分。左侧为初稿，右侧为修订稿。评分指标是清晰度。
```

> Figure 1. Clarity scores for 80 essays before and after revision. Each line connects the scores for the first draft (left) and the revised version (right) of the same essay.

The unit in the caption follows the unit in the results. The legend specifies the direction of the comparison and what a line represents.

## 6. Choose a term · 按语境选词

A question about whether reviewers give similar scores concerns **agreement between reviewers**. A separate question about whether items on a scale are related concerns **internal consistency**. The study notes establish that reviewers worked independently. They provide no numerical estimate of agreement.

| Chinese cue | Use in English | What must be known |
| --- | --- | --- |
| 独立评分 | independently scored | Each reviewer worked independently. |
| 评分者间一致性 | interrater agreement | The inquiry concerns similarity of ratings across reviewers. |
| 量表内部一致性 | internal consistency | The inquiry concerns relationships among items in a scale. |

See the [terminology guide](choices.md) for conditions and contrasting uses. A model's predictive performance and a program's effectiveness supply another example of context-dependent choices for 效果.

## 7. Respond to a reviewer · 回复审稿人

**Comment**

> Please clarify whether the 80 observations refer to essays or to students.

**Evidence for the reply**

Assume the authors have inserted the following line in Methods and checked the revised text.

> The unit of analysis was the essay. We compared the first draft and revised version of each of the 80 essays.

**Response**

> Thank you for raising this point. We have clarified in the Methods that each observation represents one essay and that we compared the two versions of each essay.

If the change is still planned, describe it as planned. If the reviewer asks how the two ratings were combined, the available notes cannot answer that question. Ask the author for the actual procedure before drafting the claim.

## 8. Check the whole paper · 全文复核

Compare the same facts across sections. For this exercise, the checklist is short.

| Item | Where to look | Expected reading |
| --- | --- | --- |
| Unit and count | Methods, Results, abstract, legend | 80 essays, each observed twice |
| Outcome | Methods, Results, legend | Clarity score |
| Direction | Results, abstract, figure | 52 higher, 20 unchanged, 8 lower after revision |
| Missing information | Methods and reviewer reply | No invented writer count or method of combining scores |
| Interpretation | Title, abstract, discussion | Observed changes after revision, with causal attribution left open |

Read the [section guide](sections.md) when adapting this workflow to another manuscript. For one sentence, use only the part the author requests.
