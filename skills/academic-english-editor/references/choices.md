# Choosing words and sentence structures

Search by Chinese concept, English phrase or ID. The Chinese labels are search cues. Each entry includes a decision condition, a reason to avoid a misleading substitution and a newly written example. Brackets mark slots in a structure. Fill only those supported by the manuscript and adjust the grammar. Remove all unfilled slots before delivery.

C numbers refer to the [casebook](cases.md). L numbers refer to the [reading guide](evidence.md). The links identify the basis for a distinction. The phrasing is editorial synthesis. Use the exact definition from the current document first.

## Start with the ambiguity

| Source cue | Question to settle | Useful entries |
| --- | --- | --- |
| 效果 | A measured intervention outcome, a model score, a specific change or an intended use? | T013–T017, T041–T044, S22 |
| 验证 | Verification of a calculation, scale validity, resampling or performance on separate data? | T036–T037, T049–T053, S39 |
| 一致性 | Between raters, within a scale, between probabilities and observations, or compatible with an explanation? | T032–T035, T044, T119 |
| 显著 | A stated statistical decision, a numerical difference or a judgment of importance? | T061–T064, S11–S13 |
| 率 | Fraction of a group, time-based incidence or amount per unit? | T084–T089, S31–S34 |
| CI | An interval in the results or a process in software development? | T040, T065 |
| 可信区间 | Does the manuscript define a Bayesian posterior interval, a confidence interval or a predictive interval? | T065–T066, T161 |
| 校正 | Covariates, changes of scale or distribution, probability calibration or multiple testing? | T044, T071, T074–T075 |
| 影响 | A causal question, a reported association or a suggested explanation? | T013, T101–T103, T113, S41 |
| 分别 | Two lists of the same length in a confirmed order? | T100, T128, S14 |

## Browse by task

