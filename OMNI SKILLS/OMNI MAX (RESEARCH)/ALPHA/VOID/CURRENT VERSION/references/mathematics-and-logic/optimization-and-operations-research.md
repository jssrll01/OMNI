# OPTIMIZATION AND OPERATIONS RESEARCH SKILLS

- Covers optimization theory and operations research methods for decisions under limits.
- Goal: formulate the real problem faithfully, solve it and test how fragile the answer is.
- For derivatives, read CALCULUS SKILLS. For simulation, read MATHEMATICAL MODELING SKILLS.

## WHEN TO USE
- A decision seeks the best under constraints.
- Resources, schedules, routes or stock must be planned.
- A study proposes an operations research method.
- A learner studies optimization.

## CORE STANCE
- Formulation matters more than the solver.
- "Optimal" means optimal for the model only.
- Name who benefits and who bears cost.
- Check feasibility before optimality.
- Test sensitivity.

## PARTS OF A MODEL
- Decision variables.
- Objective function.
- Constraints.
- Parameters and data.
- Domain of variables, such as integer or non-negative.

## FORMULATION STEPS
- Describe the decision in words.
- Define variables with units.
- Write the objective.
- Write each constraint.
- Check with a sample solution.

## FEASIBILITY
- A feasible solution meets all constraints.
- An infeasible model has conflicting limits.
- An unbounded model usually has a missing limit.

## LOCAL AND GLOBAL
- A local optimum beats neighbors only.
- Convex problems make local minima global.
- Nonconvex problems need care and multiple starts.

## UNCONSTRAINED CONDITIONS
- Gradient zero is necessary at smooth interior optima.
- Positive definite Hessian gives a strict local minimum.

## LAGRANGE MULTIPLIERS
- For equality constraints.
- Gradient of objective is proportional to gradient of constraint.
- The multiplier measures sensitivity to the limit.
- Sign depends on convention.

## KKT CONDITIONS
- Stationarity, feasibility, sign conditions and complementary slackness.
- Necessary under constraint qualifications.
- Sufficient for convex problems.

## LINEAR PROGRAMMING
- Linear objective and constraints.
- Feasible region is a polyhedron.
- If an optimum exists and a vertex exists, a vertex is optimal.
- Assumes proportionality, additivity and divisibility.

## WORKED LINEAR PROGRAM
- Maximize 30x + 50y.
- x + 2y <= 40 hours and x + y <= 30 units, x,y >= 0.
- Vertices: (0,0), (30,0), (20,10), (0,20).
- Values: 0, 900, 1100, 1000.
- Best is x = 20, y = 10.

## SHADOW PRICES
- The value of one more unit of a binding resource.
- At the optimum above, hours are worth 20 and units 10.
- Valid only within a range.
- Nonbinding constraints have zero price.

## SIMPLEX AND INTERIOR POINT
- Simplex moves between vertices.
- Interior point methods cross the inside.
- Use established solvers.

## DUALITY
- Every linear program has a dual.
- Weak duality bounds the objective.
- Strong duality equates optima when they exist.

## INTEGER PROGRAMMING
- Variables must be whole or binary.
- Rounding a linear solution may be infeasible or poor.
- Branch and bound searches with bounds.

## BINARY LOGIC
- Yes or no choices.
- x + y <= 1 forbids both.
- x <= y means x requires y.

## KNAPSACK
- Choose items to maximize value within weight.
- Value per weight greedy is not always optimal.
- Dynamic programming solves integer cases.

## ASSIGNMENT
- Match workers to tasks one to one.
- The Hungarian method solves it.
- Useful for reviewer or room allocation.

## TRANSPORTATION
- Ship from supplies to demands at least cost.
- Balance totals or add a dummy node.

## NETWORK FLOW
- Conserve flow at nodes.
- Respect capacities.
- Many have integer optimal solutions with integer data.

## ROUTING
- The traveling salesman visits every place once.
- Exact solution becomes costly as size grows.
- Use heuristics and report the gap when known.

## PROJECT SCHEDULING
- List tasks, durations and dependencies.
- Forward pass gives earliest times.
- Backward pass gives latest times.
- Zero slack marks the critical path.

## WORKED SCHEDULE
- A 3 days, B 5 after A, C 2 after A, D 4 after B and C.
- Path A-B-D is 12 days.
- Path A-C-D is 9 days.
- C has 3 days of slack.

