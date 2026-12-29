# APPRAISING DIAGNOSTIC REVIEW ECONOMIC AND PREDICTION STUDIES SKILLS

- Critical appraisal of diagnostic studies, systematic reviews, economic evaluations and prediction models.
- Goal: judge method, result and usefulness for these four specialized designs.
- For conducting reviews, read SYSTEMATIC REVIEW METHODS SKILLS.
- For regression theory, read REGRESSION AND MULTIVARIATE ANALYSIS SKILLS.

## DIAGNOSTIC: DEFINE THE TASK
- Name the index test, target condition and reference standard.
- State the role: screening, triage, replacement or add-on.
- Name the setting and the people who would be tested.

## DIAGNOSTIC: PARTICIPANTS
- Consecutive or random enrollment is preferred.
- Avoid contrasting severe cases with healthy controls.
- Inappropriate exclusions can inflate accuracy.
- Spectrum of disease affects sensitivity and specificity.

## DIAGNOSTIC: INDEX TEST
- Interpreted without knowing the reference result.
- Threshold chosen in advance.
- A threshold picked from the same data is optimistic.
- Procedure and operator training described.

## DIAGNOSTIC: REFERENCE STANDARD
- Likely to classify the condition correctly.
- Interpreted without knowing the index result.
- Must not include the index test itself (incorporation bias).

## DIAGNOSTIC: FLOW AND ANALYSIS
- Short, suitable interval between the tests.
- Everyone gets the same reference standard.
- Partial or differential verification distorts accuracy.
- Account for indeterminate and missing results.

## DIAGNOSTIC: MEASURES
- Sensitivity: positives among those with the condition.
- Specificity: negatives among those without it.
- Positive predictive value: condition present among positives.
- Negative predictive value: condition absent among negatives.
- Predictive values change with prevalence.
- Likelihood ratios update pretest odds.

## DIAGNOSTIC: FORMULAS
- Sensitivity = TP / (TP + FN).
- Specificity = TN / (TN + FP).
- PPV = TP / (TP + FP).
- NPV = TN / (TN + FN).
- LR+ = sensitivity / (1 - specificity).
- LR- = (1 - sensitivity) / specificity.

## DIAGNOSTIC: WORKED EXAMPLE (FICTIONAL)
- 1000 people, prevalence 2 percent, sensitivity 90, specificity 95.
- TP = 18, FN = 2, TN = 931, FP = 49.
- PPV = 18 / 67, about 27 percent.
- NPV = 931 / 933, about 99.8 percent.
- A good test can still give mostly false positives when disease is rare.

## DIAGNOSTIC: ROC AND THRESHOLDS
- AUC summarizes ranking across thresholds.
- It does not show errors at the threshold used.
- Choose thresholds by the harm of each error.

## DIAGNOSTIC: BEYOND ACCURACY
- Does testing change decisions and outcomes?
- Consider harms, cost, delay and acceptability.
- STARD guides reporting; QUADAS-3 guides bias and applicability.

## REVIEW: IS IT SYSTEMATIC
- A label is not enough.
- Look for a question, criteria, search, selection and appraisal.
- Decide whether another reader could repeat it.

## REVIEW: PROTOCOL
- Registered or published before screening.
- Deviations explained.
- Outcomes and analyses fixed in advance.

## REVIEW: SEARCH
- Several suitable databases.
- Full strategy shown.
- Registries, grey literature and reference lists.
- Unjustified language or date limits are a concern.
- Check how old the search is.

## REVIEW: SELECTION AND EXTRACTION
- Duplicate, independent screening where possible.
- Excluded full texts listed with reasons.
- Extraction checked for errors.
- Overlapping reports of one study counted once.

## REVIEW: APPRAISAL OF INCLUDED STUDIES
- Suitable risk-of-bias tool.
- Judgments used in interpretation, not only listed.
- Funding of included studies considered.

## REVIEW: SYNTHESIS
- Were studies similar enough to pool?
- Effect measure and model justified.
- Heterogeneity explored.
- Sensitivity analysis performed.
- Narrative synthesis uses a stated method, not vote counting.

