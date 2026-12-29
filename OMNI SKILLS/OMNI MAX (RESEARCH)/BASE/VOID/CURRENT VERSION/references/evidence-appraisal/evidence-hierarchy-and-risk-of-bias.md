# EVIDENCE HIERARCHY AND RISK OF BIAS SKILLS

- Covers evidence hierarchies by question type, confounding, bias and risk-of-bias tools.
- Goal: seek the right design for the question and judge how results could be distorted.
- For certainty across a body of evidence, read EVIDENCE CERTAINTY GRADE AND APPLICABILITY SKILLS.
- For design-by-design appraisal, read the two appraisal skill files.

## CORE IDEA
- No single hierarchy fits every question.
- A hierarchy says where to look first, not what to believe.
- A badly done study from a high level can be weaker than a good one below it.
- Design label and actual conduct must both be checked.

## CLASSIFY THE QUESTION FIRST
- Effect of an intervention.
- Harm or effect of an exposure.
- Frequency or prevalence.
- Diagnosis or test accuracy.
- Prognosis or risk prediction.
- Experience, meaning or process.
- Cost and value.
- Mechanism or theory.

## INTERVENTION EFFECT QUESTIONS
- First: systematic review of well-conducted randomized trials.
- Then: individual randomized trials.
- Then: strong quasi-experiments such as interrupted time series or regression discontinuity.
- Then: controlled cohort studies with adjustment.
- Weakest: uncontrolled before-after studies, case reports and opinion.

## HARM AND EXPOSURE QUESTIONS
- Randomization is often unethical or impractical.
- Cohort and case-control studies are central.
- Rare or late harms need large records or surveillance.
- Case reports can raise an early signal.
- Look for dose response and consistency across settings.

## PREVALENCE QUESTIONS
- First: representative samples or complete registries.
- Check the sampling frame, response rate and case definition.
- A randomized trial is usually the wrong source for prevalence.

## DIAGNOSTIC ACCURACY QUESTIONS
- Prefer consecutive or random samples of people suspected of the condition.
- Compare with an accepted reference standard, applied blind.
- Studies contrasting obvious cases with healthy volunteers overstate accuracy.
- Accuracy alone does not show that testing improves outcomes.

## PROGNOSIS AND PREDICTION QUESTIONS
- Prefer inception cohorts followed forward.
- Prediction models need evaluation in data not used to build them.
- Separate a prognostic factor from a full prediction model.

## EXPERIENCE AND MEANING QUESTIONS
- Rich qualitative studies are the direct evidence.
- Qualitative syntheses bring several together.
- Surveys can show how common a view is, not its depth.
- Do not rank qualitative work below trials for a question trials cannot answer.

## ECONOMIC QUESTIONS
- Prefer full evaluations comparing costs and consequences of alternatives.
- Models need transparent inputs and sensitivity analysis.
- Costs transfer poorly between places and years.

## MECHANISM QUESTIONS
- Laboratory, animal and theoretical work explain how something might act.
- A plausible mechanism does not show a real-world effect.
- A missing mechanism does not erase a well-established effect.

## WHEN THE BEST DESIGN IS ABSENT
- Use the best available and name the gap.
- Do not describe weaker evidence as if it were stronger.
- Say what study would answer the question properly.

## BIAS DEFINED
- Bias is systematic error that pushes results away from the truth.
- Larger samples reduce random error but not bias.
- A very precise biased estimate is especially misleading.

## DIRECTION AND SIZE OF BIAS
- Ask which way each bias would push the estimate.
- Ask whether it is large enough to change the conclusion.
- Bias toward no effect can hide real harm.
- When direction is unknown, say so.

## CONFOUNDING
- A third factor influences both exposure and outcome.
- It can create, hide or reverse an association.
- Example: age relates to both medicine use and illness.
- A confounder is not on the causal path from exposure to outcome.

## CONFOUNDING BY INDICATION
- Sicker people get the treatment more often.
- The treatment then looks harmful.
- Active comparators and new-user designs reduce the problem.
- Severity measured crudely leaves residual confounding.

## HEALTHY USER AND HEALTHY WORKER EFFECTS
- People who adopt one healthy habit often adopt others.
- Employed people are healthier than the general population.
- Choose comparison groups that share these traits.

