# REGRESSION AND MULTIVARIATE ANALYSIS SKILLS

- Covers linear and logistic regression, predictors, interactions, mediation, moderation, clustered data, reliability and factor analysis.
- Goal: build models with a stated purpose, check them and report them without overclaiming.
- For single group comparisons, read INFERENTIAL STATISTICS AND TEST SELECTION SKILLS.
- For preparing variables, read DATA PREPARATION AND DESCRIPTIVE STATISTICS SKILLS.

## WHEN TO USE
- Several predictors are studied together.
- Someone needs to adjust for other variables.
- A mediator, moderator or confounder is involved.
- A scale's structure or internal consistency must be examined.
- Regression output needs explaining.

## CORE STANCE
- Decide the model's purpose first: describe, explain or predict.
- Choose predictors from theory and design, not from which ones come out significant.
- A coefficient is meaningful only with its model.
- Adjustment does not turn observational data into an experiment.
- A simple model that can be defended beats a complex one that cannot.

## THREE PURPOSES
- Description summarizes how the outcome varies with predictors.
- Explanation estimates the effect of a particular variable and needs causal reasoning.
- Prediction forecasts new cases and is judged on data not used to build it.
- Good prediction does not show that a predictor causes the outcome.

## SIMPLE LINEAR REGRESSION
- Model: outcome = intercept + slope times predictor + error.
- The intercept is the expected outcome when the predictor is zero.
- The slope is the expected change in outcome per one unit of the predictor.
- Centering a predictor makes the intercept meaningful.
- Avoid predicting far outside the observed range.

## MULTIPLE LINEAR REGRESSION
- Each slope is the expected difference per unit with the other predictors held constant.
- "Held constant" is a model statement, not a physical control.
- Coefficients can change or reverse when predictors are added.
- Report which variables are in the model every time.

## CATEGORICAL PREDICTORS
- A variable with k categories uses k - 1 indicator columns.
- One category is the reference.
- Each coefficient compares a category with the reference.
- Choose a sensible reference and name it.
- Never enter arbitrary category codes as if they were quantities.

## FIT MEASURES
- R squared: share of outcome variance accounted for in this sample.
- Adjusted R squared penalizes extra predictors.
- Residual standard error shows typical prediction error in outcome units.
- The F test asks whether the predictors as a set explain anything.
- A low R squared can be normal for human behavior.

## STANDARDIZED COEFFICIENTS
- Show change in outcome SDs per predictor SD.
- Depend on the spread in this sample.
- Do not rank importance reliably on their own.
- Report unstandardized coefficients with their units.

## ASSUMPTIONS OF LINEAR REGRESSION
- The relationship is linear in the terms used.
- Errors are independent.
- Error variance is roughly constant.
- Residuals are roughly normal for small-sample inference.
- Predictors are not exact combinations of each other.

## DIAGNOSTIC PLOTS
- Residuals against fitted values: curves suggest nonlinearity.
- A funnel shape suggests unequal variance.
- Q-Q plot: shows heavy tails or skew.
- Leverage and Cook's distance: show influential cases.
- Plot residuals against time or group when relevant.

## REMEDIES
- Curve: add a squared or spline term, or transform.
- Unequal variance: use robust standard errors.
- Skewed outcome: consider a log transform or a generalized linear model.
- Influential case: verify it, then report with and without.
- Dependence: use a model that includes it.

## MULTICOLLINEARITY
- Highly related predictors make individual coefficients unstable.
- Signs include large standard errors and surprising reversals.
- Variance inflation factor above 5 or 10 is a common warning mark.
- Combine, drop or keep on theoretical grounds.
- It harms interpretation of coefficients more than overall prediction.

## CONFOUNDERS
- A confounder influences both the exposure and the outcome.
- Adjusting for measured confounders reduces that bias.
- Unmeasured or poorly measured confounders remain.
- Draw the assumed causal paths before choosing adjustments.

## VARIABLES NOT TO ADJUST FOR CARELESSLY
- Mediators: adjusting removes part of the effect being studied.
- Colliders: adjusting for a common result of two variables can create a false link.
- Variables measured after the exposure need particular care.

## CHOOSING PREDICTORS
- Enter theory-based variables as planned.
- Hierarchical entry adds blocks in a stated order and reports the change in R squared.
- Stepwise selection gives unstable models and overstated significance, so avoid it for explanation.
- Screening predictors by single-variable p values can miss real effects.

