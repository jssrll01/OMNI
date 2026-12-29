# MODEL CHOICE UNDERDETERMINATION AND VALUES IN SCIENCE SKILLS

- Teaches model selection, underdetermination of theory by evidence, inductive risk and the role of values in science.
- Read for: choosing among models, rival accounts that fit equally, setting error thresholds, value-laden terms, objectivity debates.
- Companions: STATISTICAL THEORY AND MODELING, MATHEMATICAL MODELING, THEORY CONSTRUCTION TESTING AND FALSIFIABILITY, RESEARCH ETHICS PRINCIPLES.

## MODELS AND THEIR TARGETS
- A model represents selected features of a target system for a purpose.
- It leaves things out on purpose.
- George Box's well-known point: models are never exactly right but some are useful.
- Judge a model against its purpose.
- State the target, the purpose and the simplifications.

## PURPOSES OF MODELS
- Describe a pattern compactly.
- Explain how a pattern arises.
- Predict new cases.
- Estimate a causal effect.
- Explore what could happen under assumptions.
- Support a decision.
- The best model for one purpose may be poor for another.

## BIAS AND VARIANCE
- A model too simple misses real structure.
- A model too flexible fits noise.
- The first shows high bias, the second high variance.
- Expected prediction error reflects both plus irreducible noise.
- Good fit on the training data alone is no guide.

## OVERFITTING
- Adding parameters never worsens in-sample fit in nested least squares models.
- Performance on new data can worsen.
- Trying many models on one dataset also overfits the choice.
- Keep a final test set untouched where possible.

## CROSS-VALIDATION
- Split data into parts, fit on some and test on the rest, and rotate.
- Respect structure: keep clusters together and time in order.
- Do all preprocessing inside each training fold.
- Use nested validation when tuning and assessing together.
- It estimates performance for data like the sample, not every setting.

## INFORMATION CRITERIA
- AIC, from Hirotugu Akaike: 2k minus 2 ln L, where k counts estimated parameters.
- BIC, from Gideon Schwarz (1978): k ln n minus 2 ln L.
- Lower is preferred within the compared set.
- AICc adds a small-sample correction.
- BIC penalizes complexity more heavily when n is at least 8.
- Compare only models fitted to the same observations and outcome.
- Neither says the best model is good.

## DIFFERENT AIMS OF CRITERIA
- AIC targets out-of-sample predictive accuracy.
- BIC approximates a comparison of marginal likelihoods under stated conditions.
- Disagreement between them reflects different goals.
- Choose the criterion before comparing.

## THEORY-DRIVEN SELECTION
- Include variables because of the causal or theoretical argument.
- Stepwise selection yields unstable choices and misleading p values.
- Data-driven selection followed by ordinary inference overstates certainty.
- Regularization or post-selection methods can help, with their own assumptions.

## MODEL CHECKING
- Look at residuals and influential cases.
- Compare simulated data from the model with observed data.
- Test on a new setting.
- A model can rank first and still fail these checks.

## MODEL UNCERTAINTY
- Reporting one selected model hides the choice.
- Show results across defensible models.
- Model averaging weights several models.
- Say which conclusions are stable and which depend on specification.

## ROBUSTNESS ANALYSIS
- Richard Levins (1966) noted trade-offs among generality, realism and precision.
- Look for conclusions shared by models with different simplifications.
- Shared false assumptions can create false agreement.

## UNDERDETERMINATION: CORE IDEA
- Available evidence may not fix which theory to accept.
- Contrastive: rivals fit the same evidence.
- Holist: when a prediction fails, evidence does not say which assumption to reject.
- The holist form is associated with Pierre Duhem and W. V. O. Quine.
- Quine pressed a much broader version than Duhem.

## TRANSIENT AND PERMANENT FORMS
- Transient: current evidence cannot decide; future evidence might.
- Permanent: no possible evidence would decide.
- Research practice mostly faces the transient form.
- Say which is being claimed.

