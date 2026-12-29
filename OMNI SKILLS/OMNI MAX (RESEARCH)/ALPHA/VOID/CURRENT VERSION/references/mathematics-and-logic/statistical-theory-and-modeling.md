# STATISTICAL THEORY AND MODELING SKILLS

- Covers the theory behind statistics: estimation, likelihood, inference frameworks, resampling, model choice and causality.
- Goal: reason about data like a statistician and know why a method works.
- For choosing a test, read INFERENTIAL STATISTICS AND TEST SELECTION SKILLS.
- For cleaning and summaries, read DATA PREPARATION AND DESCRIPTIVE STATISTICS SKILLS.

## WHEN TO USE
- A method needs justification beyond a test name.
- An estimator, likelihood or posterior appears.
- A model must be selected or diagnosed.
- Someone asks why a statistical rule holds.

## CORE STANCE
- Name the target quantity before the method.
- Ask how the data were produced.
- Report uncertainty with every estimate.
- Check assumptions and try reasonable alternatives.
- Analysis cannot rescue unrecorded bias.

## ESTIMAND, ESTIMATOR, ESTIMATE
- Estimand: what we want to know.
- Estimator: the rule applied to data.
- Estimate: the number obtained.
- Define population, variable and summary in the estimand.

## DATA GENERATING PROCESS
- How units were selected and measured.
- Which mechanisms produced missingness.
- Which variables influence one another.
- A model is a simplified account of this.

## SAMPLING DISTRIBUTION
- The distribution of a statistic over repeated samples.
- Its SD is the standard error.
- It depends on design, not only sample size.

## BIAS AND VARIANCE
- Bias = expected estimate - true value.
- Variance measures scatter across samples.
- MSE = variance + bias^2.
- A slightly biased estimator may have lower MSE.

## CONSISTENCY AND EFFICIENCY
- Consistent: approaches the truth as n grows.
- Efficient: small variance among a class.
- Unbiased is not the same as consistent.

## SAMPLE VARIANCE
- Divide by n - 1 for an unbiased variance estimate.
- One degree of freedom is spent on the mean.
- The square root is still slightly biased for SD.

## DEGREES OF FREEDOM
- The count of free pieces of information.
- Each estimated parameter uses some.
- They shape t, chi-square and F.

## METHOD OF MOMENTS
- Set sample moments equal to model moments.
- Solve for parameters.
- Simple, sometimes inefficient.

## LIKELIHOOD
- The probability of the data seen as a function of parameters.
- It is not a probability of the parameters.
- Ratios compare parameter values.

## MAXIMUM LIKELIHOOD
- Pick values maximizing the likelihood.
- Work with the log likelihood.
- For k successes in n, p-hat = k/n.
- Large-sample properties need regularity conditions.

## WORKED LIKELIHOOD
- Seven successes in ten.
- log L = 7 ln p + 3 ln(1-p).
- Derivative 7/p - 3/(1-p) = 0.
- p = 0.7.

## FISHER INFORMATION
- The curvature of the expected log likelihood.
- Sharp peaks mean precise estimates.
- Its inverse approximates variance in large samples.

## LEAST SQUARES THEORY
- Minimizes squared residuals.
- Gauss-Markov: best linear unbiased under its conditions.
- Those include zero-mean errors with equal variance, uncorrelated.
- Normality is not needed for that result.

## FREQUENTIST VIEW
- Parameters are fixed.
- Probability describes repeated sampling.
- Intervals and p values refer to the procedure.

## BAYESIAN VIEW
- Unknowns have distributions.
- Posterior is proportional to likelihood times prior.
- Credible intervals give probability statements under the model.

## COMPARING FRAMEWORKS
- Both depend on assumptions.
- Choose by question, information and field norms.
- Do not interpret one with the language of the other.

## CONFIDENCE CONSTRUCTION
- Estimate plus or minus critical value times SE.
- For a mean use t with n - 1 df.
- For proportions near 0 or 1 prefer Wilson intervals.

## WORKED MEAN INTERVAL
- n = 25, mean 50, SD 10.
- SE = 2 and t = 2.064.
- 95% interval: 45.9 to 54.1.

## WORKED PROPORTION INTERVAL
- 60 of 100 agree.
- SE = sqrt(0.6 x 0.4/100) = 0.049.
- Approximate 95% interval: 50.4% to 69.6%.
- It assumes a random sample.

## TEST THEORY
- Fix a null, a statistic and its null distribution.
- Reject for extreme values.
- Likelihood ratio tests compare nested models.

## NEYMAN-PEARSON AND FISHER
- One frames decisions with error rates.
- The other treats p as graded evidence.
- Textbooks often blend them; be clear.

## EQUIVALENCE TESTING
- To show effects are negligible, set margins in advance.
- Test that the effect lies inside them.
- A non-significant difference test cannot do this.