## CONTROLLING CONFOUNDING
- Design: randomization, restriction, matching.
- Analysis: stratification, regression, propensity scores, weighting.
- Quasi-experimental: instrumental variables, difference in differences.
- Each method rests on assumptions that must be stated.
- Only randomization balances unmeasured factors on average.

## DIRECTED ACYCLIC GRAPHS
- Draw arrows for assumed causes before choosing adjustments.
- Adjust for confounders.
- Do not adjust for mediators when the total effect is wanted.
- Adjusting for a collider can create bias.
- The graph is an assumption to be defended.

## RESIDUAL CONFOUNDING
- Remains from unmeasured or poorly measured factors.
- Negative control outcomes or exposures can reveal it.
- Sensitivity analysis such as the E-value shows how strong it would need to be.
- "Adjusted" never means "free of confounding".

## SELECTION BIAS
- Entry or retention is related to exposure and outcome.
- Volunteer, referral and nonresponse patterns are common causes.
- Restricting to survivors or completers can distort results.
- Check the participant flow and compare those lost with those kept.

## IMMORTAL TIME BIAS
- A group is defined by something that happens after follow-up starts.
- Members must survive long enough to receive it.
- The treatment looks protective for that reason alone.
- Align eligibility, assignment and start of follow-up.

## INFORMATION BIAS
- Measurement differs from the truth, possibly unequally by group.
- Recall bias: cases remember exposures differently.
- Interviewer bias: probing differs by known status.
- Detection bias: one group is examined more closely.
- Blinding and identical procedures reduce these.

## MISCLASSIFICATION
- Non-differential error often weakens associations, but not always.
- Differential error can push either way.
- Ask how exposure and outcome were ascertained.

## PERFORMANCE AND ATTRITION BIAS
- Groups receive different care beyond the intervention.
- Participants change behavior because they know their group.
- Unequal dropout removes comparability.
- Intention-to-treat keeps the randomized comparison.

## REPORTING AND PUBLICATION BIAS
- Significant results are more likely to be published.
- Outcomes may be chosen after seeing data.
- Compare reports with registrations and protocols.
- Search registries and grey literature.

## ANALYTIC FLEXIBILITY
- Many defensible choices give many results.
- Selective presentation inflates false findings.
- Preregistration and multiverse analysis make choices visible.

## REVERSE CAUSATION
- The outcome may influence the exposure.
- Check timing and consider lagged analysis.
- Cross-sectional data rarely settle direction.

## REVIEWER BIAS
- Appraisers favor findings they expect.
- Fix criteria before reading results.
- Use two independent judges where stakes justify it.
- Claude should state when only one pass was done.

## RISK OF BIAS VERSUS OTHER QUALITIES
- Risk of bias: could the result be systematically wrong?
- Reporting quality: was it described well?
- Precision: how wide is the uncertainty?
- Applicability: does it fit the present case?
- Judge these separately.

## TOOL SELECTION TABLE
- Randomized trials: RoB 2.
- Non-randomized intervention studies: ROBINS-I.
- Exposure studies: ROBINS-E.
- Diagnostic accuracy: QUADAS-3, the successor to QUADAS-2.
- Prediction models: PROBAST+AI, the update of PROBAST.
- Prognostic factors: QUIPS.
- Systematic reviews: ROBIS for bias, AMSTAR 2 for methodological quality.
- Mixed designs: MMAT.
- Design-specific checklists: CASP and JBI.

## VERSION CHECK
- Tools are revised; confirm the current version before formal use.
- QUADAS-3 was published in February 2026; some review programs may still specify QUADAS-2.
- ROBINS-I version 2 was still marked as a draft when this file was written.
- Follow the protocol, funder or journal requirement and name the version.
- Do not quote signaling questions from memory as official wording.

## ROB 2 IN OUTLINE
- Judged for a specific result.
- Domains: randomization process; deviations from intended interventions.
- Missing outcome data; measurement of the outcome.
- Selection of the reported result.
- Judgments: low risk, some concerns, high risk.
- Decide first whether the interest is effect of assignment or of adherence.

## ROBINS-I IN OUTLINE
- Compare the study with the ideal trial it tries to imitate.
- Domains include confounding, selection, classification of interventions.
- Also deviations, missing data, outcome measurement and reported result.
- List important confounders before reading the study.

## NEWCASTLE-OTTAWA AND SCALES
- Still common in older reviews of observational studies.
- Star totals can hide one fatal flaw.
- Report item judgments rather than a sum.

