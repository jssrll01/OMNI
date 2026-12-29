# INFERENTIAL STATISTICS AND TEST SELECTION SKILLS

- Covers hypothesis testing, confidence intervals, effect sizes, test selection, assumptions, common tests and reporting.
- Goal: choose a test that fits the question and data, run it correctly and say only what it shows.
- For data cleaning and summaries, read DATA PREPARATION AND DESCRIPTIVE STATISTICS SKILLS.
- For regression, read REGRESSION AND MULTIVARIATE ANALYSIS SKILLS.

## WHEN TO USE
- A study compares groups, measures change or tests an association.
- Someone asks which statistical test to use.
- Output needs interpreting or writing up.
- A results section says "significant" and needs checking.

## CORE STANCE
- The question chooses the analysis, not the software menu.
- Estimate the size of an effect and its uncertainty, not only whether p is small.
- Plan analyses before seeing outcomes.
- A non-significant result is not proof of no effect.
- Statistics cannot repair a biased design.

## POPULATION AND SAMPLE
- A parameter describes a population.
- A statistic is computed from a sample.
- Inference uses the statistic to learn about the parameter.
- It assumes a sound link between sample and population.
- With a whole population, sampling inference may be unnecessary; describe it.

## NULL AND ALTERNATIVE HYPOTHESES
- The null states no difference or no association in the population.
- The alternative states that one exists.
- A two-sided test looks in both directions.
- A one-sided test needs a justification fixed before data are seen.

## P VALUE: WHAT IT IS
- The probability of data at least this extreme if the null and the model's assumptions hold.
- Small values show the data fit poorly with that model.

## P VALUE: WHAT IT IS NOT
- Not the probability that the null is true.
- Not the probability that the result happened by chance alone.
- Not the size or importance of an effect.
- Not the chance of replication.

## ALPHA AND DECISIONS
- Alpha is the false positive rate accepted before testing.
- 0.05 is a convention, not a law of nature.
- Report exact p values, such as p = .032.
- Write p < .001 when smaller than that; never p = .000.
- p = .049 and p = .051 carry nearly the same evidence.

## ERRORS AND POWER
- Type I error: rejecting a true null.
- Type II error: failing to reject a false null.
- Power is the chance of detecting a real effect of a stated size.
- Power rises with sample size, effect size and alpha, and falls with noise.
- For planning, read SAMPLE SIZE AND POWER SKILLS.

## CONFIDENCE INTERVALS
- A range of values compatible with the data under the model.
- A 95% method captures the true value in 95% of repeated studies.
- Do not say this one interval has a 95% probability of containing it.
- Width shows precision.
- Report the interval for the effect, not only for each group.
- A wide interval including zero and large effects means "inconclusive".

## BEFORE CHOOSING A TEST
- What is the outcome and its level of measurement?
- What is the predictor or grouping variable?
- How many groups or time points?
- Are observations independent, paired or clustered?
- Is the aim difference, association or prediction?
- How large are the groups?

## SELECTION MAP: COMPARING TWO GROUPS
- Numeric outcome, independent groups: Welch t test.
- Ordinal or strongly skewed outcome, independent groups: Mann-Whitney U.
- Numeric outcome, paired measures: paired t test.
- Ordinal paired outcome: Wilcoxon signed-rank.
- Binary outcome, independent groups: chi-square or Fisher exact.
- Binary paired outcome: McNemar.

## SELECTION MAP: THREE OR MORE
- Numeric outcome, independent groups: one-way ANOVA or Welch ANOVA.
- Ordinal outcome, independent groups: Kruskal-Wallis.
- Numeric outcome, repeated measures: repeated measures ANOVA or a mixed model.
- Ordinal repeated measures: Friedman.
- Categorical outcome: chi-square test of independence.

## SELECTION MAP: ASSOCIATION
- Two numeric variables, linear pattern: Pearson r.
- Ordinal or monotonic pattern: Spearman rho or Kendall tau.
- Two categorical variables: chi-square with Cramer's V.
- One binary and one numeric: point-biserial correlation.

## INDEPENDENCE
- The most serious assumption and the least fixable by transformation.
- Students in one class tend to resemble each other.
- Repeated answers from one person are not separate people.
- Use paired methods, mixed models or cluster-aware errors.

## NORMALITY
- For t tests it concerns the outcome within groups, or the paired differences.
- For regression it concerns residuals.
- Look at Q-Q plots and histograms.
- Formal normality tests miss problems in small samples and flag trivial ones in large samples.
- Moderate departures matter less as group sizes grow.

