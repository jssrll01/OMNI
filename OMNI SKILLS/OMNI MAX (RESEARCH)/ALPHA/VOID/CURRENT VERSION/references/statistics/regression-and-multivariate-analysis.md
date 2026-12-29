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

## MODELING WORKFLOW
- 1. State the question and purpose.
- 2. Draw the assumed relationships.
- 3. List predictors with reasons.
- 4. Describe and plot every variable.
- 5. Check missing data.
- 6. Fit the planned model.
- 7. Run diagnostics.
- 8. Run sensitivity analyses.
- 9. Report, including what did not hold.

## WORKED LINEAR EXAMPLE (ILLUSTRATIVE)
- Model: score = 60 + 2.5 times weekly study hours.
- At 0 hours the expected score is 60.
- At 8 hours it is 80.
- Each extra hour goes with 2.5 more points on average.
- A student who scored 85 at 8 hours has a residual of +5.
- This does not show that forcing more hours would raise a score by 2.5.

## WORKED INDICATOR EXAMPLE (ILLUSTRATIVE)
- Delivery mode: face to face (reference), online, blended.
- Coefficients: online -3, blended +2.
- Online averages 3 points below face to face, other terms equal.
- Blended averages 2 points above face to face.
- Blended minus online is 5 points; its interval needs a separate contrast.

## WORKED LOG ODDS (ILLUSTRATIVE)
- A coefficient of 0.693 gives an odds ratio of about 2.
- Baseline risk .10 means odds of 0.111.
- Doubling gives odds 0.222, a risk of about .18.
- Baseline risk .50 doubles to odds 2, a risk of about .67.
- The same odds ratio means different risk changes.

## WORKED INTERACTION (ILLUSTRATIVE)
- score = 50 + 3 hours + 4 tutoring + 1 hours times tutoring.
- Without tutoring (0) the slope of hours is 3.
- With tutoring (1) the slope is 4.
- The tutoring gap at 0 hours is 4; at 5 hours it is 9.
- Neither main term describes the effect everywhere.

## CURVED RELATIONSHIPS
- A squared term allows one bend.
- Splines allow flexible shapes with control.
- Plot the fitted curve, since single coefficients are hard to read.
- Do not extend a curve beyond the data.

## LOG-SCALE COEFFICIENTS
- Logged outcome: a coefficient b multiplies the outcome by exp(b) per unit.
- Logged predictor: read change per proportional increase in the predictor.
- Both logged: the coefficient is roughly a percentage for percentage change.
- Say which variables were logged.

## ROBUSTNESS AND SENSITIVITY
- Fit with and without influential cases.
- Compare complete cases with imputed data.
- Try a reasonable alternative set of covariates.
- Use another defensible coding of a key variable.
- Report when conclusions change.

## OVERFITTING
- A model can learn noise in one sample.
- Signs: excellent training fit and weak new-data performance.
- Causes: many predictors, few cases, repeated tuning.
- Remedies: fewer terms, penalized regression and validation.

## PENALIZED REGRESSION
- Ridge shrinks coefficients and keeps all predictors.
- Lasso can set some to zero.
- Elastic net combines both.
- Selected variables are not thereby causes.
- Standard p values do not apply naively after selection.

## PATH AND STRUCTURAL MODELS
- Path analysis links observed variables.
- Structural equation models add latent constructs.
- Arrows state assumptions; good fit does not prove them.
- Different arrow patterns can fit equally well.
- These models usually need large samples.
- Do not add paths only because software suggests them.

## DESIGNS THAT STRENGTHEN CAUSAL CLAIMS
- Randomized assignment.
- Difference in differences, assuming parallel trends.
- Regression discontinuity around an assignment cutoff.
- Interrupted time series with many points.
- Instrumental variables, under strong assumptions.
- Each needs its assumptions stated and checked.

## READING A REGRESSION TABLE
- What is the outcome and its unit?
- What is the reference group?
- Is the coefficient raw, standardized or exponentiated?
- Does the interval include zero, or 1 for ratios?
- Is the size meaningful?
- What was not adjusted for?

## THE TABLE TWO TRAP
- Not every coefficient in one model is a causal effect.
- The model was built to adjust for the main exposure.
- Covariate coefficients may be confounded or partial effects.
- Interpret the planned exposure and treat others with caution.