## META-ANALYSIS READING
- Forest plot: direction, size, intervals and weights.
- I squared is the share of variation beyond chance, not its size.
- Tau squared estimates between-study variance.
- A prediction interval shows where a new setting's effect may lie.
- Random effects does not explain or remove heterogeneity.

## PUBLICATION BIAS
- Funnel asymmetry has several possible causes.
- Tests have low power with fewer than about 10 studies.
- Compare registrations with publications.
- Trim and fill is exploratory.

## REVIEW TOOLS
- AMSTAR 2 rates confidence in a review of interventions by critical weaknesses.
- ROBIS judges risk of bias in the review process.
- PRISMA 2020 guides reporting, not quality.
- Do not add item scores.

## UMBRELLA REVIEWS
- Check overlap of primary studies.
- Explain why reviews disagree.
- Note when newer trials are missing.

## ECONOMIC: TYPES
- Cost-minimization: equal effects, compare costs.
- Cost-effectiveness: cost per natural unit.
- Cost-utility: cost per quality-adjusted life year.
- Cost-benefit: both in money.
- Cost analysis without outcomes is a partial evaluation.

## ECONOMIC: FRAMING
- Question and alternatives, including realistic current practice.
- Perspective: payer, provider, family or society.
- Time horizon long enough to capture effects.
- Target population and setting.

## ECONOMIC: COSTS
- Identify, measure and value resources.
- Give currency and price year.
- Separate quantities from unit prices.
- Include start-up, training and downstream costs as relevant.

## ECONOMIC: OUTCOMES
- Evidence for effectiveness appraised itself.
- Utility values suit the population.
- A weak effect estimate makes a weak economic result.

## ECONOMIC: DISCOUNTING AND COMPARISON
- Discount future costs and effects at a stated rate.
- ICER = difference in cost / difference in effect.
- Identify dominated options.
- Compare with a justified threshold, which varies by country.

## ECONOMIC: UNCERTAINTY
- One-way, scenario and probabilistic sensitivity analysis.
- Acceptability curves show probability of value at thresholds.
- Test structural assumptions, not only numbers.

## ECONOMIC: MODELS AND INTERESTS
- Decision trees for short paths; Markov models for repeated states.
- Check inputs, sources and validation.
- Note funder and equity effects.
- CHEERS 2022 guides reporting; Drummond and CHEC checklists aid appraisal.

## ECONOMIC: WORKED EXAMPLE (FICTIONAL)
- Program A costs 500 and gains 10 points; B costs 800 and gains 16.
- ICER = 300 / 6 = 50 per extra point.
- Worth depends on what a point means and what else 50 could buy.

## PREDICTION: TYPE OF STUDY
- Development: builds a model.
- Internal validation: estimates optimism in the same data source.
- External validation: tests in new data.
- Updating: recalibrates or extends.
- Impact study: tests whether use improves outcomes.

## PREDICTION: DATA AND PARTICIPANTS
- Source suits the intended use.
- Eligibility matches the target users.
- Predictors are available at the moment of prediction.
- Outcome defined and assessed without knowing predictors.

## PREDICTION: SAMPLE AND PREDICTORS
- Enough outcome events for the model complexity.
- Events-per-variable rules of thumb are inadequate alone.
- Avoid univariable significance screening.
- Avoid needless splitting of continuous predictors.
- Handle missing data appropriately.

## PREDICTION: LEAKAGE
- Information from the future or the test set enters training.
- Preprocessing and feature selection must stay inside each fold.
- Records from one person must not cross training and testing.
- Suspect leakage when performance seems too good.

## PREDICTION: PERFORMANCE
- Discrimination: does it rank higher risk above lower?
- Calibration: do predicted risks match observed frequencies?
- Show a calibration plot, slope and intercept.
- Clinical or practical utility: decision curve analysis.
- Accuracy alone misleads with rare outcomes.

## PREDICTION: VALIDATION
- Bootstrap or cross-validation for optimism.
- Random data splitting wastes data and is weak in small samples.
- External validation across time and place.
- A validated model in one setting may fail in another.

