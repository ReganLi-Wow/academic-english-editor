# Checking facts after editing

Use this for numerical passages, method descriptions, captions, extensive cuts and author-approved factual changes. Check only the material and dependencies in scope. The checks guide editing. They neither request new analyses nor establish scientific validity.

## Read the claim twice

First read the revised passage as English. Then compare the source and revision with attention to the nouns and relationships, even when the same numbers occur in both. For a difficult result, identify the following items privately or show them as a short audit if requested.

| Item | Question | Example of a hidden change |
| --- | --- | --- |
| Unit and population | What is counted, and who contributes? | 84 entries from 61 people becomes 84 people. |
| Measurement | Which property, scale, threshold and direction are defined? | A decrease in error becomes a decrease in accuracy. |
| Time | Which dates form the input, follow-up and comparison? | “Received in June” becomes “sent in June”. |
| Reference | Which group is the baseline, and which subtraction or ratio was used? | An A minus B estimate is reported as B minus A. |
| Evidence | Observed, estimated, hypothesized, proposed or independently checked? | A split by date is recast as a guarantee about all inputs. |
| Scope and attribution | Who made this claim, about what subset and with what certainty? | A hypothesis from prior work becomes a result of this study. |

**A useful test** — State the strongest conclusion a reader could draw from the revision. If the source would not support it, restore the missing restriction. Also ask what firm observation has been weakened or lost. Overcaution can change a finding.

## Quantities that invite mistakes

The examples use fictional values. Use arithmetic here to check a statement. Do not silently calculate new publishable results, change rounding or alter an analysis without authorization.

| Source relationship | Faithful reading | Check |
| --- | --- | --- |
| 16% to 20% | Up 4 percentage points, or 25% relative to the starting value | 20 − 16 = 4. Relative change uses 4 / 16. A zero baseline cannot supply this ratio. |
| Total equals 1.4 times the positive reference | Total is 40% above that reference | Check “to” versus “by” and which quantity is multiplied. |
| 45 to 39 minutes | A decrease of 6 minutes | Avoid a double negative such as “fell by −6”. Preserve a signed estimate if the source reports one. |
| A minus B = −3 points, 95% CI −5 to −1 | A averaged 3 points lower than B, with the original signed contrast labeled | Reversing a contrast would require reversing signs and interval endpoints. Keep the source orientation unless a conversion was requested. |
| Risk ratio = 0.80 | The stated risk is 0.80 times the reference risk | Odds, risks and hazards use different measures. No absolute difference follows without baseline information. |
| 12 of 40 vs. 15 of 75 | Counts rise as the shares fall from 30% to 20% | Confirm that each numerator is nested in its own denominator. |
| r > 0.35 | The signed coefficient must exceed 0.35 | A coefficient of −0.60 fails here. It passes a rule based on absolute magnitude above 0.35. |
| Endpoint printed as 0.35 | The rounded display alone may conceal the side of the cutoff | Preserve strictness and ask for the unrounded value or written rule when it matters. |
| 10–14 days after enrollment | A window anchored on enrollment | Keep the dash, bounds, units and anchor. Check inclusivity if membership depends on it. |

### Statistical language

- Keep the estimate with its scale and interval. Distinguish SD, SE, variance, confidence intervals, prediction intervals, credible intervals and interquartile summaries. Verify whether a pair of quartiles or a width is reported. A plain ± sign does not identify its meaning.
- Keep raw and adjusted estimates separate. Distinguish adjustment for covariates, standardization, calibration and correction for multiple comparisons. Expand P, Q or q only from the current definition. Do not infer the adjustment family from typography.
- Preserve inequalities. An exact value cannot be inferred from a bound, and a rounded value does not authorize changing a cutoff. Keep the stated decision rule rather than installing a new default.
- A test of a difference and an equivalence test answer different questions. Preserve a genuine equivalence result with its bounds. A nonsignificant comparison by itself leaves a range of effects compatible with the data. An isolated P value cannot establish practical importance.
- A statistically significant within-group change in one group and a nonsignificant change in a second group do not establish a difference between those changes. Look for the direct comparison. Use the supplied result if present and avoid constructing one by inference.
- Check the scale of any plotted interval and whether higher means better. A score, an error and a rank may point in different directions. A ratio’s null value differs from the null value of a difference.
- Match the method to its task. Agreement, correlation, discrimination, calibration, stability, external evaluation and demonstrated usefulness can refer to separate analyses. An editing task cannot certify any of them.

