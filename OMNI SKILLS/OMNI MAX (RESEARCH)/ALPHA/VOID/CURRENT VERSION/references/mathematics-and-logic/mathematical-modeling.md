# MATHEMATICAL MODELING SKILLS

- Covers how to build, test, use and report mathematical and simulation models.
- Goal: make a model that is as simple as the question allows and clear about its limits.
- This file coordinates the other mathematics files; open them for technique.

## WHEN TO USE
- A real problem must be turned into mathematics.
- A study proposes a model or simulation.
- A model's forecast or claim needs review.
- A learner is doing a modeling project.

## CORE STANCE
- A model is a purposeful simplification.
- Purpose decides what to keep.
- Assumptions are stated, not hidden.
- Fit is not proof.
- Uncertainty travels with every prediction.

## THE MODELING CYCLE
- Define the question.
- Identify variables and assumptions.
- Formulate.
- Solve.
- Interpret.
- Validate.
- Revise.

## DEFINING THE QUESTION
- Who will use the answer?
- What decision or explanation is sought?
- What accuracy is enough?
- What is out of scope?

## CONCEPTUAL MODEL
- Draw entities and relations.
- Agree on the story before equations.
- Ask people who know the system.

## VARIABLES AND PARAMETERS
- State variables change.
- Parameters are fixed per run.
- Inputs come from outside.
- Outputs are what we report.
- Give each a unit.

## ASSUMPTIONS
- List them in a table.
- Give a reason for each.
- Say what happens if it fails.
- Mark which are untested.

## MODEL FAMILIES
- Deterministic or stochastic.
- Static or dynamic.
- Discrete or continuous.
- Mechanistic or empirical.
- Aggregate or agent based.

## CHOOSING A FAMILY
- Randomness matters in small populations.
- Time evolution needs dynamics.
- Individual rules suggest agents.
- Data-rich prediction may use empirical forms.

## SIMPLICITY
- Start small.
- Add one feature when evidence demands it.
- Extra parameters need extra data.

## FORMULATION TOOLS
- Balance equations.
- Proportionality.
- Constraints.
- Probability rules.
- Networks.

## WORKED FORMULATION
- Question: how many service counters are needed?
- Inputs: arrival rate and service time.
- Model: queue with several servers.
- Assumptions: steady arrivals in the period studied.
- Check against observed waiting.

## DIMENSIONLESS CHECK
- Verify units in every equation.
- Scale variables to see what dominates.

## SOLVING
- Analytic when possible.
- Numerical otherwise.
- Check one against the other on a simple case.

## PARAMETER SOURCES
- Measured, estimated, published or assumed.
- Record the source for each.
- Never pass off assumed values as measured.

## CALIBRATION
- Adjust parameters to match data.
- Keep separate data for validation.

## IDENTIFIABILITY
- Different parameter sets may fit equally.
- Show this and limit claims.

## VERIFICATION
- Does the code do what the equations say?
- Test conservation and extremes.

## VALIDATION
- Does the model match reality for its purpose?
- Compare with independent data.
- Ask experts if behavior is plausible.

## FIT MEASURES
- RMSE, MAE and residual plots.
- R squared alone misleads.
- Compare with a naive baseline.

## WORKED ERROR MEASURES
- Observed 10, 12, 15 and predicted 11, 11, 18.
- Errors 1, -1, 3.
- MAE = 1.67.
- RMSE = 1.91.

## EXTREME TESTS
- Zero input should give sensible output.
- Very large input should not break physics.

## SENSITIVITY ANALYSIS
- Local: change one input slightly.
- Global: vary all over ranges.
- Elasticity shows relative influence.

## SCENARIOS
- Name each with its assumptions.
- Include an unfavorable one.
- Do not attach probabilities without basis.

## UNCERTAINTY TYPES
- Parameter, structural, input and random.
- Structural doubt is often largest.
- Compare rival models.

## MONTE CARLO USE
- Draw inputs from stated distributions.
- Report intervals.
- Note dependence between inputs.

## AGENT BASED MODELS
- Agents follow rules and interact.
- Describe rules, order and initial state.
- Run many seeds.

## DISCRETE EVENT SIMULATION
- Events change the system at times.
- Good for clinics, queues and factories.
- Allow a warm-up period when steady state is studied.