## PREDICTION: FAIRNESS AND USE
- Check performance in relevant subgroups.
- Ask whether the outcome label carries past inequity.
- Full model and intended use should be reported.
- Monitor drift after deployment.

## PREDICTION TOOLS
- TRIPOD+AI guides reporting.
- PROBAST+AI assesses quality, risk of bias and applicability.
- QUIPS is for prognostic factor studies, not full models.

## OUTPUT FOR ALL FOUR
- Intended use.
- Main bias threats.
- Key numbers with uncertainty.
- Applicability.
- Verdict with reason and missing information.

## DIAGNOSTIC: COMPARING TWO TESTS
- Best when the same people get both, or are randomized between them.
- Indirect comparisons across studies can mislead.
- Report paired differences with intervals.

## DIAGNOSTIC: COMBINED TESTING
- Positive if either: sensitivity tends to rise, specificity to fall.
- Positive only if both: the reverse tends to happen.
- Test errors may be correlated, so do not assume independence.

## DIAGNOSTIC: REPRODUCIBILITY
- Do different operators get the same result?
- Note device, version and cutoff.

## DIAGNOSTIC: ODDS UPDATING
- Pretest odds = p / (1 - p).
- Post-test odds = pretest odds x likelihood ratio.
- Probability = odds / (1 + odds).

## DIAGNOSTIC META-ANALYSIS
- Sensitivity and specificity are linked.
- Bivariate or hierarchical summary ROC models are preferred.
- Look for threshold differences between studies.

## NETWORK META-ANALYSIS
- Compares several options using direct and indirect evidence.
- Check that effect modifiers are similarly spread across comparisons.
- Check agreement of direct and indirect results.
- Treatment rankings alone can mislead.

## INDIVIDUAL PARTICIPANT DATA
- Allows consistent definitions and subgroup work.
- Check which studies did not share data.

## LIVING REVIEWS
- Updated as evidence arrives.
- State the search frequency and last update.

## SCOPING AND RAPID REVIEWS
- Scoping maps evidence and usually does not pool effects.
- Rapid reviews cut steps; each shortcut should be stated.
- Do not fault a scoping review for lacking what its aim does not need.

## AMSTAR 2 CRITICAL AREAS IN PLAIN TERMS
- Protocol, search adequacy and justified exclusions.
- Risk-of-bias assessment and suitable synthesis.
- Bias considered in interpretation and publication bias examined.
- Check the official instrument for exact wording.

## ECONOMIC: BUDGET IMPACT
- Asks what adoption costs a particular budget.
- Different from value for money.
- Needs eligible numbers, uptake and time span.

## ECONOMIC: QALY BASICS
- QALYs = years lived x utility weight.
- Example: 4 years at 0.75 gives 3 QALYs.
- Weights carry value judgments that should be noted.

## ECONOMIC: NET MONETARY BENEFIT
- NMB = threshold x effect gained minus extra cost.
- Positive means value at that threshold.

## ECONOMIC: COST-EFFECTIVENESS PLANE
- More effective and cheaper dominates.
- Less effective and costlier is dominated.
- Negative ratios need the quadrant to be read.

## ECONOMIC: TRANSFER
- Prices, practice patterns and baseline risk differ.
- Recalculate with local inputs where possible.
- State currency conversion and year.

## PREDICTION: MODEL REPORT MUST SHOW
- Predictors and how each is coded.
- Intercept or baseline risk, not only odds ratios.
- Missing data handling.
- How someone could apply it.

## PREDICTION: SHRINKAGE
- Penalized methods reduce overfitting.
- They do not rescue very small samples.

## PREDICTION: CLASS IMBALANCE
- Resampling can distort predicted probabilities.
- Recheck calibration after any rebalancing.

## PREDICTION: MACHINE LEARNING CLAIMS
- Compare with a sensible simple baseline.
- Report tuning separately from testing.
- Explanations of feature importance are not causal effects.

## PREDICTION: WORKED NOTE (FICTIONAL)
- A dropout model reports 95 percent accuracy.
- Only 5 percent drop out, so predicting "stays" for all also gives 95 percent.
- Ask for sensitivity, precision, calibration and external testing.