- [Research actions and purposes](#general)
- [Study design and procedures](#methods)
- [Prediction and evaluation](#prediction)
- [Estimates and statistical language](#statistics)
- [Counts, denominators and time](#quantities)
- [Inference, attribution and scope](#evidence)
- [Grammar, cohesion and compression](#writing)
- [Tables, reviews and declarations](#reporting)

The machine-readable [term entries](terms.json) and [sentence patterns](patterns.json) include additional search aliases. For targeted retrieval, see the [usage examples](../README.md).

## general

**Research actions and purposes**

| ID | 中文 | English | Use when | Watch for | Example | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| T001 | 研究目的 | aim to estimate, compare or develop | Name the operation that directly answers the research question. | “Explore the value of” can hide the deliverable. | We aimed to compare reading speeds across formats. | C01 C07 |
| T002 | 探讨 | explore | Use for an open question without a prespecified directional answer. | A formal hypothesis test can be misrepresented as open exploration. | We explored how tutors described feedback. | C01 L13 |
| T003 | 建立 | develop | Use when the work produces a reusable tool, procedure or framework. | “Establish” can imply a result has been settled. | We developed a rubric for short essays. | C07 |
| T004 | 推导 | derive | Use when the statement follows through mathematical or logical steps. | “Develop” alone can hide the stated basis of an equation. | We derived the index from the balance equation. | C01 C03 |
| T005 | 评估 | assess or evaluate | Specify the property, material and setting being assessed. | “Evaluate the system” can suggest an end-to-end test when only one property was studied. | We evaluated the legibility of the labels. | C31 C38 |
| T006 | 估计 | estimate | Use for an unknown quantity inferred from data or a fitted model. | “Calculate” can obscure the target and its uncertainty. | We estimated the difference in mean waiting time. | C51 L15 |
| T007 | 计算 | calculate | Use for an explicitly defined operation on recorded values. | “Estimate” can make deterministic arithmetic sound model-based. | We calculated the proportion of requests answered. | C02 C54 |
| T008 | 测量 | measure | Name the observed quantity and the unit or procedure when material. | “Assess” may lose the physical or operational definition. | We measured leaf area in square centimeters. | C01 C13 |
| T009 | 比较 | compare A with B on a stated measure | Use the same outcome, scale and population definition on both sides. | A score compared directly with a whole system has mismatched objects. | We compared the mean scores for the two formats. | C19 C31 |
| T010 | 发现 | find or observe | Use for a measured result. “Observe” can emphasize direct observation. | A dramatic verb can imply novelty that the source never claimed. | We observed a seasonal pattern in visits. | C29 C59 |
| T011 | 识别 | identify | Name the entity or feature found by the stated procedure. | “Discover” may overstate novelty or mechanism. | We identified three recurring themes. | C17 C57 |
| T012 | 研究问题 | research question or task | Name the specific question in argument, or the task in a technical evaluation. | “This issue” may lack a recoverable antecedent. | Both teams addressed the same labeling task. | C17 |
| T013 | 效果 | effect on a named outcome | Use for a defined intervention contrast with an appropriate inferential basis. | Raw group differences alone do not justify an effect claim. | We aimed to estimate the effect of tutoring on attendance. | C58 L13 |
| T014 | 效果 | effectiveness | Use for the specified outcome under the implementation conditions the authors evaluated. | Introducing an outcome benefit during a process evaluation changes the study. | We assessed the program’s effectiveness in routine classes. | C07 C31 |
| T015 | 效果 | efficacy | Use when the author evaluates an intervention under the defined conditions of an efficacy study. | Classifier metrics alone provide no evidence for this label. | The trial assessed the efficacy of the training program. | C07 C31 |
| T016 | 可行性 | feasibility | Use for whether a procedure can be carried out under stated constraints. | Feasibility alone leaves outcome benefit open. | The pilot examined the feasibility of evening sessions. | C07 C45 |
| T017 | 潜在用途 | may inform or could support | Identify the decision and intended user when use remains prospective. | “Improved decisions” would imply that a benefit was measured. | The estimates may inform staff scheduling. | C07 C40 |
| T018 | 适用性 | applicability | Relate a finding to a particular setting, decision or intended population. | Stability across resamples alone cannot establish suitability elsewhere. | Applicability to smaller schools remains uncertain. | C35 C45 |
| T019 | 可推广性 | generalizability | Name the population, period or setting beyond the original sample. | A large sample alone cannot justify “universal”. | The results may not generalize beyond the spring term. | C35 L11 |
| T020 | 稳健性 | robustness to a specified change | Use when the relevant perturbation or sensitivity analysis was actually examined. | Grammatical repair alone gives no basis for “robust”. | The ordering was robust to the alternative weighting rule. | C44 C45 |

| ID | 中文 | Task | Possible structure | Why it works | Check first | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| S01 | 研究目的 | Specify the aim | We aimed to estimate [quantity] in [population] over [period]. | A precise verb makes the intended answer visible. | Omit a period or comparison absent from the source. | C01 L02 |
| S25 | 研究空白 | Narrow the unresolved question | Previous work established [known result] in [scope]. Whether [specific extension] remains unclear. | The second sentence defines the precise remaining problem. | Only use “established” when justified. A short reading list cannot support a claim of priority. | L02 C59 |
| S26 | 产物与用途 | Separate a tool from its use | We developed [tool] to assess [target]. We evaluated [measured property] in [sample]. | The two verbs mark different stages. | Omit the second sentence if only development was completed. | C07 C32 |

## methods

**Study design and procedures**

| ID | 中文 | English | Use when | Watch for | Example | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| T021 | 研究设计 | study design | Use the design supported by how the sample was assembled and followed. | Retrospective data collection alone does not define a case–control design. | We conducted a cross-sectional survey of commuters. | L16 |
| T022 | 纳入 | include | Identify what entered a sample or analysis after eligibility decisions. | “Recruit” would add active enrollment to a record review. | We included entries with a valid date. | C56 L16 |
| T023 | 招募 | recruit | Use for active recruitment of people or sites. | Screening a database for records does not imply contact. | We recruited volunteers through local libraries. | C41 L16 |
| T024 | 符合条件 | eligible | Use for units meeting the stated criteria before any later exclusions. | A screened record may fail the criteria. Eligibility alone does not ensure analysis. | Of the applications screened, 80 were eligible. | C56 |
| T025 | 分析单位 | unit of analysis | Specify which entity contributes to a comparison or estimate. | One row, one person and one independent observation need not coincide. | The unit of analysis was the essay. | C13 C47 |
| T026 | 分组 | group by or assign to | Use “group by” for an observed attribute and “assign to” for an actual allocation or coding step. | “Randomize” requires a random allocation process. | We grouped responses by submission month. | C02 C48 |
| T027 | 评价框架 | assessment framework | Use for an organized set of concepts or criteria intended to guide evaluation. | An operational scoring tool may require additional rules and testing. | The panel developed an assessment framework for workshops. | C07 |
| T028 | 指标 | indicator or measure | Choose “indicator” for a sign of a broader construct and “measure” for the recorded quantity. | A criterion, an indicator and the score assigned to it may occupy different levels. | Attendance served as an indicator of engagement. | C42 L26 |
| T029 | 层级 | domain, criterion or item | Preserve the nesting and labels specified in the codebook. | Substituting a higher-level name changes the meaning of rows. | Each domain contains several items. | C42 |
| T030 | 成对比较 | pairwise comparisons | Use when comparisons are defined for pairs of objects. | “Paired observations” implies a data relationship, which is a different concept. | Panelists made pairwise comparisons of the designs. | C08 C19 |
| T031 | 共识 | reach consensus on | State the issue and the criterion for declaring consensus when supplied. | An average score need not establish consensus. | The panel reached consensus on the wording of five items. | C32 |
| T032 | 一致性 | agreement | Use for matching ratings, assignments or decisions across assessors or methods. | Correlation can be high even with systematic differences. | We assessed agreement between the two raters. | C32 C43 |
| T033 | 一致性 | internal consistency | Use for relationships among items within a scale when that property was assessed. | Agreement between raters concerns a different source of variation. | We examined the internal consistency of the scale. | C32 C42 |
| T034 | 一致性 | concordance | Use for a defined concordance measure or a specified ordering relationship. | Identify the coefficient before choosing a technical label. | We calculated the coefficient of concordance for the rankings. | C32 C30 |
| T035 | 可靠性 | reliability | Name the aspect assessed, such as repeat measurements over time. | Agreement after discussion does not establish independent reliability. | We assessed test–retest reliability over two weeks. | C43 |
| T036 | 效度 | validity evidence | Identify the interpretation or use for which evidence was obtained. | A single agreement statistic cannot validate every use of a scale. | The study examined evidence for the proposed interpretation of the scores. | C07 C32 |
| T037 | 验证 | verify a calculation | Use for checking implementation or arithmetic against a specified reference. | This does not imply evaluation on an independent population. | We verified the totals against the source ledger. | C30 C45 |
| T038 | 预先设定 | prespecified | Use only if the decision preceded the relevant analysis or access point. | A plausible threshold need not have been chosen in advance. | We applied the prespecified threshold. | C20 C41 |
| T039 | 观察时间 | observation period | Name the calendar span over which records could be collected. | Duration per unit may vary within the study period. | The observation period ran from March through July. | C05 C39 |
| T040 | 持续集成 | continuous integration (CI) | Use in software development when the manuscript defines an automated integration process. | Expanding CI as a statistical interval here changes the topic. | A continuous integration (CI) workflow ran the tests. | C30 |

| ID | 中文 | Task | Possible structure | Why it works | Check first | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| S02 | 方法与用途 | Link each method to one task | We used [method A] to estimate [quantity] and [method B] to assess [property]. | Each operation names its target. | A shared purpose can stay shared. Preserve a many-to-many mapping when present. | C01 C19 |
| S03 | 样本来源 | Combine scope and collection | We collected [records] from [sources] over [calendar period]. | One main clause connects the material, source and period. | Do not convert a calendar span into total exposure time. | C05 |
| S19 | 例子与实体 | Match examples to their class | The sample included [category] such as [examples]. | The class establishes the level at which examples belong. | A complete list should be identified as complete when that distinction matters. | C14 |
| S20 | 成对比较 | Reduce duplicate actions | Panelists compared each pair of [items] on [scale]. | The action appears once and retains the scale. | Only use a completed verb when participants actually performed the task. | C08 |
| S21 | 共识对象 | State what the panel agreed on | The panel reached consensus on [property] of [items]. | The result names both the property and the items. | Keep the consensus criterion if central. Do not imply independent validation. | C32 |

## prediction

**Prediction and evaluation**

| ID | 中文 | English | Use when | Watch for | Example | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| T041 | 效果 | model performance | Use for the set of evaluated properties on named data. | A broad label can hide which metrics actually improved. | We evaluated model performance on held-out essays. | C31 L18 |
| T042 | 准确率 | classification accuracy | Use when the metric is the fraction of correctly classified instances. | An area under a curve is a different measure. | Accuracy was the proportion of excerpts labeled correctly. | C13 C31 |
| T043 | 区分度 | discrimination | Use for distinguishing different outcome classes under the stated metric. | A ranking measure alone cannot establish calibration. | We evaluated discrimination using the area under the ROC curve. | C31 L19 |
| T044 | 校准 | calibration | Use for agreement between predicted and observed outcomes over the prediction range. | A single accuracy score cannot establish probability calibration. | The plot compares predicted probabilities with observed proportions. | L19 |
| T045 | 模型开发 | develop a prediction model | Use for the work of building the model and specifying its output. | Training alone does not establish the utility of deployment. | We developed a model to predict course completion. | C07 L18 |
| T046 | 训练集 | training set | Use for the observations used to fit model parameters. | A development dataset may also include data used for tuning. | We fitted the model on the training set. | C45 L18 |
| T047 | 调参 | tune hyperparameters | Identify the data used to choose settings. | Do not call the selection score an independent final evaluation. | We used a separate set to select the penalty. | C45 L18 |
| T048 | 测试集 | test set | Name the role of the reserved data and preserve how they were used. | Calling a set “test” cannot establish that selection never used it. | We evaluated the selected model on the test set. | C45 L18 |
| T049 | 验证 | evaluate predictive performance | Choose this for a performance assessment with named metrics and data. | “Validated” on its own can overstate what is known. | We evaluated the model on essays from the next term. | L18 L19 |
| T050 | 内部验证 | internal validation | Use for the specified within-development assessment, including resampling where applicable. | An additional fold comes from the same source dataset. | We used bootstrapping for internal validation. | L18 L19 |
| T051 | 外部验证 | external validation | Use when the independent data source and evaluation procedure support the description. | A convenient random split alone cannot support an external claim. | We evaluated the fixed model in an independent cohort. | L18 L19 |
| T052 | 时间验证 | temporal evaluation | Name which period supplied development data and which supplied evaluation data. | A later period alone says nothing about a new geographic site. | We fitted the model on earlier terms and evaluated it on a later term. | C45 L18 |
| T053 | 稳定性 | stability under resampling | Describe how much the results change under resampling or another named perturbation. | A stable partition can lack external usefulness. | We assessed cluster stability under repeated subsampling. | C44 C45 |
| T054 | 信息泄漏 | information leakage | State how information unavailable at prediction time could enter training or evaluation. | A time split alone cannot certify absence of leakage. | We checked whether any input was recorded after prediction time. | C45 |
| T055 | 分类 | classify a named unit | Use for assigning an item to a category. Indicate the target when timing matters. | A contemporaneous label need not describe a future event. | The classifier assigned a genre to each passage. | C13 C17 |
| T056 | 预测 | predict an outcome | Specify the target, index event and horizon when prediction concerns the future. | A prediction model can also estimate a current state. Avoid inventing a forecast period. | The model predicted returns in the month after checkout. | C09 L18 |
| T057 | 输入输出 | takes X as input and returns Y | Describe the actual interface connecting two stages. | A score, a probability and a class label have distinct meanings. | The parser reads each sentence and returns a syntax tree. | C06 |
| T058 | 参照模型 | reference model | Use for the explicitly chosen comparator on the same outcome. | The first model described need not be the baseline for comparison. | Both models were compared with the reference model. | C19 C31 |
| T059 | 增量表现 | improvement over the reference model | State the changed metric, comparison sample and reference. | A higher score on a different dataset cannot isolate improvement. | Adding the weather variables reduced the mean error on the same test set. | C31 L19 |
| T060 | 预后 | prognosis for a specified outcome | Use when the study asks about the subsequent course of a condition. | A narrow endpoint cannot support a conclusion about every later outcome. | We assessed the probability of returning to work within a year. | C13 L18 |

| ID | 中文 | Task | Possible structure | Why it works | Check first | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| S04 | 分步模型 | Connect an output to its next use | The first stage returns [output]. The second uses [output] to [task]. | The repeated noun makes the interface explicit. | Verify whether the output is a class, a score or a probability. | C06 |
| S05 | 预测时间窗 | Anchor both time windows | We used [inputs] recorded before [index event] to predict [outcome] during [subsequent interval]. | The same event separates information from outcome. | Preserve inclusion of the anchor day and any gap between windows. | C09 C45 |
| S39 | 开发与评价 | Track the data split | We developed [model] using [data A] and evaluated [property] using [data B]. | A reader can identify which sample did which job. | State any reuse of data. A second label alone cannot establish independence. | C45 L18 |
| S40 | 性能比较 | Limit a performance claim | On [evaluation set], [metric] was [value] for [model A] and [value] for [model B]. | Both models have the same named metric and sample. | Use this pattern only when both models share those conditions. | C31 L19 |

## statistics

**Estimates and statistical language**

| ID | 中文 | English | Use when | Watch for | Example | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| T061 | 显著 | statistically significant | Use only when supported by the relevant inferential analysis and decision rule. | A large numerical difference alone conveys no test result. | The difference met the prespecified significance criterion. | C33 L14 |
| T062 | 明显 | higher, lower or a stated magnitude | Use a quantitative description when only descriptive evidence is supplied. | “Substantial” and “meaningful” also require support. | The score was higher in the evening group. | C33 L14 |
| T063 | 无显著差异 | no statistically significant difference was detected | Use when the relevant test was reported and preserve the estimate when available. | A large P value alone cannot establish equivalence or absence of change. | The comparison did not meet the prespecified criterion for statistical significance. | C50 L15 |
| T064 | 等效 | equivalent within the stated bounds | Use only for an appropriate equivalence assessment with its margin and outcome. | A conventional difference test addresses another question. | The estimated difference met the stated equivalence criterion. | C50 L25 |
| T065 | 置信区间 | confidence interval (CI) | Use for uncertainty around the defined parameter under the reported method. | Verify the interval type against the method. Preserve both its target and its confidence level. | The mean difference was 2 points (95% CI 1 to 3). | C50 L15 |
| T066 | 预测区间 | prediction interval | Identify the future or new observation the interval is meant to cover. | An interval for the mean alone gives different information. | We report a prediction interval for a new observation. | C50 L15 |
| T067 | 标准差 | standard deviation (SD) | Use for dispersion of the stated observations or quantity. | Variance has squared units. The standard error serves a different purpose. | Reading time averaged 32 seconds (SD 6). | C05 C31 |
| T068 | 标准误 | standard error (SE) | Use for estimated sampling variability of a statistic. | Replacing SE with SD changes the meaning of an error bar. | Error bars show the standard error of the mean. | C31 L15 |
| T069 | 中位数 | median | Use for the middle quantile and preserve the specified summary of spread. | A range, quartile endpoints and the width of the interquartile range need separate labels. | The median was 14 days (first and third quartiles, 9 and 18 days). | C31 C50 |
| T070 | P值 | P value | Identify the test and comparison. Keep any inequality and adjustment status. | Avoid interpreting P as the probability that the hypothesis is true. | The comparison yielded P = 0.031. | C49 L14 L15 |
| T071 | 校正后P值 | adjusted P value | Use the adjustment method and symbol actually defined by the authors. | A symbol such as Q can refer to another statistic. Multiplicity and covariate adjustment are different. | The table reports raw and adjusted P values separately. | C49 |
| T072 | 相关 | correlation | Choose for a stated correlation analysis with the correct coefficient. | A general association or a causal estimate may require other wording. | We calculated the rank correlation between the two scores. | C20 C58 |
| T073 | 相关系数 | correlation coefficient | Place the operator on the coefficient and keep its sign or absolute value as defined. | A rounded value cannot settle the exact inclusion boundary. | We retained features for which r exceeded 0.35. | C20 |
| T074 | 调整 | adjusted for | Use for the covariates included in an estimate or model. | Adjustment does not guarantee removal of all bias. | We adjusted the estimate for grade level. | L16 C45 |
| T075 | 标准化 | standardization | State the target distribution or the scale transformation actually used. | Matching, weighting and scaling can represent distinct operations. | We standardized both estimates to the same age distribution. | C04 C54 |
| T076 | 多因素回归 | multivariable regression | Use for one modeled outcome with multiple explanatory variables. | “Multivariate” may suggest multiple outcomes modeled jointly. | We fitted a regression with attendance as the outcome and three predictors. | C19 L18 |
| T077 | 多元结局分析 | multivariate analysis | Use when several response variables are modeled jointly under the stated method. | The number of covariates alone cannot determine this label. | We modeled reading and writing scores jointly. | C19 C30 |
| T078 | 加权 | weighted by | State the observations, weight and outcome it applies to. | The same weight need not apply to the next analysis. | We weighted each school mean by enrollment. | C04 |
| T079 | 即时水平变化 | estimated level change at the interruption | Use for the defined discontinuity in a segmented model with a known time origin. | The raw difference between period means is a distinct comparison. | The estimated jump at the boundary was 1 point. | C51 L24 |
| T080 | 斜率变化 | change in slope | Use for the difference in slopes relative to the reference trend. Preserve time units. | The post-change slope alone is a different quantity. | The slope increased by 0.4 points per month. | C51 L24 |
| T161 | 可信区间 | credible interval (CrI) | Use for an interval summarizing a posterior distribution when the analysis is Bayesian. | Check the method before translating the Chinese label. Some authors use this wording for a confidence interval. | The posterior median was 0.8, with a 95% credible interval of 0.5 to 1.1. | L32 |
| T162 | 组间变化差异 | difference in changes between groups | Use when the two changes are compared directly on the same scale. | Separate significance results within each group do not establish a group difference. | The mean change was 2 points greater in group A than in group B. | L28 |
| T163 | 混杂因素 | potential confounder | Use when the authors give a causal reason for considering a variable a confounder. | A variable included in a model may have been used for a different purpose. | The analysis treated age as a potential confounder. | L13 L16 |
| T164 | 效应量 | effect size or a specific measure of difference | Name the exact measure and its scale when possible. Retain its direction and reference. | A P value conveys different information. A generic effect size label can hide the scale. | The standardized mean difference was 0.3. | L14 L17 |

| ID | 中文 | Task | Possible structure | Why it works | Check first | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| S07 | 反事实 | Define a model quantity first | The reference curve represents [assumption]. We obtained it by [documented operation]. | Readers know why the operation was performed. | The unobserved scenario remains conditional on the stated assumptions. | C03 L24 |
| S12 | 结果比较 | Bind an estimate to a reference | The estimated difference in [outcome] between [A] and [B] was [A minus B] [unit] ([interval]). | The comparison and uncertainty travel together. | Give the direction explicitly if the subtraction order is unclear. Preserve the interval type. | C50 L17 |
| S13 | 未达显著 | Retain an inconclusive estimate | The estimated [contrast] was [estimate] ([interval]). The comparison did not meet [stated criterion]. | The estimate remains visible even when the test is inconclusive. | Report the second sentence only for a supplied test and criterion. Avoid an equality claim. | C50 L15 |
| S15 | 阈值 | Attach a threshold to a statistic | We retained [units] for which [statistic] exceeded [cutoff]. | The statistic is the grammatical subject of the comparison. | Check strict versus inclusive limits, sign and absolute value. | C20 |
| S36 | 时间序列 | Separate raw and fitted comparisons | The period means differed by [amount]. The estimated level change at [boundary] was [estimate]. | The first contrast describes observed periods and the second describes a fitted quantity. | Do not swap a slope change into the level-change slot. Confirm the time origin. | C51 L24 |
| S37 | 调整前后 | Keep adjusted and raw estimates distinct | The unadjusted [measure] was [value]. After adjustment for [covariates], the estimate was [value]. | The repeated label preserves the target and separates the models. | If samples also changed, make that clear before attributing the difference to adjustment. | L16 C49 |
| S38 | 多重比较 | Keep test labels with values | For [contrast], the unadjusted P value was [p] and the [method]-adjusted P value was [q]. | This avoids a misleading swap in a compact table note. | Confirm what each symbol means here. Adjusted coefficients are a separate matter. | C49 L14 |

## quantities

**Counts, denominators and time**

| ID | 中文 | English | Use when | Watch for | Example | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| T081 | 人数 | number of unique participants | Use when people have been identified and counted once for the defined analysis. | Repeated submissions may overstate this count. | The survey included 61 distinct respondents. | C47 L17 |
| T082 | 人次 | visits, attendances or participations | Name the repeatable event behind the count. | One person may contribute several events. | The program recorded 240 visits. | C47 |
| T083 | 答卷数 | number of responses | Use when each submitted questionnaire counts once. Clarify if the count is item-level. | “Respondents” requires a count of people. | We received 84 completed questionnaires. | C47 |
| T084 | 分母 | denominator | Define the population eligible for this quantity and any restriction on it. | An overall denominator can be wrong for a subgroup or later visit. | The denominator was all eligible applications in that round. | C54 L17 |
| T085 | 占比 | proportion or share | Use for a part of a specified whole in a period or category. | The word “rate” can suggest a time denominator. | The share of online submissions rose to 30%. | C02 C46 |
| T086 | 发生率 | incidence rate | Use when new events and an appropriate time-at-risk denominator are defined. | A count of reports does not supply an incidence rate. | We expressed incidence per 1,000 person-years at risk. | C55 C54 |
| T087 | 使用比例 | proportion with any use | Use for a binary indicator within a defined set. | The number used per person can change independently. | We reported the share of members who borrowed a book. | C02 C46 |
| T088 | 平均数量 | mean number per unit | Specify the unit and whether zero counts are included. | A mean among users can differ from a mean across all eligible members. | The mean was two loans per member, including members who borrowed no books. | C47 C54 |
| T089 | 使用者中 | among users | Use when a calculation explicitly excludes nonusers. | A restricted estimate cannot represent the entire group without further assumptions. | Borrowers took out a mean of three books each. | C54 |
| T090 | 百分点 | percentage points | Use for subtraction of two percentages on the same basis. | A relative percentage change has a different denominator. | The share rose from 20% to 25%, a gain of 5 percentage points. | C46 |
| T091 | 相对变化 | relative change | State the reference, direction and percentage for a defined nonzero baseline. | A percentage-point difference uses subtraction alone. | The share rose by 25% relative to its original value of 20%. | C34 C46 |
| T092 | 达到几倍 | was X times the reference | Give the final-to-reference ratio and name the positive reference. | “Increased by X times” may obscure whether X is the ratio or the increase. | The final volume was 1.4 times its initial value. | C34 |
| T093 | 增至 | increased to | Use before the final value. | “By” would name the increment. | The score increased to 17 points. | C34 |
| T094 | 增加了 | increased by | Use for the increment, with its unit. | “To” would name the resulting level. | The score increased by 3 points, from 14 to 17. | C34 |
| T095 | 观察值 | observed value | Use for a recorded measurement or explicitly described observation. | A fitted value can be different even for a past time point. | We compared observed counts with fitted counts. | C03 C51 |
| T096 | 反事实 | counterfactual prediction | Use for an estimate under a defined alternative scenario and model. | The alternative trajectory was never observed in the same unit at that time. | The model projected attendance under the earlier schedule. | C03 L24 |
| T097 | 时间起点 | index date or time origin | Use one defined event to anchor all relative intervals. | “Afterward” can attach to the wrong procedure. | We defined the submission date as day zero. | C09 C48 |
| T098 | 时间窗 | during the interval before or after | Specify direction, start, end and any inclusion of the anchor day when given. | “Within a week of” may be ambiguous about which side of the date counts. | We counted visits in the seven days before enrollment. | C09 C45 |
| T099 | 截至 | as of or through | Use “as of” for status at a cutoff and “through” for coverage including the stated end. | A retrieval date may differ from the latest event date. | The archive included returns received through June. | C48 C55 |
| T100 | 分别为 | give the value beside each label | Use explicit pairs when the order is hard to track. | Two lists with different lengths cannot be paired with “respectively”. | The median was 9 days for print and 7 days for audio. | C19 |
| T165 | 缺失值 | missing value | Use when an observation was unavailable under the authors’ coding rule. | Zero, missing, below detection and excluded describe different states. | We marked unanswered items as missing. | C47 C56 L17 |

| ID | 中文 | Task | Possible structure | Why it works | Check first | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| S06 | 分类后汇总 | Assign before aggregating | We assigned each [unit] to [category]. For each [period], we calculated the proportion of [units] in each category. | The sequence explains how the denominator arose. | If categories overlap, avoid implying that their shares sum to one. | C02 C54 |
| S11 | 数值比较 | Let values express a difference | The [measure] was [value A] for [A] and [value B] for [B]. | Each value stays attached to its group. | Use matching scales. Avoid an unsupported test claim. | C33 |
| S31 | 数量与占比 | Report opposite directions | The count rose from [a] to [b], while the share fell from [x%] to [y%]. | Changing totals can reconcile both observations. | Check periods and denominators. Do not compute a missing share from unmatched sources. | C46 |
| S32 | 百分点 | Name an absolute difference | The proportion rose from [a%] to [b%], an increase of [difference] percentage points. | The unit identifies subtraction on the percentage scale. | Use supplied precision or authorized arithmetic. Do not infer an exact difference from rounded endpoints. | C46 |
| S33 | 终值与增量 | Express a ratio without ambiguity | The final [value] was [ratio] times the [reference value]. | The multiplier names a final level relative to its baseline. | Confirm the denominator and avoid a relative increase for a zero baseline. | C34 |
| S34 | 重复记录 | Name both counting units | [People] submitted [responses] across [sessions]. | The number of records and number of contributors remain distinct. | If only records are counted, omit the participant total. | C47 |
| S35 | 日期定义 | Tie dates to events | We assigned each [record] to the month in which it was [event]. | The event determines which clock is used. | Use “received”, “sent” or “entered” only as defined by the data. | C48 |

## evidence

**Inference, attribution and scope**

| ID | 中文 | English | Use when | Watch for | Example | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| T101 | 相关 | was associated with | Use for the observed relation when the analysis supports an association. | A causal verb changes the interpretation. A correlation coefficient is a more specific result. | Longer trips were associated with lower attendance. | C58 L13 |
| T102 | 因果效应 | causal effect | Use for an explicitly causal target or a justified interpretation under the stated assumptions. | Asking a causal question does not guarantee a causal answer. | We aimed to estimate the causal effect of the new schedule. | C58 L13 |
| T103 | 提示 | suggest | Use when an observation lends support to a tentative interpretation. | “Demonstrate” can convert an interpretation into an established result. | The timing suggests a possible seasonal influence. | C40 L09 |
| T104 | 显示 | show | Use to report a directly supported quantity or what a display contains. | Avoid assigning a mechanism to a table that reports only a pattern. | Table 2 shows longer waits in winter. | C28 C40 |
| T105 | 支持 | support | Identify the specific proposition that the evidence bears on. | Evidence for one prediction may leave alternatives open. | The findings support the predicted direction of change. | C32 L10 |
| T106 | 证明 | demonstrate or prove | Reserve “prove” for an actual proof or a context that warrants it. Name what the demonstration established. | An estimate with uncertainty cannot be upgraded by a reporting verb. | The appendix proves the identity for all positive integers. | C44 L09 |
| T107 | 可能 | may, might or could | Preserve the nature of the uncertainty, such as possibility, ability or a conditional outcome. | A modal on the observation can weaken a known result when only its cause is uncertain. | The peaks may reflect holiday travel. | C28 C40 |
| T108 | 未能发现 | did not detect | Use for the outcome of a search, test or inspection within its coverage. | “There was none” can exceed what the method could detect. | We did not detect a change within the sampling period. | C36 C50 |
| T109 | 并非所有 | not all | Keep the negative attached to the universal quantifier. | “None” excludes every case. | Not all schools submitted a report. | C36 L10 |
| T110 | 仅在 | only in | Place the restriction on the observed setting, sample or analysis. | A restriction on what was tested need not be a restriction on where a phenomenon exists. | We evaluated the procedure only in rural schools. | C35 L11 |
| T111 | 可以 | can, may or was able to | Identify ability, permission, observed success or tentative use. | “Will” adds a prediction where only a possibility was intended. | The tool can import plain-text files. | C28 C40 |
| T112 | 目的在于 | to or was designed to | Use for a purpose that may or may not have been achieved. | “Thereby improving” can convert intent to observed impact. | We reordered the options to reduce scrolling. | C07 C38 |
| T113 | 潜在机制 | one possible explanation is | Name the observation the explanation addresses and its evidential status. | A sequence in time alone cannot identify a mechanism. | One possible explanation for the delay is limited seating. | C40 C58 |
| T114 | 算术贡献 | accounted for in the decomposition | Describe the contribution under the specified accounting identity. | A decomposition alone cannot identify the cause of a change. | The hours component accounted for half of the estimated change in output. | C52 |
| T115 | 根据受访者 | participants described or reported | Keep the speaker, the reported experience and its scope visible. | An interview account is distinct from a direct measurement of the environment. | Several participants described the room as quieter. | C57 L23 |
| T116 | 既有研究 | previous work or an earlier study | Match the number and type of sources to the supported proposition. | “Studies agree” asserts agreement beyond a single source. | An earlier study reported a different seasonal pattern. | C59 L10 |
| T117 | 研究空白 | remains unclear whether | State the unresolved distinction within the reviewed evidence. | “No study has ever” requires much stronger search coverage. | Whether the pattern persists in winter remains unclear. | C35 L02 |
| T118 | 局限 | limits inference about | Connect a design or measurement constraint to the affected judgment. | A generic call for more work can obscure the specific consequence. | The short follow-up limits inference about persistence. | C35 L11 |
| T119 | 一致 | consistent with | Use when a finding is compatible with a stated explanation or earlier report. | Compatibility alone does not uniquely identify a mechanism. | The pattern is consistent with seasonal demand. | C40 L13 |
| T120 | 结论强度 | retain the supported degree of certainty | Distinguish a fact, a model estimate and a proposed interpretation. | Excessive hedging can obscure an established result as readily as overclaiming can distort it. | Both peaks occurred in June. Their timing may reflect school holidays. | C40 L09 L10 |

| ID | 中文 | Task | Possible structure | Why it works | Check first | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| S22 | 应用前景 | Name a potential use | The [output] may help [user] decide [specific decision]. | The sentence names a concrete prospective use. | Do not invent a beneficiary or weaken evidence of measured benefit. | C07 C40 |
| S23 | 解释机制 | Connect an explanation to an observation | [Observation]. One possible explanation is [hypothesis]. | The claim and its interpretation occupy separate sentences. | An alternative mechanism must be supported or explicitly framed as proposed by the author. | C40 L09 |
| S24 | 局限 | Connect the constraint to its consequence | Because [design constraint], we could not distinguish [A] from [B]. | The reader learns which inference is limited. | If the implication is new, offer it separately in a language-only edit. | C35 |
| S41 | 因果目的 | Distinguish a target from a descriptive result | We aimed to estimate the effect of [action] on [outcome]. In the raw comparison, [observed difference]. | A causal target and an unadjusted observation can coexist. | Do not supply a causal aim for a descriptive study or discard an explicitly supported causal estimate. | C58 L13 |
| S42 | 归属 | Keep a claim with its source | [Authors] proposed [mechanism] [citation]. In our sample, we observed [pattern]. | The reader can tell which study supplied each proposition. | Do not move the citation to a sentence about a different finding. | C59 L10 |
| S43 | 访谈结果 | Mark reported experience | [Participants] described [experience] in [context]. | The actor and reporting verb preserve the form of evidence. | A quoted account must remain distinct from a measured rate or prevalence. | C57 L23 |

## writing

**Grammar, cohesion and compression**

| ID | 中文 | English | Use when | Watch for | Example | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| T121 | 本文 | we, this study or a named subject | Keep authors as actors when responsibility matters. Lead with the object when it carries the topic. | Repeated “the present study” can delay the new information. | We coded each response independently. | C11 L01 |
| T122 | 进行分析 | analyze or a specific research verb | Name the action that produced the result when the method is known. | “Conduct an analysis of” can conceal the comparison or calculation. | We compared response times across shifts. | C01 C08 |
| T123 | 被动语态 | use the continuing object as subject | Use passive voice where the object is the established topic and the actor is secondary or known. | Do not remove the actor when who performed the step affects interpretation. | Each entry was reviewed by two editors. | C11 L01 |
| T124 | 已完成操作 | past tense for completed work | Use past tense to anchor the action in a completed study. | A definition or a current display can take present tense in the same paragraph. | We recorded the submission date. | C10 |
| T125 | 图中展示 | Figure 2 shows | Use for a current display if compatible with the chosen style. | Avoid implying a temporal change from a static comparison. | Figure 2 shows the two score distributions. | C10 C53 |
| T126 | 前者后者 | repeat a short label when needed | Use “former” or “latter” only with two clear, nearby candidates. | A long intervening list can make a pronoun harder to decode than a label. | The travel score was highest. | C18 |
| T127 | 该 | this plus a specific noun | Recover the exact antecedent, especially after a sentence with several actions. | A bare “this” can refer to the procedure, the result or the whole paragraph. | This delay affected the next assessment. | C17 C18 |
| T128 | 分别 | respectively | Use only for matching lists in the same order. | A mismatch between numbers of groups and outcomes needs explicit pairs. | The red and blue samples weighed 2 and 5 grams, respectively. | C19 |
| T129 | 而 | whereas or a new sentence | Choose a contrast marker when a contrast is intended. | A purely sequential relation needs time wording. | Visits rose, whereas the share of repeat visits fell. | C46 |
| T130 | 同时 | at the same time, also or while | Decide whether events overlap in time or two points are being added. | “Meanwhile” can add simultaneity where the source gives another fact. | The survey also recorded travel time. | C09 C40 |
| T131 | 因此 | therefore or a stated consequence | Use only if the following statement follows from the preceding material. | A transition cannot supply missing causal evidence. | The afternoon records were incomplete. We therefore report morning totals alone. | C35 C58 |
| T132 | 随着 | as, over or across | Identify whether the source describes time, ordered levels or a proposed mechanism. | “Because” changes a co-occurrence into an explanation. | The error rate fell across successive rounds. | C48 C58 |
| T133 | 例如 | such as or for example | Use for a nonexhaustive illustration that belongs to the stated class. | A complete list may require “the following” instead. | We included public spaces such as parks and plazas. | C14 |
| T134 | 来源于 | from or by | Use “from” for source material and “by” for a contributor or grouping dimension. | A slash can hide the relation between adjacent nouns. | We summarized donations by region using records from the archive. | C16 |
| T135 | 在…方面 | on a named measure or for a stated task | Identify the property being compared. | “In terms of” is often dispensable once the property is explicit. | The two groups differed in reading speed. | C17 C31 |
| T136 | 与…相比 | higher for A than for B | Keep both comparison objects at the same level. | Comparing one group’s mean with a whole group is imprecise. | The mean score was higher for print than for audio. | C19 C31 |
| T137 | 可见 | state the observation directly | Remove an invitation to look when the finding itself is the point. | Keep the locator and uncertainty if either carries meaning. | Figure 3 shows a second peak in June. | C28 |
| T138 | 为了简洁 | shorten the framing first | Remove duplicate purpose or setup while retaining the result and restrictions. | Deleting conditions, negative words or units trades accuracy for brevity. | We collected records from four libraries over nine months. | C05 C12 C22 |
| T139 | 一组指标 | a set of indicators | Check whether the grammatical subject is the set or the individual indicators. | A neighboring plural noun can attract the wrong verb. | The set of indicators varies across sites. | C23 C24 C25 |
| T140 | 共同修饰 | repeat distinct owners or qualifiers | Expand each coordinated noun phrase and check who owns each property. | A shared possessive can assign a property to the wrong entity. | We recorded regional rainfall and soil acidity. | C21 C22 |
| T166 | 冠词 | a, an or the | Use an indefinite article for an unidentified countable item and the definite article for one the reader can identify. | A specific item can be identifiable on first mention. Countability and generic use also matter. | We designed a rubric. The rubric contains six items. | L31 |
| T167 | 缩写前的冠词 | a or an before an abbreviation | Use the first pronounced sound under the intended reading. | The initial written letter can suggest the wrong article. | We recorded an SD of 4 and a median of 18. | C25 L31 |
| T168 | 大量研究 | many studies or extensive research | Choose individual studies for a count and research for a body of work. | “Researches” is unusual for an ordinary collection of empirical studies. Magnitude still needs support. | Many studies examined classroom attendance. | C59 L31 |
| T169 | 数量 | number of or amount of | Use number for separately countable items and amount for a mass or measured quantity. | The amount of rainfall and the number of rainy days describe different variables. | We recorded the amount of rainfall and the number of wet days. | C13 L31 |
| T170 | 若干与总数 | a number of or the number of | Use a plural verb for several individuals and a singular verb when the head refers to a count. | A small change in article can change the subject. | A number of readers responded. The number of responses rose. | C24 C25 L31 |
| T171 | 每一项 | each of the items | Use singular agreement when “each” itself is the subject of the clause. | In “the items each carry a label”, the plural noun is the subject. | Each of the items carries a label. | C24 L31 |
| T172 | 介于 | ranged from A to B or was between A and B | Use the first form to report endpoints of a range and the second for a bounded value or interval. | Mixing “between” with “to” obscures the pair. A range does not imply a change over time. | Scores ranged from 12 to 19 points. | C34 C48 |
| T173 | 低于与更少 | lower, fewer or less | Attach lower to a level, fewer to counted items and less to an uncounted amount where appropriate. | A lower rate can coincide with a larger count. Identify the variable first. | The second round had fewer submissions but a higher response rate. | C46 L31 |
| T174 | 改善 | improved or a directional verb | Use “improved” for a supported favorable change on the defined criterion. Otherwise state the direction. | A higher value can be undesirable on an error scale. | Mean error fell from 5 to 3 points. | C31 C38 |
| T175 | 增加到两倍 | doubled or rose to twice the reference | Use only when the final value equals twice a positive baseline. | “Increased by twice” can be read as an additional two baseline amounts. | The weekly count doubled from 12 to 24. | C34 |
| T176 | 未必 | does not necessarily | Use to qualify whether an inference follows in all cases. | “Does not” alone can categorically deny a relationship. | A longer answer does not necessarily contain more information. | C36 L10 |
| T177 | 独立完成 | independently or separately | Use “independently” when people made their own assessments without consultation at the relevant stage. | Different sessions alone cannot establish independent judgments or statistical independence. | The two readers scored each essay independently before meeting. | C43 |
| T178 | 段落衔接 | repeat the topic or name the link | Continue the reader’s current subject or state the genuine contrast between clauses. | Adding a transition mechanically can imply causation or contrast without evidence. | Each reader received a booklet. The booklet contained six passages. | C04 C11 L01 |

| ID | 中文 | Task | Possible structure | Why it works | Check first | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| S08 | 段落顺序 | Keep two rules together | For [outcome A], we used [rule A]. For [outcome B], we used [rule B]. Both analyses estimated [contrast]. | Parallel sentences prevent the paragraph from leaving and returning to the same topic. | Use “both” only if the target is genuinely shared. | C04 L02 |
| S09 | 方法时态 | Report a completed operation | We collected [material] in [period] and measured [quantity]. | The action is tied to a defined period. | A protocol describing planned work needs a different tense. | C10 |
| S14 | 两个方法分别对应 | Pair methods explicitly | [Method A] addressed [question A], and [method B] addressed [question B]. | The mapping survives even with long labels. | “Respectively” works for short, balanced lists with a fixed order. | C19 |
| S16 | 同级比较 | Compare the same property | The [metric] was higher for [A] than for [B]. | The parallel phrases compare corresponding measures. | Avoid turning a higher error metric into a claim of better performance. | C19 C31 |
| S17 | 明确指代 | Repeat the label | Among [items], [label] received the highest [score]. | The named item replaces a distant pronoun. | Check the rank and any ties before adding a superlative. | C18 |
| S18 | 名词链 | Name the relationship | We summarized [measure] by [group] using records from [source]. | Two prepositions distinguish grouping from origin. | Do not invent a grouping variable to simplify a heading. | C16 |
| S27 | 一句两个任务 | Split observation and interpretation | [Measured outcome] changed by [amount]. This pattern may reflect [proposed explanation]. | A measured change can stay definite while uncertainty attaches to the explanation. | Retain the original degree of certainty and evidence for the interpretation. | C40 L09 |
| S28 | 省略主语 | Restore a recoverable subject | After [step], [actor] assessed [object] using [method]. | The named actor prevents a dangling modifier. | If the actor is unknown, use a passive clause that leaves it unspecified. | C06 C11 |
| S29 | 强调对象 | Continue the current topic | [Material] was collected in [period]. It was then assessed by [reviewers]. | The second sentence continues to discuss the same object. | Repeat the noun if another possible antecedent intervenes. | C11 C18 |
| S30 | 把握否定范围 | Preserve a partial negative | Not all [units] completed [step]. | The quantifier keeps the statement from excluding every unit by default. | Check whether the source means “none”, “not all” or “not necessarily”. | C36 L10 |

## reporting

**Tables, reviews and declarations**

| ID | 中文 | English | Use when | Watch for | Example | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| T141 | 基本信息 | participant or sample characteristics | Use a heading that names the actual subjects and contents. | A list of identifiers or dates may need a different heading. | Tutor characteristics | C15 |
| T142 | 定义列 | definition or interpretation | Choose according to whether the cell states a rule or explains a score. | Repeating “score” above an explanatory column hides its function. | Interpretation of scores | C15 C42 |
| T143 | 图注 | figure legend or caption | Follow the venue's term. Include panel meanings, data units and uncertainty when provided. | A legend alone cannot supply missing definitions for an unseen plot. | Points show group means. Bars show 95% confidence intervals. | C53 L17 |
| T144 | 误差线 | error bars showing a specified quantity | Name the plotted uncertainty or spread exactly as defined. | Do not infer SD, SE or a confidence interval from appearance. | Error bars indicate one standard deviation above and below the mean. | C50 L15 |
| T145 | 纳入分析 | included in the analysis | Name the specific outcome and time when denominators vary. | Enrolled, assessed and analyzed counts can differ. | The final comparison included 48 learners. | C56 L17 |
| T146 | 记录 | record | Use for an indexed entry when describing a search or database. | Two records can point to the same report. | We removed duplicate records before screening. | L20 |
| T147 | 报告 | report | Use for a document describing a study or for a submitted account as locally defined. | A report count alone cannot establish the number of distinct studies or events. | Three reports described the same experiment. | C55 L20 |
| T148 | 研究数 | number of studies | Count underlying investigations after reports have been linked. | An article count and a study count may differ. | The review included 16 reports of 12 studies. | L20 |
| T149 | 发文量 | publication output or number of publications | Use for a publication count under the stated counting rule. | Volume alone does not establish research quality or influence. | We counted publications by year. | C16 C37 |
| T150 | 数据库收录 | indexed in the named database | Retain the index edition and search dates when given. | A familiar index name may refer to another edition or coverage. | We searched the index for records dated before June. | C30 C48 |
| T151 | 机构与团队 | institution or research team | Use the level represented by the record or graph node. | An institution may host multiple teams. | Each node represents an institution. | C14 C42 |
| T152 | 共现 | co-occurrence | State what must appear together and the unit in which it is counted. | A marginal frequency alone cannot give a pairwise count. | We counted pairs of terms appearing in the same paragraph. | C16 C54 |
| T153 | 共被引 | co-citation | Keep references distinct from relations among them and from a constructed graph. | A list of cited works alone cannot identify co-citation links. | An edge joined two works cited together in an article. | C14 C53 |
| T154 | 直观性 | clarity or ease of interpretation | Use for display legibility or interpretation under the evidence given. | A layout change cannot establish greater objectivity. | We adjusted the spacing to improve readability. | C38 |
| T155 | 伦理审查 | ethics review, approval or exemption | State the documented decision, its issuer and any identifier as supplied. | An exemption, an approval and a consent waiver are separate facts. | The statement records the committee’s decision. | C41 |
| T156 | 知情同意 | informed consent | Use only when the documentation supports that procedure and scope. | Willingness to be contacted alone establishes a narrower permission. | Participants gave informed consent for the interview. | C41 |
| T157 | 数据可用性 | data availability | Reproduce access conditions, restrictions and repository status faithfully. | “Available on request” creates a commitment if it was never authorized. | Access requires approval from the archive. | C41 C60 |
| T158 | 作者贡献 | author contributions | Attribute only contributions reported for the named person. | Routine boilerplate may assign work or approval that was never documented. | One author drafted the questionnaire and another piloted it. | C41 C59 |
| T159 | 已修改 | we revised or we clarified | Use only for an edit confirmed in the revised manuscript. | A proposed change cannot be described as completed. | We clarified the denominator in the note to Table 2. | L21 L22 |
| T160 | 原已说明 | the original text stated | Distinguish an existing detail from a new clarification. | A reviewer’s question does not prove the information was absent. | The original Methods specified the dates. The revision repeats them in the caption. | C56 L21 L22 |
| T179 | 文献综述 | literature review or systematic review | Use the authors’ stated review type and the methods they actually describe. | A database search alone does not establish a systematic review. | We reviewed prior studies of travel diaries. | L20 C59 |
| T180 | 关键词 | keywords or search terms | Use keywords for assigned descriptors and search terms for expressions used to query a source. | Author keywords, database indexing terms and query strings can differ. | We compared author keywords with terms used in the search. | C16 C30 |

| ID | 中文 | Task | Possible structure | Why it works | Check first | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| S10 | 图表说明 | Introduce a current display | Figure [number] shows [quantity] by [group]. | The subject provides a locator and the verb names what can be seen. | Preserve the correct panel letter and scale. | C10 C53 |
| S44 | 多面板图注 | Match panels to their encodings | (A) [Outcome, unit and sample]. (B) [Comparison and reference]. [Symbols] indicate [quantity]. | Readers can interpret each panel without guessing what visual elements mean. | Do not define an interval, marker or color from appearance alone. | C53 L17 |
| S45 | 筛选流程 | Name records, reports and studies | We screened [records] and assessed [reports] for eligibility. The included reports described [studies]. | The nouns change as the review moves through its stages. | Preserve missing reports, duplicates and distinct reasons for exclusion when provided. | L20 |
| S46 | 给作者的问题 | Ask one answerable question | [Location A] gives [value A] for [quantity], while [location B] gives [value B]. Which applies to [analysis]? | A bounded query avoids asking the author to recheck everything. | First verify that the two passages describe the same population, time and statistic. | C56 C49 |
| S47 | 回复审稿人 | Connect a reply to a verified change | [Direct answer]. We revised [location] to clarify [specific point]. | The response makes the action verifiable. | Use the past tense only for changes actually made. Supply line numbers only when verified. | L21 L22 |
| S48 | 未采纳建议 | Explain a supported decision | We retained [choice] because [reason]. [Existing or confirmed clarification and location]. | A specific rationale is more useful than a blanket defense. | Avoid inventing new analyses, edits or reasons to make a reply sound cooperative. | L21 L22 |