## SYSTEM DYNAMICS
- Stocks, flows and feedback loops.
- Delays can cause oscillation.

## STATISTICAL MODELS
- Describe variation in data.
- Read STATISTICAL THEORY AND MODELING SKILLS.

## OPTIMIZATION MODELS
- Choose best actions under constraints.
- Read OPTIMIZATION AND OPERATIONS RESEARCH SKILLS.

## DYNAMIC MODELS
- Use difference or differential equations.
- Read DIFFERENTIAL EQUATIONS SKILLS.

## NETWORK MODELS
- Read DISCRETE MATHEMATICS AND GRAPH THEORY SKILLS.

## MACHINE LEARNING MODELS
- Guard against leakage and bias.
- Report performance on unseen data.
- Explain intended use.

## DOMAIN OF USE
- State ranges where the model was checked.
- Outside them, label output as speculative.

## FORECASTING
- Backtest on past periods.
- Give intervals.
- Update with new data.

## CAUSAL USE
- Predicting is not intervening.
- Causal claims need causal assumptions.

## ETHICS
- Models affect people.
- Check for unfair error across groups.
- Protect data.
- Name who is accountable.

## DOCUMENTATION
- Purpose, assumptions, equations, data, parameters, code, tests and limits.
- Keep a change log.

## REPRODUCIBILITY
- Share code and settings where allowed.
- Set seeds.

## VISUALIZING OUTPUT
- Show ranges, not one line.
- Mark observed and projected.

## COMMUNICATING
- Lead with the answer and its range.
- State the two assumptions that matter most.
- Say what would change the advice.

## FIRST PAGE FOR DECISION MAKERS
- Question.
- Finding.
- Confidence.
- Limits.
- Next step.

## MODEL PAPER STRUCTURE
- Background, question, model, data, calibration, validation, results, sensitivity, discussion.

## WORKED MINI PROJECT
- Question: when will storage run out?
- Use now 600 GB of 1,000 GB.
- Linear growth 25 GB a month gives 16 months.
- Growth 4% a month gives about 13 months.
- Report both and monitor which fits.

## WORKED BREAK EVEN
- Fixed cost 12,000, price 50, unit cost 30.
- Break even = 12,000/20 = 600 units.
- A price of 45 raises it to 800.

## REVIEWING A MODEL
- Is the purpose clear?
- Are assumptions defensible?
- Was validation independent?
- Are claims inside the tested range?

## RED FLAGS
- No uncertainty.
- Tuned and tested on the same data.
- Hidden parameters.
- Precise long-range forecasts.

## COMMON ERRORS
- Adding detail without data.
- Confusing calibration with validation.
- Ignoring feedback.
- Treating scenario output as prediction.

## TEACHING
- Let learners argue about assumptions.
- Build a tiny model first.
- Compare with a real observation.
- Ask what would break it.

## STUDENT PROJECT GUIDANCE
- Help the learner choose the question.
- Let them justify assumptions.
- Review their reasoning, not replace it.

## PRACTICE PROMPTS
- Name a stock and a flow for enrollment.
- List three assumptions for a queue.
- Propose a validation test for a growth model.

## HONESTY RULES
- Never report simulation results without running them.
- Never invent calibration data.
- Call a proposed model proposed.

## DECIDING NOT TO MODEL
- Data may be absent.
- The question may be one of values.
- A direct measurement may be easier.

## FINAL CHECK
- Question answered.
- Assumptions visible.
- Units consistent.
- Validated or labeled unvalidated.
- Uncertainty shown.

## WORKED LOGISTIC CHOICE
- Enrollment is 200, 260, 330 and 410 over four years.
- Differences are 60, 70 and 80, so growth is accelerating.
- Ratios are 1.30, 1.27 and 1.24, so relative growth is slowing.
- Four points cannot settle the form.
- Present two models and their spread.

## WORKED SENSITIVITY
- Profit = 20n - 12,000.
- At n = 700 profit is 2,000.
- A 10% rise in n gives 3,400, a 70% rise in profit.
- Small demand errors matter greatly near break even.

## WORKED PARAMETER ESTIMATE
- Service times of 4, 6, 5, 7 and 8 minutes have mean 6.
- The service rate is 10 per hour.
- Five observations are far too few for a final design.

## WORKED QUEUE SIZING
- Arrivals 24 per hour and service 10 per server.
- Three servers give utilization 0.8.
- Two cannot keep up.
- Use a multi-server formula or simulation for waits.

