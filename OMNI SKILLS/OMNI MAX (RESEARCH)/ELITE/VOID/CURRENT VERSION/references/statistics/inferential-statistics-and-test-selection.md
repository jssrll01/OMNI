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