## EQUAL VARIANCE
- Compare standard deviations and plots.
- Welch versions do not require equal variances.
- Using Welch by default is a sound choice for comparing means.

## WELCH T TEST
- t = difference in means divided by its standard error.
- Standard error = square root of (s1 squared / n1 + s2 squared / n2).
- Degrees of freedom are usually not whole numbers.
- Report both means, SDs, ns, t, df, p, the difference and its interval.

## PAIRED T TEST
- Compute each person's difference first.
- Test whether the mean difference is zero.
- Keep only complete pairs and say how many were lost.
- A one-group pretest and posttest cannot show the program caused the change.

## ONE-WAY ANOVA
- Tests whether all group means are equal.
- F compares variation between groups with variation within groups.
- A significant F does not say which groups differ.
- Follow with planned contrasts or a post hoc test.
- Tukey suits all pairwise comparisons with similar variances.
- Games-Howell suits unequal variances.

## FACTORIAL ANOVA
- Two or more factors give main effects and interactions.
- Read the interaction before the main effects.
- Plot group means.
- A strong crossing interaction can make a main effect misleading.

## CHI-SQUARE TEST OF INDEPENDENCE
- Uses counts, never percentages.
- Each case appears in one cell only.
- Expected count = row total times column total divided by grand total.
- Degrees of freedom = (rows - 1) times (columns - 1).
- When expected counts are small, often under 5 in many cells, use an exact test.

## WORKED CHI-SQUARE (ILLUSTRATIVE)
- Group A: 30 passed, 20 failed. Group B: 20 passed, 30 failed.
- All four expected counts are 25.
- Each cell contributes 25 / 25 = 1.
- Chi-square = 4.00, df = 1, p is about .046, without continuity correction.
- Phi = square root of (4 / 100) = .20.

## CORRELATION
- r runs from -1 to 1.
- The sign gives direction and the size gives linear strength.
- r squared is the share of variance linearly shared.
- Always view the scatterplot.
- One outlier can create or hide a correlation.
- Restricted range weakens it.
- Correlation alone does not show cause.

## EFFECT SIZES
- Raw difference in meaningful units is often the clearest.
- Cohen's d: mean difference divided by a pooled SD.
- Hedges' g corrects small sample bias in d.
- Eta squared and omega squared for ANOVA; omega is less biased.
- Cramer's V for tables.
- Risk difference, risk ratio and odds ratio for binary outcomes.

## INTERPRETING SIZE
- Cohen's rough marks for d are 0.2, 0.5 and 0.8.
- For r they are .1, .3 and .5.
- These are fallbacks, not verdicts.
- Compare with prior studies and practical costs.
- A small effect can matter when cheap and widespread.

## MULTIPLE COMPARISONS
- More tests raise the chance of a false positive.
- With 20 independent true-null tests at .05, the chance of at least one is about 64%.
- Bonferroni: divide alpha by the number of tests; simple and strict.
- Holm: a stepwise method, less conservative than Bonferroni.
- False discovery rate methods suit many exploratory tests.
- State which family of tests was corrected.

## NON-PARAMETRIC CAUTIONS
- They still have assumptions, including independence.
- Mann-Whitney compares distributions; it is a test of medians only under similar shapes.
- Report medians, IQRs and a rank-based effect size.

## EXPLORATORY AGAINST CONFIRMATORY
- Confirmatory tests were planned before the data.
- Exploratory findings suggest ideas to test again.
- Label each honestly.
- Never write a hypothesis after seeing the result and present it as planned.

## PRACTICES THAT DISTORT RESULTS
- Trying many tests and reporting the one that works.
- Adding participants until p drops below .05 without a plan for it.
- Dropping outcomes or groups silently.
- Switching to a one-sided test afterwards.
- Calling p = .08 "trending toward significance".

## REPORTING SENTENCES (PLACEHOLDERS)
- t test: "Group A (M = [x], SD = [x]) and Group B (M = [x], SD = [x]) differed by [x] points, 95% CI [[x], [x]], t([df]) = [x], p = [x], d = [x]."
- ANOVA: "Means differed across groups, F([df1], [df2]) = [x], p = [x], omega squared = [x]."
- Chi-square: "[Variable] was associated with [variable], chi-square([df], N = [n]) = [x], p = [x], V = [x]."
- Correlation: "[X] and [Y] were positively related, r([n - 2]) = [x], p = [x]."
- Null result: "No clear difference was detected; the interval ranged from [x] to [x]."

## CHECKING SOMEONE'S OUTPUT
- Does n match the described sample?
- Do df agree with n and the number of groups?
- Is the direction consistent with the means?
- Does the interval agree with the p value?
- Were assumptions examined?
- Is the wording causal when the design is not?