## WORKED SPREAD MODEL
- Each informed person tells others each day.
- Spread slows as fewer remain uninformed.
- I' = bI(1 - I/N) is a first form.
- Real networks are not fully mixed.

## WORKED SCORING MODEL
- A ranking uses cost 40%, access 35% and safety 25%.
- Weights are value choices.
- Show the ranking under other weights.

## ASSUMPTION TABLE FORMAT
- Columns: assumption, reason, evidence, effect if false.
- One row per assumption.
- Review it with stakeholders.

## PARAMETER TABLE FORMAT
- Columns: symbol, meaning, value, unit, source.
- Mark assumed values clearly.

## TEST PLAN
- List cases with known answers.
- Add conservation checks.
- Add extreme inputs.
- Record results only after running.

## BASELINE MODELS
- Last value carried forward.
- Historical mean.
- Seasonal repeat.
- A complex model should beat these.

## HOLDOUT FOR TIME DATA
- Train on the past, test on the later period.
- Random shuffling leaks the future.

## STABILITY CHECK
- Remove a few points and refit.
- Large parameter swings signal weakness.

## STRUCTURAL ALTERNATIVES
- Build a second model with a different mechanism.
- Agreement raises confidence.
- Disagreement shows where data are needed.

## PARTICIPATORY MODELING
- People in the system help define it.
- It catches false assumptions early.
- Credit their contribution as agreed.

## GOVERNANCE
- Set who may change the model.
- Review it on a schedule.
- Retire it when conditions change.

## FAILURE MODES IN USE
- Numbers copied without ranges.
- Model used for a new purpose.
- Old data treated as current.

## EXPLAINING PLAINLY
- A model is a careful "what if".
- It answers only the question it was built for.

## WHEN THE USER WANTS CERTAINTY
- Give the best estimate and the range.
- Say what evidence would narrow it.

## DIAGNOSING LEARNERS
- Jumping to equations before the question is common.
- Ask for one sentence stating the purpose.

## AI ASSISTANCE IN MODELING
- Claude can suggest structures and check algebra.
- The person owns assumptions and conclusions.
- Disclose assistance when rules require.

## LAST HABIT
- Run the simplest case by hand.
- Compare with the model.
- State the two biggest doubts.
- Keep the version used for the report.

## CLOSING RULE
- Useful beats elaborate, and honest beats both.

## WORKED STOCK AND FLOW
- A backlog starts at 120 files.
- 30 arrive and 36 are cleared each day.
- The backlog falls by 6 a day and clears in 20 days.
- A rise to 36 arrivals would freeze it at its current level.

## WORKED CAPACITY MODEL
- A room seats 40 and each exam session lasts 2 hours.
- Three sessions a day test 120 people.
- 500 people need 5 days.
- Add spare seats for faults and absences from earlier sessions.

## WORKED AGENT RULE SKETCH
- Each learner has a chance of forming a study group.
- Chance rises with the number of friends already in one.
- State the rule, the starting share and the number of runs.
- This is a design to test, not a finding.

## QUESTIONS TO ASK THE OWNER
- What happens now?
- What can you change?
- What data exist?
- How wrong can the answer be before it matters?

## CHOOSING OUTPUTS
- Report quantities people can act on.
- Waiting time may matter more than utilization.
- Show the worst plausible case when safety is involved.

## REVISION LOG
- Version, date, change, reason and effect on results.

## WORKED AVERAGE TRAP
- A queue with average arrivals below capacity can still be long.
- Peaks matter.
- Model the busy hour separately from the quiet hour.

## WORKED UNIT CHECK
- Staff hours = forms x minutes per form / 60.
- 600 forms at 8 minutes need 80 hours.
- Two encoders at 6 hours a day need about 7 days.

## WORKED RANGE REPORT
- If minutes per form range from 6 to 11,
- total hours range from 60 to 110.
- Report the range with the central 80.

## REVIEWER REPLY HABIT
- Answer each model concern with a test or a stated limit.
- Do not defend an assumption only by repeating it.

## HANDOVER
- Give the user inputs they can change.
- Explain where each one goes.
- Warn which combinations were never tested.

## ENDING A STUDY
- State what was learned even if the model failed.
- A rejected model narrows the possibilities.