## SAMPLE SIZE FOR REGRESSION
- Rules such as 10 to 20 cases per predictor are rough guides only.
- Count each indicator and interaction term.
- Detecting small effects and interactions needs far more cases.
- Use a power analysis for planned claims.

## LOGISTIC REGRESSION
- Used for a binary outcome.
- Models the log odds of the event.
- Exponentiating a coefficient gives an odds ratio.
- Odds ratio above 1 means higher odds; below 1 means lower.
- State which outcome category is the event.

## ODDS AGAINST RISK
- Risk = events divided by all cases.
- Odds = events divided by non-events.
- With risk .50, odds are 1.
- When events are common, an odds ratio looks further from 1 than the risk ratio.
- Do not say "twice as likely" for an odds ratio of 2.
- Predicted probabilities are often clearer for readers.

## JUDGING A LOGISTIC MODEL
- Calibration: do predicted probabilities match observed rates?
- Discrimination: can it rank events above non-events?
- The area under the ROC curve measures ranking, from 0.5 at chance to 1.
- Accuracy misleads when one outcome is rare.
- Rare events limit how many predictors can be supported.

## OTHER OUTCOME TYPES
- Counts: Poisson or negative binomial regression.
- Ordered categories: ordinal logistic regression.
- Unordered categories: multinomial regression.
- Time until an event, with some not yet observed: survival methods.

## MODERATION
- Asks whether the effect of one variable depends on another.
- Tested with an interaction term: X times W.
- Keep both main terms in the model.
- Center continuous variables to make lower terms readable.
- Plot slopes at meaningful values of the moderator.
- "Significant in one group but not another" does not prove the slopes differ.

## MEDIATION
- Asks whether X affects Y partly through M.
- Path a: X to M. Path b: M to Y with X included.
- Indirect effect = a times b in linear models.
- Use bootstrap intervals for the indirect effect.
- Causal reading requires correct time order and no hidden confounding.
- Cross-sectional data cannot establish the sequence.

## CLUSTERED AND REPEATED DATA
- Students sit within classes, and measures within persons.
- Ignoring clustering usually makes uncertainty look too small.
- Mixed models add random intercepts and, when justified, random slopes.
- Cluster-robust errors are another option but need enough clusters.
- The intraclass correlation shows how alike members of a cluster are.

## ANCOVA AND CHANGE
- For randomized pretest-posttest designs, model the posttest with the pretest as a covariate.
- This is usually more precise than comparing gain scores.
- With pre-existing groups, adjustment can mislead; state the limit.

## MANOVA
- Tests group differences on several related numeric outcomes together.
- Needs larger samples and more assumptions.
- Use it only when the combined outcome is meaningful.

## INTERNAL CONSISTENCY
- Cronbach's alpha reflects how items in a scale vary together.
- It rises with the number of items.
- .70 is a common convention, not a pass mark for every purpose.
- Very high values can signal redundant items.
- Alpha does not prove one dimension or validity.
- Compute it per subscale; consider omega as an alternative.

## EXPLORATORY FACTOR ANALYSIS
- Explores which items group together.
- Check sampling adequacy and that correlations are large enough.
- Choose the number of factors with parallel analysis and theory.
- Allow correlated factors through oblique rotation when plausible.
- Principal component analysis reduces data and is not the same thing.

## CONFIRMATORY FACTOR ANALYSIS
- Tests a structure specified in advance.
- Report fit indices such as CFI, TLI, RMSEA and SRMR.
- Treat cutoffs as guides, not proof.
- Do not confirm a structure on the same data that suggested it.

## PREDICTION VALIDATION
- Keep a test set or use cross-validation.
- All preprocessing is learned from training data only.
- Information leaking from test to training inflates results.
- Compare with a simple baseline.
- Check performance across relevant subgroups.

## REPORTING TABLE PATTERN
- Outcome, sample size and missing data method.
- Columns: predictor, coefficient, standard error, 95% CI, p.
- Reference categories named in notes.
- Model fit at the bottom.
- Software and version.

## REPORTING SENTENCE
- "Holding [covariates] constant, each additional [unit] of [X] was associated with a [b]-unit difference in [Y], 95% CI [[low], [high]]."
- Use "associated with" unless the design supports cause.

## FINAL CHECKLIST
- Purpose stated.
- Predictors justified in advance.
- Diagnostics examined.
- Dependence handled.
- Coefficients read with units and intervals.
- Causal language matches the design.
- Every number came from real output.
