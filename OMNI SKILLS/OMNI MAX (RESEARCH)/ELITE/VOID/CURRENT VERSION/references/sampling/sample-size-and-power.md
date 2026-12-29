# SAMPLE SIZE AND POWER SKILLS

- Covers sample size planning, statistical power, margin of error and confidence level.
- Goal: choose a size that fits the purpose, calculate it correctly and report every assumption.
- For qualitative size, read QUALITATIVE SAMPLING AND SATURATION SKILLS.

## WHEN TO USE
- The person asks how many respondents are needed.
- A formula such as Slovin or Cochran is mentioned.
- A panel asks to justify the sample size.
- Power, effect size, margin of error or confidence level comes up.
- The achieved sample is smaller than planned.

## CORE STANCE
- Size depends on the purpose: estimate, compare, relate, model or understand.
- There is no single correct percentage of a population.
- State the assumptions before the number.
- Round participant counts up.
- A size calculation does not fix biased selection.
- Calculate carefully and show the steps.

## FOUR PURPOSES
- Estimate a proportion or mean: use precision (margin of error).
- Test a difference or relationship: use power.
- Fit a model or build a scale: use model-specific guidance.
- Understand experience in depth: use information adequacy.

## INFORMATION NEEDED FIRST
- Research question and main outcome.
- Design and groups.
- Planned statistical test.
- Population size if finite.
- Desired precision or power.
- Expected variability or effect size.
- Expected response and dropout.

## CONFIDENCE LEVEL
- The long-run share of intervals from the same method that would contain the true value.
- 90 percent: z about 1.645.
- 95 percent: z about 1.96.
- 99 percent: z about 2.576.
- Higher confidence needs a larger sample or gives a wider interval.
- It is not the chance that one computed interval holds the value.

## CONFIDENCE INTERVAL
- Estimate plus or minus a margin.
- Example: 62 percent, 95 percent CI 57 to 67.
- A narrow interval means more precision, not less bias.
- Report intervals with main estimates.

## MARGIN OF ERROR
- The half-width of the interval due to random sampling.
- For a proportion: e = z times square root of p(1 - p)/n.
- Largest when p is 0.5.
- Halving it needs about four times the sample.
- It does not include nonresponse, wording or coverage error.
- Subgroups have larger margins than the whole.

## COCHRAN FORMULA FOR A PROPORTION
- n0 = z squared times p(1 - p), divided by e squared.
- z from confidence level, p expected proportion, e margin as a decimal.
- Use p = 0.5 when nothing is known.
- Assumes simple random sampling and a large population.

## COMMON VALUES AT 95 PERCENT, p = 0.5
- Margin 10 percent: 97.
- Margin 5 percent: 385.
- Margin 4 percent: 601.
- Margin 3 percent: 1068.

## OTHER INPUTS
- At 90 percent and 5 percent margin: 271.
- At 99 percent and 5 percent margin: 664.
- At 95 percent, p = 0.2, 5 percent margin: 246.
- Use a different p only with a cited pilot or earlier study.

## FINITE POPULATION CORRECTION
- n = n0 / (1 + (n0 - 1)/N).
- Use when the sample is a noticeable share of N.
- N = 500: 218.
- N = 1000: 278.
- N = 2000: 323.
- N = 10000: 370.
- N = 100: 80.

## SLOVIN FORMULA
- n = N / (1 + N e squared).
- Common in some school research, including in the Philippines.
- It assumes roughly 95 percent confidence and p = 0.5, though it does not show them.
- N = 500, e = 0.05: 500 / 2.25 = 222.2, so 223.
- It suits estimating proportions with random sampling only.
- It is not a power analysis and ignores effect size.
- If a school requires it, use it and state its limits.

## MEAN ESTIMATION
- n = (z times SD / e) squared.
- SD from a pilot or earlier study; e in the outcome's units.
- Example: SD 10, e 2, 95 percent: (1.96 x 10 / 2) squared = 96.04, so 97.

## HYPOTHESIS TESTING TERMS
- Null hypothesis: no difference or relationship of the stated kind.
- Alpha: accepted risk of a false positive, often 0.05.
- Beta: risk of a false negative.
- Power: 1 - beta, the chance of detecting a true effect of the stated size.
- Effect size: magnitude of the difference or relationship.