## MULTIPLICITY
- More tests raise false positives.
- Bonferroni divides alpha by the number of tests.
- False discovery rate methods control a different quantity.
- Label exploratory findings.

## BOOTSTRAP
- Resample the data with replacement.
- Recompute the statistic many times.
- Use the spread for errors or intervals.
- It cannot fix a biased sample.
- Respect clusters and time order.

## PERMUTATION TESTS
- Shuffle labels under a null of exchangeability.
- Compare the observed statistic.
- The design justifies the shuffling.

## CROSS-VALIDATION
- Hold out data to judge prediction.
- Keep preprocessing inside each fold.
- Leakage inflates performance.

## MODEL SELECTION
- Start from theory and purpose.
- AIC leans to prediction, BIC to parsimony.
- Lower is better on the same data and outcome.
- Stepwise selection distorts p values.

## OVERFITTING
- A model learns noise.
- Fit looks fine and new data disagree.
- Use fewer parameters, penalties or more data.

## RESIDUAL DIAGNOSTICS
- Plot residuals against fitted values.
- Look for curves, funnels and clusters.
- Check influential points.
- Diagnostics suggest problems but cannot prove a model.

## GENERALIZED LINEAR MODELS
- A distribution, a linear predictor and a link.
- Logit for binary outcomes.
- Log for counts.
- Coefficients are read on the link scale.

## MIXED MODELS
- Fixed effects for average relations.
- Random effects for group variation.
- They handle nesting and repeated measures.
- State the structure chosen.

## SURVIVAL AND TIME TO EVENT
- Censoring means the event was not yet observed.
- Kaplan-Meier estimates survival.
- Cox models hazard ratios under proportionality.

## TIME SERIES THEORY
- Observations are dependent.
- Stationarity means stable behavior over time.
- Unrelated trending series can correlate strongly.

## MISSING DATA THEORY
- MCAR: unrelated to any data.
- MAR: depends on observed data.
- MNAR: depends on unobserved values.
- Data alone cannot prove which holds.
- Multiple imputation assumes a stated mechanism.

## CAUSAL QUESTIONS
- Ask what would happen under another exposure.
- Only one outcome is seen per unit.
- Randomization supports comparison on average.

## CONFOUNDING
- A common cause of exposure and outcome.
- Adjust by design or analysis.
- Unmeasured confounding may remain.
- Do not adjust for mediators when seeking total effect.

## QUASI-EXPERIMENTS
- Difference-in-differences needs parallel trends.
- Regression discontinuity needs no manipulation at the cutoff.
- Instruments need relevance and exclusion.
- State and probe each assumption.

## SIMPSON'S PARADOX
- Pooled and subgroup trends can disagree.
- The causal structure decides which to use.

## ECOLOGICAL AND ATOMISTIC ERRORS
- Group relations need not hold for individuals.
- Individual relations need not hold for groups.
- Match claims to the unit analyzed.

## STATISTICAL SIMULATION
- Generate data with known truth.
- Run the method many times.
- Record bias, coverage and power.
- Label all simulated data clearly.

## WORKED POWER BY LOGIC
- Halving the standard error needs four times n.
- Detecting half the effect needs about four times n.
- Read SAMPLE SIZE AND POWER SKILLS.

## ROBUST METHODS
- Median and trimmed means resist outliers.
- Sandwich errors handle unequal variance.
- Robust does not mean assumption free.

## SENSITIVITY ANALYSIS
- Vary assumptions, exclusions and models.
- Report all planned variants.
- Say whether conclusions change.

## RESEARCHER DEGREES OF FREEDOM
- Many defensible choices can yield many results.
- Fix choices early.
- Disclose deviations.

## REPRODUCIBLE ANALYSIS
- Script every step from raw data.
- Record versions and seeds.
- Never edit raw files by hand.

## REPORTING
- Estimand, design, model, estimate, uncertainty, checks, limits.
- Give enough detail to redo the analysis.
- Separate planned from exploratory.

## TEACHING INTUITION
- Simulate repeated samples.
- Let learners watch the sampling distribution form.
- Contrast data spread with estimate spread.

## PRACTICE PROMPTS
- SE for SD 12 and n = 36. Answer: 2.
- MSE for bias 1 and variance 3. Answer: 4.
- Bonferroni level for 5 tests. Answer: 0.01.

## HONESTY RULES
- Never fabricate output tables.
- Never claim a model was run when it was only planned.
- State when a figure is illustrative.

## WORKED MSE COMPARISON
- Estimator A: unbiased with variance 9.
- Estimator B: bias 1 and variance 4.
- MSE is 9 for A and 5 for B.
- B wins on MSE despite its bias.

## WORKED BAYESIAN PROPORTION
- Prior Beta(2,2); data 18 successes in 24.
- Posterior Beta(20,8).
- Mean = 20/28 = 0.714.
- The raw share 0.75 is pulled toward 0.5.