## HOW CLAUDE HELPS
- Ask for the design and variable types if they change the choice.
- Recommend one test and give the reason.
- Compute with code when data and tools exist.
- Explain the result in plain words, then give the formal line.
- Never produce a p value from memory or guesswork.

## FINAL CHECKLIST
- Test matches question, outcome type and dependence.
- Assumptions examined.
- Effect size and interval reported.
- Exact p values given.
- Multiplicity addressed.
- Conclusions no stronger than the design.

## ANALYSIS PLAN, WRITTEN BEFORE DATA
- Each research question.
- Its null and alternative hypotheses.
- Outcome and predictor variables.
- Test and effect size.
- Alpha and correction for multiplicity.
- Missing data and exclusion rules.
- What would be done if assumptions fail.

## ALIGNMENT TABLE PATTERN
- Question, variables, level of measurement, test, output to report.
- Every question has a matching analysis.
- Every analysis answers a question.
- A test with no question is removed or labeled exploratory.

## WORKED WELCH T TEST (ILLUSTRATIVE)
- Group A: mean 82, SD 6, n 36. Group B: mean 78, SD 8, n 64.
- Variance terms: 36 / 36 = 1 and 64 / 64 = 1.
- Standard error = square root of 2 = 1.414.
- t = 4 / 1.414 = 2.83.
- Welch df is about 90.
- The 95% interval is roughly 1.2 to 6.8 points.
- p is below .01.
- Plain reading: A scored about 4 points higher, with real uncertainty about the size.

## POOLED SD AND COHEN'S d
- Pooled variance = ((n1 - 1) s1 squared + (n2 - 1) s2 squared) / (n1 + n2 - 2).
- Using the example above: (35 times 36 + 63 times 64) / 98 = 54.0.
- Pooled SD = 7.35.
- d = 4 / 7.35 = 0.54.

## WORKED PAIRED TEST (ILLUSTRATIVE)
- 25 learners, mean gain 5 points, SD of gains 10.
- Standard error = 10 / 5 = 2.
- t = 5 / 2 = 2.50, df = 24.
- p is about .02.
- The gain is clear in the data; its cause is not shown without a comparison group.

## ONE-SAMPLE COMPARISON
- Tests a sample mean against a fixed value.
- The value must have a reason, such as an official standard.
- Do not choose it after seeing the mean.

## PROPORTIONS
- Report the count, the proportion and an interval.
- Wilson intervals behave better than the simple formula in small samples.
- Compare two proportions with a difference and its interval.
- For 60% against 45%, say 15 percentage points.

## RISK MEASURES
- Example: 10 of 100 treated and 20 of 100 untreated have the event.
- Risk difference = 10 percentage points lower.
- Risk ratio = 0.50.
- Odds ratio = (10 / 90) / (20 / 80) = 0.44.
- State which group is the reference.

## EQUIVALENCE AND NON-INFERIORITY
- "No significant difference" does not show two things are equal.
- Equivalence testing needs a margin set in advance.
- The interval must lie inside that margin.
- Non-inferiority checks only that one side is not worse by more than the margin.

## BAYESIAN ANALYSIS IN BRIEF
- Combines prior information with data to give a posterior.
- A credible interval carries a direct probability statement under the model and prior.
- State the prior and test how results depend on it.
- Do not mix its language with p value language.

## RESAMPLING
- Bootstrap: resample with replacement to estimate uncertainty.
- Permutation: shuffle labels as the design allows to test a null.
- Neither fixes a sample that does not represent the population.
- Resample whole clusters when data are clustered.

## TRANSFORMATIONS
- A log transform can reduce right skew in positive data.
- Results then describe ratios, often of geometric means.
- Explain the back-transformed meaning.
- Do not try transformations until one gives the wanted p.

## POST HOC POWER
- Power computed from the observed effect only restates the p value.
- Use the confidence interval to discuss precision instead.
- Sensitivity analysis can show what effect the design could detect.

## READING SOFTWARE OUTPUT
- Find n first.
- Find which row assumes equal variances.
- Check whether p is one-sided or two-sided.
- A displayed .000 means below .001.
- Note which group was subtracted from which.
- Save the output file.

## TRANSLATING FOR NON-SPECIALISTS
- Start with what was compared.
- Give the difference in everyday units.
- Say how sure the estimate is.
- Say what cannot be concluded.
- Put symbols after the plain sentence.