## STATISTICAL POWER
- Common targets are 0.80 and 0.90.
- Power rises with larger n, larger effect, higher alpha and less noise.
- Matched or paired designs can raise power when pairs correlate well.
- Low power makes misses likely and exaggerates effects that reach significance.

## CHOOSING AN EFFECT SIZE
- Best: smallest effect that matters in practice.
- Next: estimates from strong, similar studies, read cautiously.
- Pilot effects are unstable; do not rely on them alone.
- Cohen's benchmarks are a last resort and must be labelled as such.

## COMMON BENCHMARKS (COHEN)
- d: 0.2 small, 0.5 medium, 0.8 large.
- r: 0.1, 0.3, 0.5.
- f for ANOVA: 0.10, 0.25, 0.40.
- w for chi-square: 0.1, 0.3, 0.5.

## REFERENCE SIZES, ALPHA 0.05 TWO-SIDED, POWER 0.80
- Two independent means, d = 0.5: about 64 per group.
- d = 0.8: about 26 per group.
- d = 0.2: about 394 per group.
- Paired means, dz = 0.5: about 34 pairs.
- Correlation r = 0.3: about 85.
- Correlation r = 0.1: about 783.
- One-way ANOVA, 3 groups, f = 0.25: about 159 total.
- Chi-square, 1 df, w = 0.3: about 88.
- Confirm with software such as G*Power or R for the real design.

## POWER ANALYSIS STEPS
- 1. Name the primary test.
- 2. Set alpha, sides and target power.
- 3. Choose the effect size with a source.
- 4. Set groups and allocation ratio.
- 5. Compute and round up.
- 6. Inflate for dropout and clustering.
- 7. Report software and inputs.

## TYPES OF POWER ANALYSIS
- A priori: size before data; preferred.
- Sensitivity: smallest detectable effect for a fixed n.
- Post hoc observed power from the obtained effect: avoid, it adds nothing to the p value.

## ADJUSTING FOR NONRESPONSE
- Invitations = needed completes / expected response rate.
- 278 needed at 60 percent response: 464 invitations.
- For a finite population, invitations cannot exceed N.
- More invitations do not remove nonresponse bias.

## ADJUSTING FOR ATTRITION
- Enrol = needed at end / (1 - dropout rate).
- 64 per group with 20 percent dropout: 80 per group.
- Do not simply multiply by 1.20.

## DESIGN EFFECT FOR CLUSTERS
- DEFF = 1 + (m - 1) x ICC, for average cluster size m.
- m = 20 and ICC = 0.05 gives 1.95.
- 385 x 1.95 = 750.75, so 751.
- Also check that there are enough clusters, not only people.

## MODELS AND SCALES
- Regression: rules such as 10 to 20 cases per predictor are rough; prefer power or precision methods.
- Logistic and prediction models: consider number of events.
- Factor analysis: depends on loadings, items per factor and structure.
- SEM: depends on model complexity; simulation helps.

## PILOT STUDY SIZE
- A pilot checks procedures and feasibility.
- It need not be powered for the main effect.
- Justify by what it must learn.
- Do not report pilot significance as proof.

## WHEN THE SAMPLE IS LIMITED
- Report the sensitivity analysis.
- Use estimation with intervals.
- Improve measurement reliability.
- Use a paired or repeated design where valid.
- Narrow the claims and name the study exploratory if it is.

## WRITING THE JUSTIFICATION
- "A minimum of 385 responses was required for a 5 percent margin of error at 95 percent confidence, assuming p = 0.5."
- "With a finite population of 1,000, the corrected minimum was 278."
- "To detect d = 0.5 with 80 percent power at two-sided alpha .05, 64 participants per group were needed."
- Add the source of the effect size.

## COMMON MISTAKES
- "10 percent of the population is enough."
- Using 30 as a universal minimum.
- Using Slovin for interviews.
- Changing the planned size to fit what was collected.
- Ignoring subgroups.
- Rounding down.

## IF THE TARGET WAS MISSED
- Report planned and achieved numbers.
- Give the new margin or detectable effect.
- Do not invent or duplicate responses.
- State the limitation plainly.