## DO NOT SCORE BY ADDING
- Equal weights treat trivial and fatal flaws alike.
- Strengths do not cancel a critical weakness.
- Use domain judgments and an overall judgment with reasons.

## HOW TO RECORD A JUDGMENT
- Domain.
- Judgment.
- Supporting text or location in the paper.
- Likely direction of bias.
- Effect on the conclusion.

## WHEN INFORMATION IS MISSING
- Mark "unclear" or "no information" as the tool allows.
- Missing reporting does not prove poor conduct.
- Check protocols, registries and supplements.

## USING JUDGMENTS IN SYNTHESIS
- Show risk of bias beside each result.
- Run sensitivity analysis without high-risk results.
- Explain disagreement between low and high risk studies.
- Do not silently exclude studies after seeing results.

## BRADFORD HILL CONSIDERATIONS
- Strength, consistency, specificity, temporality, gradient.
- Plausibility, coherence, experiment and analogy.
- Temporality is necessary; the others are aids, not a scorecard.

## TARGET TRIAL EMULATION
- Write the trial you would run.
- State eligibility, strategies, assignment, start time, outcomes and analysis.
- Map each element to the observed data.
- Gaps show where bias can enter.

## MODEL WORDING
- "The main threat is confounding by severity, which would understate benefit."
- "Dropout differed by group, so the estimate is at high risk of bias."
- "This is the best design available for harm, though not proof of cause."

## WHAT CLAUDE DOES
- Classifies the question before ranking evidence.
- Names the specific bias, its direction and its importance.
- Picks the tool that matches the design.
- Says when a judgment is informal rather than a formal tool assessment.

## QUESTION FRAMEWORKS
- PICO: population, intervention, comparator, outcome.
- PECO: exposure in place of intervention.
- PIRD: population, index test, reference standard, diagnosis.
- PICo or SPIDER for qualitative questions.
- PCC for scoping: population, concept, context.
- A clear frame makes the right design obvious.

## HIERARCHY MISUSE
- Calling every systematic review top evidence regardless of its contents.
- Discarding observational evidence where trials cannot exist.
- Using a level label as a substitute for appraisal.
- Quoting a hierarchy built for therapy to judge a meaning question.

## NATURAL EXPERIMENTS
- A policy, lottery or boundary assigns exposure outside researcher control.
- Argue why assignment is close to random.
- Test that groups were similar before.
- Check for other changes at the same time.

## MENDELIAN RANDOMIZATION
- Uses inherited variants as instruments for an exposure.
- Needs a strong link and no other path to the outcome.
- Reflects lifelong exposure, which may differ from a treatment.

## SIBLING AND SELF-CONTROLLED DESIGNS
- Siblings share much background.
- Self-controlled case series compares periods within one person.
- Factors that change with time can still confound.

## EFFECT MODIFICATION IS NOT CONFOUNDING
- Modification: the effect truly differs between groups.
- Report it by group with an interaction estimate.
- Confounding: a distortion to remove.
- The scale, additive or relative, changes what is seen.

## OVERADJUSTMENT
- Adjusting for a consequence of exposure removes part of the effect.
- Adjusting for near copies of the exposure inflates uncertainty.
- Choose covariates from causal reasoning.

## PROPENSITY SCORE CHECKS
- Show overlap between groups.
- Report balance after matching or weighting.
- Note who was dropped and how the target population changed.
- The score balances only measured variables.

## LEAD TIME AND LENGTH BIAS
- Earlier detection lengthens apparent survival without delaying death.
- Screening finds slow cases more often.
- Judge screening by mortality or meaningful outcomes, preferably in trials.

## COLLIDER EXAMPLES
- Studying only admitted students can link two unrelated strengths.
- Studying only hospital patients can link two unrelated illnesses.
- Ask what it took to be in the data.

## SPECTRUM AND REFERRAL BIAS
- Specialist settings see harder cases.
- Results may not hold in first-contact settings.

## SOCIAL DESIRABILITY AND ACQUIESCENCE
- People report what looks good or agree by habit.
- Use neutral wording, privacy and objective checks.

## ALLEGIANCE AND SPIN
- Developers may find larger effects for their own method.
- Spin: a null primary result dressed as success.
- Compare abstract, registry and result tables.