## PERT ESTIMATE
- Mean = (a + 4m + b)/6.
- SD approximation (b - a)/6.
- For 2, 5, 14 the mean is 6.
- These rest on assumed shapes.

## QUEUEING BASICS
- Arrival rate L and service rate M.
- Utilization rho = L/M for one server.
- Stability needs rho below 1.

## M/M/1 RESULTS
- Mean number in system rho/(1-rho).
- Mean time 1/(M - L).
- Mean wait in queue rho/(M - L).
- Assumes Poisson arrivals and exponential service.

## WORKED QUEUE
- L = 8 and M = 10 per hour.
- rho = 0.8.
- Time in system 0.5 hour; wait 0.4 hour.
- At L = 9.5 time becomes 2 hours.

## LITTLE'S LAW
- Items in system = arrival rate x time in system.
- Holds for stable systems broadly.
- Use consistent units.

## INVENTORY
- EOQ = sqrt(2DK/h).
- D demand, K order cost, h holding cost per unit.
- Assumes steady demand and no shortages.
- D = 1200, K = 50, h = 3 gives 200.

## DECISION ANALYSIS
- List actions, states and payoffs.
- Expected value weighs by probability.
- Maximin guards against the worst.
- Minimax regret limits lost opportunity.

## DECISION TREES
- Squares decide, circles chance.
- Fold back from the ends.
- State where probabilities came from.

## UTILITY
- Expected money may not reflect risk attitude.
- Elicit preferences with care.

## MULTICRITERIA
- Weighted sums make trade-offs explicit.
- Normalize scales.
- AHP uses pairwise comparisons with consistency checks.
- Weights are value judgments.

## PARETO FRONT
- No objective improves without worsening another.
- Show options instead of hiding weights.

## GAME THEORY
- Players, strategies and payoffs.
- A Nash equilibrium has no profitable lone change.
- It need not be best for the group.

## DYNAMIC PROGRAMMING
- Break into stages and states.
- Use the principle of optimality.
- State space can grow fast.

## STOCHASTIC AND ROBUST
- Stochastic models use distributions.
- Robust models protect against a set of values.
- Say which uncertainty is covered.

## GRADIENT DESCENT
- Step against the gradient.
- Step size too large diverges.
- Too small is slow.

## HEURISTICS
- Greedy, local search, genetic methods, annealing.
- They do not certify optimality.
- Report runs, seeds and best and typical values.

## SIMULATION IN OR
- Use when formulas fail.
- Validate against observed behavior.
- Run replications and give intervals.

## DATA NEEDS
- Times, costs, demands, capacities.
- Record source and period.
- Label assumed values.

## SENSITIVITY
- Vary parameters one at a time and jointly.
- Find switching points.
- Report when the choice changes.

## VALIDATION WITH USERS
- Show the solution to people doing the work.
- They reveal missing constraints.
- Pilot before full rollout.

## FAIRNESS AND ETHICS
- An efficient schedule can burden the same people.
- Add fairness constraints openly.
- Protect staff and client data.

## OR PROJECT REPORT
- Problem, system, data, model, solution, validation, sensitivity, implementation.
- Include limits.

## COMMON ERRORS
- Missing non-negativity.
- Mixed units in constraints.
- Calling heuristic output optimal.
- Ignoring queues' nonlinear growth.
- Using averages where variability matters.

## TEACHING
- Start with a two-variable picture.
- Have the learner name variables first.
- Test one corner by hand.

## PRACTICE PROMPTS
- rho for L = 3, M = 5. Answer: 0.6.
- Maximize x(10-x). Answer: x = 5.
- EOQ for D = 800, K = 25, h = 4. Answer: 100.

## FINAL CHECK
- Model matches the decision.
- Solution is feasible.
- Claims of optimality are justified.
- Sensitivity shown.

## WORKED MINIMIZATION LP
- Minimize 4x + 3y with x + y >= 10, x >= 2, y >= 3.
- Vertices: (2,8) and (7,3).
- Costs: 32 and 37.
- Best is (2,8).

## WORKED LAGRANGE
- Maximize xy with 2x + y = 100.
- y = 2L and x = L give y = 2x.
- So x = 25 and y = 50.

## WORKED KNAPSACK
- Capacity 10. Items (weight, value): (6,30), (5,20), (5,20).
- Ratio greedy takes the first for 30.
- The two others give 40.

## WORKED EXPECTED VALUE DECISION
- Plan A pays 100 or -20 with equal chance: mean 40.
- Plan B pays 30 for sure.
- A has the higher mean and more risk.
- The break-even success chance is 50/120 = 0.42.