For background see L13–L20, L24–L26 and L28 in the [reading guide](evidence.md). L30 motivates the checks for dependent wording below.

## Time, versions and dependence

**Dates.** Keep event time, logging time, release time and access time distinct. An input must be described in relation to when it was available if the source makes that distinction. A planned follow-up differs from median observed follow-up. A calendar span multiplied by the number of units is valid as exposure only under the right contribution assumptions.

**Grouped data.** Inspect the numerator, denominator, eligible set and time unit for each reported share. Avoid multiplying two marginal rates from different populations. A pool of items and a mean of group percentages can differ even without a calculation error. Categories may overlap. A link in an aggregate graphic cannot establish individual movement without linked observations.

**Changing results.** Use the latest approved fact and trace what else depends on it. Search for different verbal expressions of the same fact, including “the majority”, “twice as high”, “the largest group”, a rounded percentage, a superlative, a shortened caption or a response to a reviewer. Confirm every match by referent. Do not replace unrelated equal numbers.

### Worked consistency check

The author confirms that 46 of 100 eligible essays met a criterion, correcting an earlier value of 54. The following locations are supplied.

| Location | Existing wording | Decision |
| --- | --- | --- |
| Results | 54 of 100 eligible essays | Replace the approved numerator with 46 and retain the denominator. |
| Abstract | A majority met the criterion | “A majority” is no longer true. Report the confirmed count or proportion. |
| Figure caption | 54% of eligible essays | If the denominator and scope match and the change is authorized, use 46%. Flag the plotted value if the figure itself is outside scope. |
| Methods | A 54-item checklist | Leave the checklist length unchanged. |
| Supplement | 54% in the evening class | Verify the subgroup. There is no automatic reason to change this percentage. |

If the author has requested an audit only, return the decisions without modifying the text. Keep any affected but unseen files explicitly unverified.

## When the evidence conflicts

1. Check whether the two statements concern the same object, version, dataset, time, transformation and reference. A ratio and its reciprocal may be legitimate if the reference differs.
2. Inspect the supplied original display when possible. A copied minus sign, range dash, superscript, inequality or equation may disappear during extraction. A visible 28 can represent 2–8 after a missing glyph. Verify before calling a result erroneous.
3. If two sources genuinely disagree and no authoritative correction is supplied, cite both locations and ask a bounded question. Neither a fluent edit nor a majority of repeated mentions resolves the conflict.
4. Keep the unaffected writing usable. Do not create an average, pick the more favorable value, label an unresolved line as final, or hide the disagreement in vague prose.

A useful note might read “The Results give r = −0.42 for spring rainfall and yield, but the caption gives r = 0.42 for the same comparison. Which sign does the analysis support?” Where the task asks for plain translation alone, preserve the original sign at each location unless a correction is authorized.

## Optional local comparison

```sh
python -X utf8 scripts/compare_numbers.py source.txt revision.txt
python -X utf8 scripts/compare_numbers.py source.txt revision.txt --json
```

Use two explicitly selected UTF-8 plain-text excerpts. The helper counts occurrences of each numeric token, including selected adjacent labels. It normalizes some formatting, flags missing or added tokens and reports candidate line numbers. It cannot verify units in prose, swapped groups, translated number words, equations, exact meaning, or whether either source is correct. Grouped digits, list numbers, formula notation, citation markers and dates can require manual review.

For example, “A 18, B 26” and “A 26, B 18” contain the same numbers. The script will report no numeric differences even though the group assignments are reversed. Always reattach each value to its noun when comparing the two texts. A changed surface form can also be legitimate. See [the tool notes](../README.md).