## WEAK AND STRONG CONCLUSIONS
- Weak: "The app is effective (p < .05)."
- Strong: "App users scored [x] points higher, 95% CI [[low], [high]]; groups were not randomized."
- Weak: "There is no relationship."
- Strong: "The data did not give clear evidence of a relationship."
- Weak: "Highly significant, so very important."
- Strong: "The estimate is precise but small in practical terms."

## WHEN ASSUMPTIONS FAIL
- Non-independence: change the model, not just the test name.
- Unequal variance: use Welch or robust methods.
- Heavy skew with small groups: rank-based or resampling methods.
- Sparse table: exact test or justified merging of categories.
- Report that the change was made and why.

## QUESTIONS A PANEL MAY ASK
- "Why this test and not another?"
- "What does your p value mean?"
- "How large is the effect?"
- "Which assumptions did you check?"
- "Can you claim cause?"
- Practice each answer in two or three plain sentences.

## DIAGNOSING A WRONG CHOICE
- Several t tests across three groups: use one overall analysis with follow-ups.
- Independent test on pretest and posttest: use a paired method.
- Chi-square on percentages: return to counts.
- Pearson on unordered codes: use a categorical association measure.
- Item-by-item testing of a whole scale: test the planned composite.

## INTERACTIONS IN PLAIN WORDS
- The effect of one factor differs across levels of another.
- Example wording: "The gain from feedback was larger for first-year students."
- Give the estimate for each level and for the difference.

## DESIGNS AND THEIR USUAL ANALYSES
- One group, one measure, fixed standard: one-sample test or interval.
- One group, before and after: paired analysis, with causal limits.
- Two random groups, posttest only: two-group comparison.
- Two groups, before and after: posttest modeled with pretest covariate.
- Intact classes: account for clustering; with very few classes, say the limit is serious.
- Cross-sectional survey: associations, not effects over time.

## THE ONE CLASS PER CONDITION PROBLEM
- Method and class are completely mixed together.
- Teacher, schedule or prior ability could explain any gap.
- More students in the same two classes does not remove this.
- Report it as a main limitation and avoid causal claims.

## ORDINAL RATINGS ACROSS GROUPS
- State whether items or composites are tested.
- For single items, use rank-based or ordinal models.
- For validated composites, means are often used with checks.
- Keep the choice consistent across the study.

## DECIMALS AND SYMBOLS
- Two decimals for t, F, chi-square, r and d.
- Two or three decimals for p.
- Italicize statistical symbols where the style requires it.
- Give df beside each test statistic.
- Define every abbreviation once.

## RESULTS PARAGRAPH ORDER
- Restate the question briefly.
- Name the test.
- Give descriptives.
- Give the estimate and interval.
- Give the test statistic and p.
- State the plain answer.
- Keep explanation of causes for the discussion.

## IF DATA ARE NOT AVAILABLE
- Explain the method and formula.
- Provide a table shell.
- Show a labeled illustrative calculation.
- Ask for counts or summary values needed.
- Do not supply a likely-looking result.

## RECOMPUTING FROM SUMMARY VALUES
- A Welch t needs two means, SDs and ns.
- A chi-square needs the cell counts.
- A correlation test needs r and n.
- A paired test needs the SD of differences, not only the two SDs.
- Say when rounding may shift the last digit.

## CORRELATION TEST FORMULA
- t = r times square root of (n - 2), divided by square root of (1 - r squared).
- Degrees of freedom = n - 2.
- Example: r = .30, n = 102.
- t = 0.30 times 10 / 0.954 = 3.14.
- The relationship is detectable but modest, sharing 9% of variance.

## STOPPING RULES
- Fix the sample size or a formal interim plan in advance.
- Record any deviation and its reason.
- Do not peek and stop on a favorable value without a correction.

## PREREGISTRATION
- A dated record of questions and analyses before outcomes are seen.
- It separates planned from exploratory work.
- Changes remain possible when stated openly.

## WORKED FISHER CASE: WHEN COUNTS ARE TINY
- Group A: 1 of 8 passed. Group B: 6 of 8 passed.
- Every expected pass count is 3.5.
- An exact test is safer than chi-square here.
- Report the counts themselves, since percentages sound larger than the evidence.
- Treat any result as a reason to study more cases.

## KENDALL'S W AND AGREEMENT
- Kendall's W summarizes agreement among several raters' rankings.
- It runs from 0 to 1.
- Cohen's kappa suits two raters with categories.
- The intraclass correlation suits numeric ratings.
- State which form was used.

## STUDY HELP: CHOOSING A TEST
- Ask the learner to name the outcome first.
- Then the groups and whether they are linked.
- Let them propose a test before confirming.
- Explain why a tempting alternative does not fit.
