# Translating Chinese research prose into English

Read the relevant example when a literal sentence would force the reader to reconstruct the relationships. These Chinese prompts and English responses are invented teaching material. They illustrate choices, with room for other faithful versions.

## A practical sequence

1. Locate the main assertion, who owns it and the noun being measured. In Chinese a topic can remain implicit across several clauses. In English a new subject can suggest a new actor or a new unit.
2. Find the logical relation before choosing a connector. An additional fact, a contrast, a purpose, a reason and a consequence need different grammar. It is often enough to repeat the measured noun.
3. Keep the nearest necessary restrictions attached to the claim. Check whether 仅, 均, 未, 可能, 分别, 其中, 截至 and 相较于 have a specific scope. Preserve exceptions and negative findings.
4. Draft for the reader. Turn a stack of actions into a finite verb and its object. Preserve terms of art that would lose precision if paraphrased. Read across sentence boundaries for repeated topics.
5. Compare the output with the source in both directions. Which source fact would the English reader miss? Which new fact would they believe? A smooth back-translation can hide the same mistaken assumption.

Use this comparison internally unless an explanation, a bilingual table or a review is requested. Consult the [decision bank](choices.md) for ambiguous terms. Verify a technical name separately from the underlying procedure.

## 1 · Translate a paragraph with a changing unit

**Source**

> 申请按收到日期归入相应月份。同一人可以多次申请。我们先判断每份申请是否完整，再按月计算完整申请占当月全部申请的比例。4 月完整申请有 18 份，5 月有 21 份，但完整申请占比从 60% 降至 50%。

**Edited English**

> We grouped applications by the month of receipt. Individuals could submit more than one application. We assessed each application for completeness and calculated the percentage of all applications received each month that were complete. From April to May, the number of complete applications rose from 18 to 21, while their share fell from 60% to 50%.

**Decision**

The date belongs to receipt, the classification belongs to the application and the percentage belongs to the month. One person can contribute several records. The direction of the count and that of the percentage must survive a sentence merge. The source defines the denominator but does not explicitly supply monthly totals. Avoid adding inferred totals to the translation.

**Under a word limit, for a results excerpt**

> From April to May, complete applications rose in number from 18 to 21 but fell as a share of all applications received, from 60% to 50%.

Use the short version only if the task allows omission of the methods and repeat-submission condition. See C02, C46–C48 and S31.

## 2 · Keep the product and its intended use separate

**Source**

> 为评价学生讨论的质量，研究团队拟定了评分表。两位教师独立试评了 12 份讨论记录，随后讨论分歧并修订条目。尚未考察使用评分表能否提高讨论质量。

**Tempting edit**

> Two teachers validated a scoring system that improved classroom discussion.

**Edited English**

> The research team drafted a rubric to assess the quality of student discussions. Two teachers independently used it to score 12 discussion transcripts on a trial basis. They then discussed discrepancies and revised the items. The study did not examine whether using the rubric improved discussion quality.

**Decision**

The trial use is a completed step. The application benefit is an unanswered question. “Validated” would add a claim about evidence for the rubric. The independence applies to the initial scoring, before the joint discussion. Neither teacher agreement nor improvement was supplied.

If the subject of 修订 were ambiguous in a longer passage, “The items were then revised” could preserve an unspecified actor. C07, C32 and C43 illustrate these separate decisions.

## 3 · Decide what “效果” means from the measurement

| Source | Usable English | What fixes the choice |
| --- | --- | --- |
| 以分类正确的比例评价模型效果。 | We evaluated the model using classification accuracy. | A named metric is more informative than “performance” alone. |
| 以平均等候时间的变化评价新流程的实施效果。 | We assessed the new procedure by measuring the change in mean waiting time. | The sentence states the outcome and leaves causal identification open. |
| 该方法的实际应用效果尚待评估。 | How well the method works in practice remains to be evaluated. | No metric, comparison or benefit has been supplied. |
| 研究旨在估计延长开放时间对到访次数的影响。 | We aimed to estimate the effect of longer opening hours on the number of visits. | The explicit effect is the research target. A results sentence would need its own evidence. |