## UNCONCEIVED ALTERNATIVES
- Kyle Stanford argued that scientists repeatedly failed to conceive serious rivals later accepted.
- The set of hypotheses compared may be incomplete now.
- Keep conclusions open to new candidates.

## THE NEW RIDDLE OF INDUCTION
- Nelson Goodman defined "grue": green if observed before a time, otherwise blue.
- Past green emeralds fit both "all green" and "all grue".
- Evidence alone does not say which predicates to project.
- Background knowledge and language guide the choice.

## CURVE FITTING
- Infinitely many curves pass through a finite set of points.
- Preference for smooth or simple curves is a substantive assumption.
- New points between and beyond the old ones help discriminate.

## EQUIVALENT STATISTICAL MODELS
- Different causal structures can imply the same correlations.
- In structural equation modeling, reversed arrows may fit identically.
- Good fit does not select the causal story.
- Use design, time order and interventions.

## BREAKING A TIE
- Derive predictions where rivals differ.
- Gather a new kind of evidence.
- Intervene on a part one rival requires.
- Check coherence with independent knowledge.
- If none is possible, report the tie.

## WHAT UNDERDETERMINATION DOES NOT SHOW
- It does not show all theories are equally good.
- Logical possibility of a rival is not a serious rival.
- Evidence can still eliminate many options.

## INDUCTIVE RISK: CORE IDEA
- Accepting or rejecting a hypothesis on uncertain evidence risks error.
- The two errors have different consequences.
- Richard Rudner (1953) argued scientists must therefore make value judgments.
- Richard Jeffrey (1956) replied that scientists should report probabilities instead.
- Carl Hempel discussed the term inductive risk in the 1960s.
- Heather Douglas revived and extended the argument.

## WHERE THE RISK ARISES
- Choosing a method or model.
- Setting a significance level or threshold.
- Classifying ambiguous cases.
- Handling outliers and missing data.
- Interpreting a borderline result.
- Wording the recommendation.

## ERROR TRADE-OFFS
- Type I: rejecting a true null.
- Type II: failing to reject a false null.
- For a fixed design, reducing one tends to raise the other.
- A safety screen may accept more false alarms to miss fewer cases.
- Justify thresholds by consequences, not habit.

## MANAGING INDUCTIVE RISK
- State the costs of each error and who bears them.
- Set thresholds before seeing results.
- Consult affected people when stakes fall on them.
- Report estimates so others can apply different thresholds.
- Keep the evidence report separate from the recommendation.

## VALUES IN SCIENCE: KINDS
- Epistemic values: accuracy, consistency, scope, simplicity, fruitfulness.
- Non-epistemic values: health, fairness, safety, profit, culture and politics.
- The line between the two is itself debated.
- Some values are both about knowledge and about society in a given case.

## WHERE VALUES LEGITIMATELY ENTER
- Choosing which problems to study.
- Deciding what risks and burdens are ethical.
- Selecting methods within ethical limits.
- Defining value-laden concepts such as harm or well-being.
- Deciding how to communicate and apply findings.

## WHERE THEY MUST NOT
- Changing or inventing data.
- Ignoring unwelcome evidence.
- Reporting certainty that does not exist.
- Hiding conflicts of interest.
- A wish for a result is not evidence for it.

## THE VALUE-FREE IDEAL
- It holds that social values should not affect the appraisal of evidence.
- Defenders see it as protecting trust and reliability.
- Critics argue inductive risk makes values unavoidable in appraisal.
- Douglas distinguishes a direct role, as reasons for a claim, from an indirect role in judging sufficiency.
- Present the debate without declaring it closed.

## LONGINO AND SOCIAL OBJECTIVITY
- Communities need venues for criticism.
- Criticism must be able to change views.
- Shared standards must be public and open to challenge.
- Intellectual authority should be distributed with tempered equality.
- Diverse perspectives help expose unnoticed assumptions.

## THICK CONCEPTS
- Words like "abuse", "flourishing", "risk" and "deviance" describe and evaluate together.
- State the definition and who it reflects.
- Check whether another reasonable definition changes results.