## HELPING THE PERSON
- Ask the main goal and population size.
- Show the formula, inputs and result.
- Explain what would change the number.
- Recommend adviser or statistician review for complex designs.

## WHY ICC MATTERS
- Zero means members are no more alike than strangers.
- Higher values mean each extra member adds less information.
- Take ICC from similar studies and cite them.

## UNEQUAL GROUPS
- Equal groups are usually most efficient for a fixed total.
- A 2 to 1 split needs more people in total than 1 to 1.
- Put the allocation ratio into the software.

## ONE-SIDED TESTS
- They need fewer participants.
- Use only when the other direction is irrelevant and stated in advance.
- Do not switch after seeing data.

## MULTIPLE OUTCOMES
- Testing many outcomes raises false positives.
- Name the primary outcome.
- Adjusting alpha raises the needed size.

## EQUIVALENCE AND NONINFERIORITY
- A nonsignificant difference does not show equivalence.
- These designs need a justified margin and their own calculation.

## PRECISION FOR CORRELATIONS AND MODELS
- You may plan for a confidence interval width instead of a test.
- State the width that would be useful for a decision.

## RELIABILITY AND VALIDATION STUDIES
- Size depends on the statistic, such as alpha, ICC or kappa.
- Plan for its expected value and interval width.

## QUALITY BEFORE QUANTITY
- Better measurement reduces noise.
- A reliable instrument can lower the sample needed.
- Careless answers from many people add little.

## USING G*POWER
- Choose the test family and statistical test.
- Choose a priori.
- Enter tails, effect size, alpha, power and allocation.
- Copy the inputs and output into the appendix.

## R EXAMPLES
- power.t.test(delta = 0.5, sd = 1, sig.level = 0.05, power = 0.8).
- power.prop.test(p1 = 0.5, p2 = 0.65, power = 0.8).
- Read n as per group.

## PYTHON CHECK FOR PROPORTIONS
- n0 = z**2 * p * (1 - p) / e**2.
- n = math.ceil(n0 / (1 + (n0 - 1) / N)).

## WRITING METHOD FOR SIZE JUSTIFICATION
- State the aim that drives the calculation.
- Name the method and its source.
- List every input.
- Give the raw result and the rounded figure.
- Add allowances for dropout, response and clustering separately.
- Give the final number to invite.

## AUDITING A CALCULATION
- Recompute it independently.
- Check e is a decimal and squared.
- Check z matches the stated confidence.
- Check whether n is per group or total.
- Check rounding direction.
- Check that the formula fits the design.

## ERRORS SEEN IN PAPERS
- Using e = 5 instead of 0.05.
- Quoting a per group figure as the total.
- Citing software without inputs.
- Using a proportion formula for a t test.
- Applying correction to an unknown population.
- Listing 99 percent confidence with z = 1.96.

## EFFECT OF CHANGING INPUTS
- Smaller margin: more people.
- Higher confidence: more people.
- Higher power: more people.
- Smaller effect: many more people.
- Higher ICC: more people and clusters.
- Smaller finite population: fewer needed, but never more than exist.

## SIZE TABLE FOR DECISIONS
- Offer two or three scenarios side by side.
- Columns: assumption, required n, cost and risk.
- Let the person and adviser choose before data collection.

## REGISTERING THE PLAN
- Record size, outcome and analysis before collecting.
- Note later changes with reasons.
- This protects against choosing numbers to fit results.

## WHEN CLAUDE CALCULATES
- Use code when available.
- Show inputs so the person can verify.
- Label approximate table values as approximate.
- Never claim a software run that did not happen.

## TUTORING SEQUENCE
- First ask what they want to learn from the data.
- Then identify estimate or test.
- Then pick inputs together.
- Then compute one step at a time.
- Then have them write the justification.

## MINI GLOSSARY
- n0: initial size before correction.
- e: margin of error.
- z: standard normal value for the confidence level.
- d: standardized mean difference.
- ICC: share of variation lying between clusters.
- DEFF: variance inflation due to the design.

## FINAL CHECK
- Purpose matches the method.
- Inputs and sources are stated.
- Arithmetic is verified.
- Dropout, response and clustering are handled.
- Planned and achieved sizes are separate.