## COMMON REGRESSION ERRORS
- Calling a predictor the cause from cross-sectional data.
- Dropping non-significant planned covariates after the fact.
- Including a total score and all its parts together.
- Using the outcome to build a predictor.
- Comparing R squared across different outcomes.
- Omitting the intercept without reason.

## RELIABILITY BY HAND LOGIC
- Alpha rises when items covary strongly relative to their own variances.
- Check item-total correlations for weak items.
- See whether alpha rises if an item is removed.
- Do not delete items on that figure alone; content matters.
- Report the number of items and sample used.

## FACTOR ANALYSIS REPORT ITEMS
- Sample size and missing data.
- Extraction and rotation method.
- Rule for the number of factors.
- Loading table including cross-loadings.
- Variance accounted for and factor correlations.
- Items removed and why.

## EXPLAINING TO A BEGINNER
- A regression line is a summary of the average pattern.
- Points scatter around it; those gaps are residuals.
- More predictors give a more conditional summary.
- Ask the learner to say one coefficient in a plain sentence.

## DEFENSE QUESTIONS
- "Why are these predictors in the model?"
- "What is your reference category?"
- "How did you check multicollinearity?"
- "What could confound this?"
- "What does R squared tell us here?"

## WHEN NOT TO MODEL
- The sample is very small for the number of terms.
- Measures are too poor to support interpretation.
- A descriptive question is already answered by a table.
- No one can explain the output.

## ANALYSIS PLAN TEMPLATE
- Outcome and how it is scored.
- Main predictor.
- Covariates and the reason for each.
- Planned interactions.
- Handling of clustering and missing data.
- Diagnostics and sensitivity analyses.
- What is confirmatory and what is exploratory.

## CENTERING AND SCALING
- Grand-mean centering subtracts the overall mean.
- Group-mean centering subtracts the group's mean and separates within-group effects.
- Scaling by 10 units can make small slopes readable.
- Centering changes lower-order terms, not the fitted values.

## CHANGE IN R SQUARED BY BLOCKS
- Block 1: background variables.
- Block 2: the variables of main interest.
- Report R squared for each block and the change.
- The change depends on the order, so justify it.

## MODEL COMPARISON
- Nested models can be compared with an F or likelihood ratio test.
- AIC and BIC compare fit with a penalty for complexity.
- Compare models fitted to the same cases.
- A better index does not mean a true model.

## SEPARATION IN LOGISTIC MODELS
- A predictor that perfectly splits outcomes gives huge unstable estimates.
- Check cross tables for empty cells.
- Consider penalized estimation or a simpler model.
- Report the problem.

## SPECIFYING A MIXED MODEL IN WORDS
- "Score was modeled from method and pretest, with a random intercept for class."
- Name the levels and the count at each.
- Report the variance components.
- Note convergence problems and changes made.

## MISSING DATA IN MODELS
- Software may silently drop incomplete rows.
- Check the n used in the output.
- Include the outcome when imputing predictors.
- Pool results across imputed datasets correctly.

## PLOTS THAT HELP READERS
- Scatterplot with the fitted line and band.
- Coefficient plot with intervals.
- Predicted probabilities for logistic models.
- Simple slopes for interactions.

## PREDICTION REPORT ITEMS
- How data were split or resampled.
- Baseline model result.
- Error or discrimination with uncertainty.
- Calibration.
- Subgroup performance.
- Intended use and where it should not be used.

## HONEST LIMIT SENTENCES
- "Unmeasured factors may account for part of this association."
- "The sample is too small to estimate the interaction precisely."
- "Measures were collected at one time, so direction is unknown."
- "The model has not been tested on new data."

## WHAT CLAUDE DOES WITH A MODEL REQUEST
- Ask the purpose when unclear.
- Inspect variables before fitting.
- Run code when data exist and keep it.
- Explain the main coefficient first.
- Flag violated assumptions without waiting to be asked.
- Never adjust the model to chase a result.

## DUMMY CODING CHECK
- Three categories need two columns.
- A reference case has zero in both.
- No row should have one in two columns.
- The column means give the category proportions.

## ADJUSTED AGAINST UNADJUSTED RESULTS
- Show both when the comparison helps the reader.
- Use the same cases for both.
- A large change suggests related variables matter.
- It does not by itself prove confounding.

## PRACTICE TASK
- Give a small output with one numeric and one categorical predictor.
- Ask for each coefficient in words.
- Ask what the model cannot show.
- Correct the causal wording gently.