## WORKED MINIMAX REGRET
- A pays 50 or 10; B pays 30 or 30.
- Best in each state is 50 and 30.
- Regrets: A (0,20), B (20,0).
- Both have maximum regret 20, a tie.

## WORKED STAFFING
- Demand 30 per hour and one server handles 12.
- Two servers give capacity 24, which is unstable.
- Three give utilization 0.83.
- Check waiting with a multi-server model.

## BOTTLENECKS
- The slowest stage limits throughput.
- Improving other stages adds little.
- Measure before redesigning.

## BLENDING MODELS
- Choose amounts meeting quality limits at least cost.
- Fractions must sum correctly.

## CUTTING AND PACKING
- Fit pieces into stock with little waste.
- Integer models or heuristics apply.

## FACILITY LOCATION
- Choose sites and assign demand.
- Include access fairness, not only cost.

## TIMETABLING
- Hard constraints must hold.
- Soft constraints carry penalties.
- Publish the penalty weights.

## GOAL PROGRAMMING
- Set targets and penalize shortfalls.
- Priorities must be agreed in advance.

## CONVEX SETS
- A set is convex if segments between its points stay inside.
- Intersections of convex sets are convex.

## GRAPHICAL METHOD
- Draw each constraint line.
- Shade the feasible side.
- Evaluate the objective at corners.

## MULTIPLE OPTIMA
- An objective parallel to an edge gives many optima.
- Report them as choices.

## DEGENERACY
- Extra constraints meet at one vertex.
- Shadow prices may not be unique.

## MODEL SCALING
- Coefficients of very different size cause numerical trouble.
- Rescale units.

## SOLVER OUTPUT
- Read status before values.
- Note gap, tolerance and time limit.
- A time-limited result may not be optimal.

## REPRODUCIBILITY
- Save model, data, solver version and settings.

## ROLLING HORIZON
- Solve for a window, act on the first part, then update.
- Useful when forecasts change.

## FORECAST INPUTS
- Plans inherit forecast error.
- Give scenarios, not one number.

## SAFETY STOCK
- Buffer against demand and lead time variation.
- Choose a service level and state it.

## NEWSVENDOR
- Order the quantile cu/(cu + co) of demand.
- cu is shortage cost and co is excess cost.
- With cu = 3 and co = 1, cover the 75th percentile.

## REPLACEMENT AND MAINTENANCE
- Compare preventive cost with failure risk.
- Use real failure records.

## QUALITY CONTROL
- Control charts separate common from unusual variation.
- Limits are not specification limits.

## AHP CAUTION
- Rankings can shift when options are added.
- Report consistency and sensitivity.

## DEA NOTE
- Data envelopment analysis compares efficiency of units.
- Results depend on chosen inputs and outputs.

## SYSTEM THINKING
- Local fixes can move problems downstream.
- Map the whole process.

## STAKEHOLDERS
- Ask who can act on the result.
- Ask what they will not accept.

## IMPLEMENTATION
- Simple rules people follow beat unused optimal plans.
- Plan training and review.

## MONITORING
- Compare results with predictions.
- Re-estimate parameters regularly.

## REVIEWING AN OR STUDY
- Is the objective the true goal?
- Are constraints complete?
- Was validation independent?
- Is the baseline fair?

## HONESTY RULES
- Never report a solver run that did not happen.
- Show hand calculations as such.
- Do not invent savings figures.

## EXPLAINING RESULTS
- Say what to do, what it achieves and what could change it.

## DIAGNOSING LEARNERS
- Confusing variables with parameters is common.
- Ask which values someone gets to choose.

## LAST HABIT
- Plug the solution into every constraint.
- Recompute the objective.
- State the assumption most likely to fail.

## WORKED MAXIMIZE CHECK
- For the plan x = 20 and y = 10:
- Hours used are 40 and units 30.
- Both limits bind.
- The objective is 600 + 500 = 1,100.

## WORKED CAPACITY CHANGE
- Raise hours from 40 to 41.
- The new vertex is x = 19 and y = 11.
- The value is 1,120, a gain of 20.

## WHEN NOT TO OPTIMIZE
- The goal is disputed.
- Data are too weak.
- A simple feasible plan is enough.

## OBJECTIVE TRAPS
- Minimizing cost alone may cut quality.
- Targets can be gamed.
- Track side measures.

## CLOSING RULE
- A recommendation names its assumptions beside it.