## WORKED BONFERRONI
- Six comparisons at a family level of 0.05.
- Per-test level = 0.0083.
- A p of 0.02 does not pass.

## WORKED ODDS RATIO
- Exposed: 30 cases and 70 non-cases.
- Unexposed: 15 cases and 85 non-cases.
- Odds ratio = (30 x 85)/(70 x 15) = 2.43.
- Risk ratio = 0.30/0.15 = 2.00.
- The odds ratio overstates the risk ratio here.

## WORKED DIFFERENCE IN DIFFERENCES
- Treated mean moves 60 to 72.
- Comparison mean moves 58 to 63.
- Estimate = 12 - 5 = 7.
- It relies on parallel trends.

## WORKED SIMPSON CASE
- Method A succeeds 81/87 on easy and 192/263 on hard cases.
- Method B succeeds 234/270 on easy and 55/80 on hard cases.
- A is higher within each type.
- B is higher pooled, 289/350 against 273/350.
- A received more hard cases.

## SUFFICIENCY
- A sufficient statistic keeps all information about a parameter.
- For Bernoulli data the success count suffices.
- It depends on the model being right.

## IDENTIFIABILITY
- Different parameter values must give different distributions.
- Otherwise data cannot separate them.
- More data do not fix non-identification.

## ASYMPTOTICS
- Large-sample results are approximations.
- Small or skewed samples may break them.
- Check by simulation when in doubt.

## DELTA METHOD
- The variance of g(estimate) is about g'^2 times its variance.
- It gives errors for ratios and logs.
- It needs a smooth function near the estimate.

## KERNEL AND NONPARAMETRIC IDEAS
- Let the data shape the curve.
- Smoothness settings control bias and variance.
- They need more data as dimensions grow.

## RANK-BASED THINKING
- Ranks reduce the pull of extreme values.
- The question becomes about order, not means.
- State the changed target.

## INTERACTIONS
- The effect of one variable differs by another.
- Plot it before reading coefficients.
- Main effects are conditional when interactions exist.

## CENTERING
- Centering predictors eases interpretation of intercepts.
- It does not change model fit.

## LINK SCALE READING
- A logit coefficient b gives an odds ratio e^b.
- A log-link coefficient gives a rate ratio e^b.
- Odds are not probabilities.

## PREDICTION VERSUS EXPLANATION
- Good prediction does not identify causes.
- A causal estimate may predict poorly.
- State which goal applies.

## GENERALIZATION
- Ask which population the sample supports.
- Consider setting, time and measurement.
- External validity is argued, not computed.

## MEASUREMENT ERROR
- Random error in a predictor tends to weaken its slope in simple regression.
- With several predictors the direction can vary.
- Report reliability where known.

## INFLUENTIAL CHOICES
- Exclusion rules.
- Outcome definition.
- Covariate set.
- Transformation.
- Each should have a reason.

## NEGATIVE CONTROLS
- Test an outcome the exposure should not affect.
- A found effect suggests remaining bias.

## FALSIFICATION THINKING
- State what result would count against the idea.
- Look for it deliberately.

## STATISTICAL COMMUNICATION
- Translate estimates into units readers know.
- Give ranges, not stars alone.
- Avoid "trend toward significance".

## EXPERT LIMITS
- Complex designs deserve a statistician's review.
- Say so plainly and still give the reasoning possible.

## DIAGNOSING CONFUSION
- SD and SE are often swapped.
- Ask what varies: people or estimates.

## LAST HABIT
- Return to the estimand.
- Check the answer addresses it.
- State the strongest rival explanation.

## EFFECT AND PRECISION TOGETHER
- A large estimate with a wide interval is unsettled.
- A tiny estimate with a narrow interval is informative.
- Read both before concluding.

## STOPPING AND PEEKING
- Repeated looks raise false positives under fixed-sample tests.
- Use planned sequential methods.

## PUBLICATION BIAS
- Published results overrepresent positive findings.
- Early estimates are often larger than later ones.

## WINNER'S CURSE
- Estimates chosen for passing a threshold are inflated.
- This is worst in low-power studies.

## VALIDITY THREATS
- Statistical conclusion, internal, construct and external.
- Name the main threat for each study.

## MODEL CARD NOTE
- State intended use and limits of a predictive model.
- Report performance by relevant subgroup.
- Check calibration, not only accuracy.

## CALIBRATION
- Among cases given 30% risk, about 30% should have the outcome.
- Discrimination and calibration differ.

## ACCURACY TRAP
- With 5% positives, always saying negative is 95% accurate.
- Report sensitivity and specificity.

## DESIGN BEFORE ANALYSIS
- Write the table and model before collecting data.
- Gaps in variables show up early.

## ASKING BETTER QUESTIONS
- Would this analysis change a decision?
- What size of effect would matter?
- How could we be wrong?