## DECISION CURVE IN WORDS
- Choose threshold probabilities that reflect the tradeoff.
- Compare net benefit with treating all and treating none.
- Use only across sensible thresholds.

## WHEN THE DESIGN IS MIXED
- Appraise each component with its own criteria.
- A diagnostic model may need both diagnostic and prediction checks.

## REPORTING THE APPRAISAL
- Name tool, version, judge and date.
- Quote sparingly and cite the location.
- Separate facts from the paper and your judgment.

## ASKING FOR WHAT IS MISSING
- Supplement, protocol, code or two-by-two table.
- Say which judgment each item would change.

## REVIEW: CONCLUSIONS
- Do they match the certainty of the evidence?
- Are harms reported alongside benefits?
- Are research gaps specific?

## REVIEW: INTERESTS
- Did review authors appraise their own studies?
- Are funding and roles disclosed?

## REVIEW: AUTOMATION
- Screening tools and AI should be named.
- Their checking and error control should be described.

## ECONOMIC: EQUITY
- Averages can hide who gains and who pays.
- Report distribution where data allow.

## ECONOMIC: APPRAISAL QUESTIONS
- Were all relevant alternatives included?
- Are costs and effects measured over the same horizon?
- Would the conclusion survive plausible inputs?

## PREDICTION: CLINICAL OR SCHOOL USE
- What action follows a high score?
- What happens to false positives and false negatives?
- Can a person contest or override it?

## PREDICTION: VERSIONING
- Record model version, training period and data.
- A changed model needs renewed evaluation.

## DIAGNOSTIC: LEARNER PRACTICE (FICTIONAL)
- Build the two-by-two table first.
- Use 100 people with disease and 900 without.
- Sensitivity 80 and specificity 90 give 80 TP and 90 FP.
- PPV = 80 / 170, about 47 percent.

## CHOOSING WHAT TO REPORT FIRST
- Diagnosis: errors per 1000 people at the chosen threshold.
- Review: main pooled result with certainty.
- Economics: incremental result with its uncertainty.
- Prediction: calibration and discrimination in new data.

## RED FLAGS ACROSS ALL FOUR
- Results far better than any earlier work.
- Thresholds or analyses chosen after seeing data.
- No uncertainty reported.
- Key inputs without a source.

## WHEN EXPERTISE IS NEEDED
- Complex economic models and advanced statistics may need a specialist.
- Say which part Claude could assess and which it could not.

## DIAGNOSTIC: APPLICABILITY
- Do the participants resemble those you would test?
- Is the test version and threshold the one in use?
- Does the reference define the condition you care about?

## REVIEW: APPLICABILITY
- Compare included populations and settings with the target.
- Note who was excluded across the body of studies.

## ECONOMIC: APPLICABILITY
- Does the perspective match the decision maker's?
- Is the comparator what is done locally?
- Are resources actually available?

## PREDICTION: APPLICABILITY
- Same population, predictors, outcome definition and time span?
- A model for admission time cannot use mid-course data.

## LEARNING CHECK: DIAGNOSTIC
- Why does PPV fall when a condition is rare?
- Why is a case-control accuracy study optimistic?

## LEARNING CHECK: REVIEW AND ECONOMICS
- Why can a precise pooled result still mislead?
- What makes an option dominated?

## LEARNING CHECK: PREDICTION
- How can ranking be good while calibration is poor?
- What is one example of leakage?

## LAST READ OF THE VERDICT
- Does it name the design and the intended use?
- Does it separate bias from applicability?
- Would the reader know what to do next?

## SAFE DEFAULT
- When key details are absent, rate them as unclear.
- Explain how the verdict could change with them.

## SCOPE OF ADVICE
- Appraisal informs a decision but does not make a clinical or budget choice.

## HANDOVER
- Attach the recalculated numbers.
- Name what could not be recalculated.
- State the tool version.
- Date the appraisal.
- List open questions for the authors.

## FINAL CHECKLIST
- Correct tool for the design.
- Numbers recalculated where possible.
- Prevalence, perspective or setting stated.
- Validation level named.
- No invented values.
