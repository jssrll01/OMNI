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

## WORKED EXAMPLE: LARGE POPULATION
- z = 1.96, p = 0.5, e = 0.05.
- z squared = 3.8416; times 0.25 = 0.9604.
- 0.9604 / 0.0025 = 384.16.
- Round up: 385.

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

## PRACTICE QUESTIONS
- What happens to n if the margin is halved? About four times larger.
- Does 95 percent confidence remove bias? No.
- What is power? Chance of detecting the stated true effect.
- Ask the person to compute one case and check each step.

## WORKED EXAMPLE: FINITE POPULATION IN FULL
- N = 640, 95 percent confidence, 5 percent margin, p = 0.5.
- n0 = 384.16.
- (n0 - 1)/N = 383.16/640 = 0.5987.
- n = 384.16/1.5987 = 240.3.
- Round up: 241.
- Invitations at 80 percent response: 241/0.80 = 301.25, so 302.

## WORKED EXAMPLE: SLOVIN COMPARISON
- N = 640, e = 0.05.
- 640/(1 + 640 x 0.0025) = 640/2.6 = 246.2, so 247.
- It differs a little from Cochran with correction (241).
- Report one method chosen in advance, not the smaller one after the fact.

## WORKED EXAMPLE: MARGIN FROM ACHIEVED SIZE
- n = 200, p = 0.5, large population.
- Standard error = square root of 0.25/200 = 0.03536.
- Margin = 1.96 x 0.03536 = 0.0693, about 6.9 points.
- With nonrandom selection, do not report this as population precision.

## WORKED EXAMPLE: SUBGROUP PRECISION
- Total n = 385 gives about 5 points.
- A subgroup of 97 gives about 10 points.
- Plan the smallest group you must report.

## WORKED EXAMPLE: DIFFERENCE BETWEEN TWO GROUPS
- Aim: detect d = 0.5 between two teaching methods.
- Power 0.80, alpha 0.05 two-sided: 64 per group.
- Expected dropout 15 percent: 64/0.85 = 75.3, so 76 per group.
- Total enrollment: 152.

## WORKED EXAMPLE: CLUSTERED INTERVENTION
- Individual-level need: 128 total.
- Classes of 30, ICC 0.10: DEFF = 1 + 29 x 0.10 = 3.9.
- 128 x 3.9 = 499.2, so 500 students.
- About 17 classes, rounded to an even 18 to balance two arms.
- Small numbers of clusters need further correction; consult a statistician.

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

## QUESTIONS A PANEL MAY ASK
- Why this formula?
- Why 5 percent?
- Where did the effect size come from?
- What if fewer respond?

## MODEL ANSWERS
- "The aim is to estimate proportions, so a precision formula was used."
- "A 5 point margin is adequate for the planned decision."
- "The effect is the smallest difference considered useful by [basis]."
- "We will report achieved precision and the limitation."

## SCENARIO: ADVISER INSISTS ON 100
- Compute what 100 can do: about 9.8 points margin for a large population.
- Present the trade-off and let them decide.

## SCENARIO: POPULATION IS 45
- Invite all 45.
- Do not apply a formula only to remove people.
- Report response and avoid heavy inference.

## SCENARIO: CAPSTONE USABILITY TEST
- A few users per distinct group can reveal many problems.
- Such testing does not estimate satisfaction in a population.
- Match size to the claim.

## SCENARIO

PERSON WANTS POWER AFTER NO SIGNIFICANCE
- Offer the confidence interval and a sensitivity analysis.
- Explain that observed power restates the p value.

## PRACTICE PROBLEMS WITH ANSWERS
- N = 1000, 5 percent, 95 percent, p = 0.5: 278.
- Need 150 completes at 50 percent response: 300 invitations.
- Need 90 at end with 10 percent dropout: 100.
- DEFF for m = 11, ICC = 0.02: 1.2.
- Give the steps before the answer when tutoring.

## WRITING METHOD FOR SIZE JUSTIFICATION
- State the aim that drives the calculation.
- Name the method and its source.
- List every input.
- Give the raw result and the rounded figure.
- Add allowances for dropout, response and clustering separately.
- Give the final number to invite.

## MODEL PARAGRAPH (FILL ALL BRACKETS)
- "The primary aim was to [aim]."
- "Sample size was computed using [method] with [inputs]."
- "The minimum was [n]."
- "Allowing for [rate] nonresponse, [invitations] were invited."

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

## REPORTING CHECKLIST
- Primary outcome.
- Method or software with version if known.
- All inputs and their sources.
- Per group and total numbers.
- Allowances applied.
- Planned, invited, enrolled and analysed counts.

## SCENARIO: NO PRIOR STUDY FOR EFFECT SIZE
- Ask what difference would change a decision.
- Convert it using a reasonable SD from records or a pilot.
- Show results for a smaller and larger effect too.

## SCENARIO: TWO OBJECTIVES, TWO SIZES
- Calculate both.
- Use the larger if feasible.
- Otherwise label the weaker objective exploratory.

## SCENARIO: MONEY ALLOWS ONLY 60
- State what 60 can detect or estimate.
- Ask whether that answers a useful question.
- Redesign if it does not.

## LAST WORD TO THE PERSON
- Give the number, the main assumption and what would change it.
- Ask them to confirm the population count.
- Recommend checking complex designs with a statistician.

## RELATED FILES
- SAMPLING FOUNDATIONS SKILLS.
- PROBABILITY SAMPLING SKILLS.
- RECRUITMENT AND SAMPLE QUALITY SKILLS.