## FRAMING
- Absolute and relative risk can leave different impressions of one result.
- Deficit framing can locate problems in people rather than conditions.
- Report both forms of risk where relevant.
- Use neutral terms accepted by the people described.

## INTERESTS AND FUNDING
- Funding can shape questions, comparators, outcomes and publication.
- Disclose funding and roles.
- Judge the work by design and data while staying alert.
- A conflict is a situation, not proof of misconduct.

## VALUES AUDIT PROCEDURE
- 1. List decisions that could have gone another way.
- 2. Note who gains or loses from each.
- 3. State the reason for the choice.
- 4. Check the effect of the alternative.
- 5. Disclose what matters.

## RIVAL MODELS IN A DISCUSSION SECTION
- "Both accounts fit these data."
- "They differ in their prediction about [case]."
- "The present design did not observe that case."
- "We prefer the first provisionally because [independent reason]."

## COMMON ERRORS
- Choosing the criterion that favors a wanted model.
- Calling a preferred model "the true model".
- Comparing criteria across different samples.
- Claiming research is value free while using loaded terms.
- Claiming that because values enter, evidence does not matter.

## PRESPECIFICATION OF SELECTION
- Name candidate models.
- Name the outcome and metric.
- Name the tie rule.
- Name checks that would disqualify a winner.
- Label later additions as exploratory.

## PARSIMONY RULES OF THUMB
- When performance is practically equal, prefer the model people can inspect.
- The one-standard-error rule picks the simplest model near the best cross-validated error.
- It is a convention, not a law.

## CALIBRATION AND DISCRIMINATION
- Discrimination: ranking cases correctly.
- Calibration: predicted probabilities match observed frequencies.
- A model can rank well and be badly calibrated.
- Report what the decision needs.

## FAIRNESS IN MODEL CHOICE
- Check errors across relevant groups.
- Different fairness criteria can be impossible to satisfy together when base rates differ.
- Choosing among them is a value judgment that should be explicit.
- Removing a sensitive variable does not guarantee fairness.

## DISTRIBUTION SHIFT
- Populations, policies and measurement change.
- Monitor performance after use begins.
- State when the model should be refitted or retired.

## EXPERT ADVICE
- State what is known, what is uncertain and what depends on values.
- Offer options with consequences.
- Do not disguise a preference as a finding.
- Leave decisions to those with legitimate authority where appropriate.

## WHEN THE PERSON ASKS "WHICH MODEL IS BEST?"
- Ask best for what.
- Ask what data will the model face.
- Ask what errors cost.
- Give a selection plan before any winner.
- Never state results of models that were not run.

## WHEN THE PERSON ASKS "IS SCIENCE OBJECTIVE?"
- Separate the senses of objectivity.
- Show where judgment enters.
- Show what procedures limit bias.
- Give the debate and a modest conclusion.

## TRANSPARENCY TABLE
- Column one: decision.
- Column two: alternatives.
- Column three: reason.
- Column four: effect on results, or "not checked".

## HONESTY LIMITS
- Never invent fit statistics.
- Never report a sensitivity check not performed.
- Never present a modeled scenario as an observation.

## PARAMETER VERSUS STRUCTURAL UNCERTAINTY
- Parameter uncertainty concerns values within a model.
- Structural uncertainty concerns whether the model form is right.
- Narrow intervals can coexist with large structural doubt.
- Report both.

## VALIDATION LEVELS
- Internal: held-out data from the same source.
- Temporal: later data.
- External: another setting.
- Name the level actually reached.

## DECISION UNDER DEEP UNCERTAINTY
- Where probabilities are contested, look for choices that perform acceptably across cases.
- Prefer reversible steps.
- Set triggers for review.
- Say that the preference for caution is itself a value.

## PRECAUTION
- Serious possible harm can justify action before certainty.
- Precaution also has costs and risks.
- State the threshold of evidence and the review date.

## FINAL CHECKLIST
- Purpose stated.
- Candidates and criterion fixed.
- Out-of-sample or other check done or listed as not done.
- Rivals acknowledged.
- Error costs considered.
- Value judgments visible.
- Claims calibrated.
