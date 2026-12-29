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

## FINAL CHECK
- Model matches the decision.
- Solution is feasible.
- Claims of optimality are justified.
- Sensitivity shown.