A current author definition overrides the example. Do not carry a chosen expression into another manuscript or replace every instance of a broad Chinese word with the same English noun. See T013–T017, T041–T044 and C58.

## 4 · Recover the subject without inventing who acted

**Source**

> 复核后，剔除缺少日期的记录。剩余记录按学期分组。

**Edited English**

> After review, records without dates were excluded. The remaining records were grouped by semester.

The source does not identify the reviewers or the number of reviewers. “Two independent reviewers” would introduce both an actor count and an independence claim. If the surrounding text already identifies the team and the writer prefers active voice, “After reviewing the records, we excluded those without dates” also works.

## 5 · Match the timing and the purpose

**Source**

> 以首次借阅日为起点，使用此前 4 周的到访记录，预测此后 2 周内是否再次借阅。分组时按时间先后划分数据。

**Edited English**

> We used visits during the four weeks before the first loan to predict whether a reader would borrow again in the two weeks after that loan. We split the data chronologically.

“First loan” anchors both windows. Do not add a guarantee about information leakage. If the day of borrowing affects eligibility and the specification is unclear, a useful question is “首次借阅当天的到访记录计入哪一个时间窗？” Ask only when it changes the requested output.

## 6 · Resolve paired lists and partial negatives

| Source | Usable English | Failure to avoid |
| --- | --- | --- |
| 并非所有课程都安排了答疑。 | Not all courses offered a question session. | “No courses” excludes every course. |
| 所有课程均未安排答疑。 | None of the courses offered a question session. | A partial negative could leave the opposite impression. |
| 未要求所有参与者填写问卷。 | The questionnaire was not mandatory for every participant. | This says nothing about how many people responded. |
| 分别采用日志和访谈记录到访次数和到访原因。 | We counted visits from the logs and used interviews to explore reasons for visiting. | Each method has a distinct purpose. |
| 只有秋季样本接受了复核。 | Only the autumn samples were reviewed. | “The samples were reviewed only in autumn” would specify the date of review. |
| 变化可能与降雨有关。 | The change may be related to rainfall. | The uncertainty concerns the explanation. |
| 两项指标均未见明显变化。 | Neither measure showed a clear change. | “Statistically significant” would add an inferential claim without a reported test. |

## 7 · Place a cutoff on the correct quantity

**Source**

> 保留与写作得分的相关系数绝对值不低于 0.40 的特征。

**Edited English**

> We retained features for which the absolute value of the correlation coefficient with the writing score was at least 0.40.

A negative coefficient can satisfy this rule. Equality is included. If the source says only “与写作得分相关性较高的特征”, do not supply a numerical rule. For a fragment such as “相关性大于 0.40” with an unclear statistic, ask “这里比较的是相关系数本身，还是其绝对值？” See C20.

## 8 · Rebuild a paragraph around one comparison

**Source**

> 两种课堂使用相同的测验。学生对学习效果的感受通过课后问卷记录。上午班的测验均分为 78 分，下午班为 74 分。问卷中认为自己学得更多的学生占比在上午班反而较低。两班由不同教师授课。

**Edited English**

> Both classes took the same test and reported how much they felt they had learned in a postclass questionnaire. The morning class scored higher on average than the afternoon class (78 vs. 74 points). Yet a smaller share of students in the morning class reported learning more. Different teachers taught the two classes.

Two related endpoints move in different directions. Repeating their names is worth the space. The teacher difference is supplied as context. Its consequences require separate interpretation. L26 is a published example of separating measured from perceived learning. The details and values here are fictional.

## 9 · When to return just one sentence

**Request**

> 只给英文。报告按收到日期归档。

**Deliver**

> The reports were filed by date of receipt.

The source leaves the actor unspecified. Do not append a glossary, sources, a confidence score or a generic statistics checklist to this answer.