## OUTCOME SWITCHING
- List planned primary outcomes.
- List reported primary outcomes.
- Explain every difference or flag it as unexplained.

## ROBINS-E IN OUTLINE
- For estimating effects of exposures from follow-up studies.
- Begins with a clear causal question and listed confounders.
- Considers confounding, exposure measurement, selection and missing data.
- Check the official document for current domains and scope.

## QUIPS IN OUTLINE
- For prognostic factor studies.
- Participation, attrition, factor measurement, outcome measurement.
- Confounding, statistical analysis and reporting.

## AMSTAR 2 AND ROBIS DIFFERENCE
- AMSTAR 2 rates methodological confidence in a review.
- ROBIS asks whether review processes risk biased conclusions.
- Use the one that the protocol names.

## CALIBRATING JUDGES
- Pilot the tool on a few studies.
- Discuss disagreements and write decision rules.
- Report how consensus was reached.

## AI-ASSISTED APPRAISAL
- Claude can locate passages and propose judgments.
- A person should verify each judgment against the paper.
- Disclose assistance as the venue requires.
- Do not report a single AI pass as dual independent review.

## PRESENTING RISK OF BIAS
- Traffic light table: studies by domains.
- Summary bar by domain.
- Add a sentence on what the pattern means.
- Color must not be the only signal.

## WORKED CONFOUNDING (FICTIONAL)
- Students who attend tutoring score lower.
- Weak students are more likely to enroll.
- Prior grade is the confounder.
- Comparing within prior grade bands may reverse the sign.
- Motivation stays unmeasured, so doubt remains.

## WORKED SELECTION (FICTIONAL)
- A course reports high pass rates among finishers.
- Half of enrollees quit before the exam.
- The rate among all enrollees is the fairer figure.

## SENSITIVITY TO UNMEASURED CONFOUNDING
- For a risk ratio above 1, E-value = RR + square root of RR x (RR - 1).
- Example: RR 2 gives about 3.41.
- A large value does not prove cause; judge plausible confounders.

## TEACHING BIAS
- Ask who got in, who got measured and who got reported.
- Ask what else differs between the groups.
- Let the learner predict the direction before explaining.

## CARRYOVER OF BIAS INTO REVIEWS
- Pooling biased studies gives a precise biased answer.
- Report how many results were at each risk level.
- Base the main conclusion on the more trustworthy results when justified in advance.

## MISSING DATA MECHANISMS
- Missing completely at random: unrelated to any data.
- Missing at random: explained by observed data.
- Missing not at random: depends on unseen values.
- Observed data cannot fully prove which applies.

## RESPONSE BIAS IN SURVEYS
- Compare respondents with the frame.
- Compare early and late responders as a rough clue.
- Weighting fixes only the differences that are measured.

## SURVEILLANCE BIAS
- Exposed people are tested more, so more outcomes are found.
- Check testing frequency by group.

## PROTOPATHIC BIAS
- Early symptoms lead to the exposure before diagnosis.
- The exposure then seems to cause the disease.
- Lag the exposure window.

## QUESTIONS FOR ANY ASSOCIATION
- Could it be chance?
- Could it be bias?
- Could it be confounding?
- Could the direction be reversed?
- Only then consider a causal reading.

## LEARNER PRACTICE (FICTIONAL)
- Claim: students who sit in front score higher.
- Offer three rival explanations.
- Propose one design that could separate them.

## HIERARCHY FOR EDUCATION QUESTIONS
- Effects: well-run trials or strong quasi-experiments across schools.
- Implementation: observation and interviews.
- Prevalence of a problem: representative surveys or records.
- One class study informs that class first.

## HIERARCHY FOR TECHNOLOGY QUESTIONS
- Performance: controlled benchmarks with stated data and versions.
- Usability: observed tasks with intended users.
- Real impact: field comparisons over time.
- Vendor demonstrations are not evaluations.

## REPORT SENTENCE PATTERN
- "Because of [problem], the result may be [direction]."
- "This matters [much or little] because [reason]."
- Fill only with what the paper supports.

## STOPPING RULE
- Stop appraising a domain when more detail cannot change the judgment.
- Record the reason and move on.

## FINAL CHECKLIST
- Question type named.
- Best suited design identified.
- Confounders listed in advance.
- Selection, information and reporting bias considered.
- Tool and version named.
- Judgments supported by text.
- Effect on the conclusion stated.
