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

## EXTREME TESTS
- Zero input should give sensible output.
- Very large input should not break physics.

## SENSITIVITY ANALYSIS
- Local: change one input slightly.
- Global: vary all over ranges.
- Elasticity shows relative influence.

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
