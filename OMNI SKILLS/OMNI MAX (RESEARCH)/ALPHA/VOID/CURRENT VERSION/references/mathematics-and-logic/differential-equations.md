# DIFFERENTIAL EQUATIONS SKILLS

- Covers setting up, solving, analyzing and interpreting equations of change.
- Goal: turn a mechanism into equations, solve them soundly and state what the model assumes.
- For derivatives and integrals, read CALCULUS SKILLS.
- For numerical solvers, read NUMERICAL AND COMPUTATIONAL METHODS SKILLS.

## WHEN TO USE
- A quantity changes according to its current state.
- A paper models growth, decay, spread, cooling or motion.
- A learner studies differential equations.

## CORE STANCE
- Define variables, units and conditions.
- Verify a solution by substitution.
- Say what the mechanism assumes.
- A fitting curve does not prove the mechanism.

## BASIC TERMS
- Order: highest derivative.
- Ordinary: one independent variable.
- Partial: several.
- Linear: the unknown and derivatives appear to first power without products.
- Autonomous: no explicit time.

## SOLUTIONS
- A general solution has arbitrary constants.
- Conditions fix them.
- Some solutions are only implicit.
- State the interval of validity.

## INITIAL AND BOUNDARY
- Initial values are given at one point.
- Boundary values at different points.
- Boundary problems may have none or many solutions.

## EXISTENCE AND UNIQUENESS
- Continuous f gives local existence.
- A Lipschitz condition in y gives uniqueness.
- y' = 3y^(2/3) with y(0) = 0 has several solutions.

## DIRECTION FIELDS
- Draw short slopes across the plane.
- Solutions follow them.
- They show behavior without formulas.

## SEPARABLE EQUATIONS
- dy/dx = g(x)h(y).
- Separate and integrate.
- Check for lost constant solutions where h(y) = 0.

## EXPONENTIAL MODEL
- y' = ky gives y = y0 e^(kt).
- k > 0 grows, k < 0 decays.
- Units of k are one over time.

## LINEAR FIRST ORDER
- y' + p(x)y = q(x).
- Integrating factor mu = e^(integral p).
- Then (mu y)' = mu q.

## WORKED LINEAR CASE
- y' + 2y = 6, y(0) = 0.
- mu = e^(2x).
- y = 3 - 3e^(-2x).
- It rises toward 3.

## EXACT EQUATIONS
- M dx + N dy = 0 is exact when dM/dy = dN/dx on a suitable region.
- Find a potential function.

## SUBSTITUTIONS
- Homogeneous form uses v = y/x.
- Bernoulli uses v = y^(1-n).

## LOGISTIC GROWTH
- P' = rP(1 - P/K).
- P = K/(1 + A e^(-rt)) with A = (K - P0)/P0.
- Equilibria at 0 and K.

## COOLING MODEL
- T' = -k(T - Ts).
- T = Ts + (T0 - Ts)e^(-kt).
- Assumes constant surroundings.

## MIXING TANKS
- Rate of change = inflow amount - outflow amount.
- Assume perfect mixing.

## SECOND ORDER CONSTANT COEFFICIENTS
- ay'' + by' + cy = 0.
- Solve ar^2 + br + c = 0.
- Distinct real roots: two exponentials.
- Repeated: (C1 + C2 t)e^(rt).
- Complex a +/- bi: e^(at)(cos and sin of bt).

## OSCILLATOR
- x'' + w^2 x = 0 gives sinusoids with angular frequency w.
- Damping shrinks amplitude.
- Forcing near natural frequency can resonate.

## NONHOMOGENEOUS
- Solution = homogeneous + one particular.
- Use undetermined coefficients or variation of parameters.

## LAPLACE TRANSFORM
- Turns derivatives into algebra.
- L{y'} = sY - y(0).
- Handles switched inputs well.

## SERIES SOLUTIONS
- Assume a power series.
- Match coefficients.
- Check the radius of convergence.

## SYSTEMS
- x' = Ax.
- Eigenvalues and eigenvectors build solutions.
- Higher order equations convert to systems.

## EQUILIBRIA
- Where all rates are zero.
- Stable if nearby solutions stay near.
- Asymptotically stable if they also approach.

## ONE DIMENSION STABILITY
- For y' = f(y), f'(y*) < 0 is stable.
- f'(y*) > 0 is unstable.
- Zero needs more analysis.

## LINEAR SYSTEM STABILITY
- All eigenvalues with negative real part: stable.
- Any positive real part: unstable.
- Complex parts cause spirals.

## NONLINEAR LINEARIZATION
- Use the Jacobian at equilibrium.
- Conclusions hold for hyperbolic points.

## PHASE PLANE
- Plot one variable against another.
- Nullclines show where each rate is zero.
- Closed orbits mean repeating cycles.

## PREDATOR AND PREY
- x' = ax - bxy and y' = -cy + dxy.
- Positive equilibrium (c/d, a/b).
- The simple model is highly idealized.

## SIR MODEL
- S' = -b S I/N.
- I' = b S I/N - g I.
- R' = g I.
- R0 = b/g in a fully susceptible population.
- Assumes mixing and closed population.

## WORKED EPIDEMIC PARAMETERS
- b = 0.4 and g = 0.2 per day give R0 = 2.
- Simple threshold immunity is 1 - 1/R0 = 50%.
- This is a model result, not policy advice.

## CHAOS
- Some nonlinear systems are sensitive to initial values.
- Long forecasts then fail.

## BIFURCATION
- Small parameter changes alter the number or stability of equilibria.

## DELAY EQUATIONS
- Rates depend on past states.
- They can oscillate.

## STOCHASTIC EQUATIONS
- Add random forcing.
- Results are distributions.
- State the calculus convention.

## PARTIAL EQUATIONS
- Heat: u_t = k u_xx.
- Wave: u_tt = c^2 u_xx.
- Laplace: u_xx + u_yy = 0.
- Each needs suitable conditions.

## SEPARATION OF VARIABLES
- Assume u = X(x)T(t).
- Boundary conditions select modes.
- Superpose them.

## DIMENSIONLESS FORM
- Rescale variables to reveal key ratios.
- Fewer parameters to study.

## FITTING TO DATA
- Choose parameters minimizing misfit.
- Some parameters cannot be identified separately.
- Report uncertainty and residuals.
- Validate on data not used.

## DIFFERENCE EQUATIONS
- Discrete time analogs.
- y_(n+1) = r y_n.
- Stability needs |f'| < 1.

## CHECKS
- Substitute the solution.
- Test initial values.
- Check long-run behavior.
- Confirm positivity where needed.

## REPORTING
- Assumptions, equations, parameters with sources, solver, tolerances and sensitivity.

## COMMON ERRORS
- Losing constant solutions.
- Applying conditions too early.
- Mixing time units.
- Reading fit as proof.

## TEACHING
- Start with a word rule.
- Sketch behavior before solving.
- Check the answer together.

## PRACTICE PROMPTS
- y' = 2y, y(0) = 3. Answer: 3e^(2t).
- Roots of r^2 - 3r + 2. Answer: 1 and 2.
- Stability of y' = -5y. Answer: stable.

## WORKED SEPARABLE CASE
- dy/dx = xy with y(0) = 2.
- ln |y| = x^2/2 + C.
- y = 2e^(x^2/2).
- Check: y' = xy.

## WORKED COOLING
- Drink at 90 C in a 25 C room reads 70 C after 5 minutes.
- e^(-5k) = 45/65, so k = 0.0735 per minute.
- At 10 minutes T = 25 + 65(45/65)^2 = 56.2 C.

## WORKED LOGISTIC
- K = 1000, P0 = 100, r = 0.5 per year.
- A = 9.
- P = 500 when e^(0.5t) = 9.
- So t = 4.39 years.

## WORKED DECAY
- Half of a substance remains after 6 hours.
- k = ln 2 / 6 = 0.116 per hour.
- A tenth remains at 19.9 hours.

## WORKED SECOND ORDER
- y'' - 3y' + 2y = 0, y(0) = 0, y'(0) = 1.
- y = C1 e^t + C2 e^(2t).
- C1 + C2 = 0 and C1 + 2C2 = 1.
- y = e^(2t) - e^t.

## WORKED PARTICULAR SOLUTION
- y' + y = x.
- Try y = ax + b.
- a = 1 and b = -1.
- General: x - 1 + Ce^(-x).

## WORKED REPEATED ROOT
- y'' + 4y' + 4y = 0.
- Root -2 twice.
- y = (C1 + C2 x)e^(-2x).

## WORKED COMPLEX ROOTS
- y'' + 2y' + 5y = 0.
- Roots -1 +/- 2i.
- y = e^(-x)(C1 cos 2x + C2 sin 2x).

## WORKED SYSTEM
- x' = y and y' = -x.
- Solutions are circles in the phase plane.
- x^2 + y^2 stays constant.

## WORKED HARVESTING
- P' = rP(1 - P/K) - H.
- Equilibria vanish when H exceeds rK/4.
- Real harvest decisions need far more than this.

## WORKED TANK
- 100 L of fresh water, brine 2 g/L enters and leaves at 5 L/min.
- S' = 10 - S/20.
- S = 200(1 - e^(-t/20)).

## COMPARTMENT MODELS
- Boxes with flows between them.
- Each rate equation is inflow minus outflow.
- Check conservation when nothing leaves the system.

## SEIR EXTENSION
- Adds an exposed stage.
- It delays the rise.
- More compartments need more data.

## VACCINATION IN MODELS
- Move a share from susceptible to protected.
- State efficacy and waning assumptions.

## LEARNING CURVE MODEL
- L' = k(M - L).
- L = M - (M - L0)e^(-kt).
- It is a hypothesis about learning, not a law.

## DIFFUSION OF ADOPTION
- The Bass model mixes innovation and imitation rates.
- Fit with caution on early data.

## TERMINAL VELOCITY
- mv' = mg - kv gives limit mg/k.
- Valid for linear drag only.

## CIRCUIT EXAMPLE
- RC charging has time constant RC.
- After one constant about 63% is reached.

## STIFFNESS
- Very different time scales force tiny explicit steps.
- Use implicit methods.

## QUALITATIVE FIRST
- Find equilibria and signs before solving.
- A solution that breaks them is wrong.

## NONDIMENSIONAL LOGISTIC
- Let u = P/K and s = rt.
- Then du/ds = u(1 - u).
- All logistic curves share this shape.

## ENERGY METHODS
- A quantity that decreases along solutions shows stability.
- This is the Lyapunov idea.

## SINGULARITIES
- y' = y^2 with y(0) = 1 gives 1/(1 - t).
- It blows up at t = 1.
- The solution does not continue past it.

## PARAMETER SOURCES
- Cite where each value came from.
- Label guesses.

## SENSITIVITY IN DYNAMICS
- Vary each parameter.
- Report which changes the outcome most.

## MODEL COMPARISON
- Fit rival mechanisms to the same data.
- Penalize extra parameters.

## FORECAST CAUTION
- Early exponential data cannot fix the ceiling.
- Show the range of possible futures.

## READING A MODEL PAPER
- List state variables.
- Draw the flows.
- Check units in every term.
- Ask what was fitted and what assumed.

## HONESTY RULES
- Never invent measurements to fit.
- Mark simulated curves as simulated.
- Say when a solution was not verified.

## DIAGNOSING LEARNERS
- Treating y as a constant while integrating is common.
- Ask what depends on what.

## MORE PRACTICE
- Equilibria of y' = y(3 - y). Answer: 0 and 3.
- Order of y'' + y^3 = 0. Answer: two.
- Is y' = y^2 linear? Answer: no.

## LAST HABIT
- Differentiate the answer.
- Plug in the starting value.
- Plot it.
- State the limits of the model.

## WORKED INTEGRATING FACTOR
- y' + y/x = x for x > 0.
- The factor is x.
- (xy)' = x^2.
- y = x^2/3 + C/x.

## WORKED EXACT EQUATION
- (2xy) dx + (x^2 + 3y^2) dy = 0.
- Both cross partials equal 2x.
- The solution is x^2 y + y^3 = C.

## WORKED BOUNDARY CASE
- y'' + y = 0 with y(0) = 0 and y(pi) = 0.
- Every y = C sin x works.
- There are infinitely many solutions.

## WORKED LINEARIZATION
- y' = y(1 - y).
- Slope of f is 1 - 2y.
- Zero is unstable and one is stable.

## WORKED EIGEN SYSTEM
- x' = -2x + y and y' = x - 2y.
- Eigenvalues are -1 and -3.
- The origin is a stable node.

## WORKED EULER STABILITY
- y' = -10y with h = 0.3 gives factor -2 per step.
- The numbers grow and alternate.
- The true solution decays.
- Use a smaller step or implicit method.

## UNITS CHECK
- In P' = rP(1 - P/K), r is per time.
- P/K has no units.
- Both sides are individuals per time.

## WHEN A MODEL IS ENOUGH
- It answers the question within tolerance.
- Extra terms need data to support them.

## EXPLAINING PLAINLY
- The equation says how change depends on the present.
- The solution says where that leads over time.

## FINAL REMINDER
- A tidy formula is only as good as its assumption.

## WORKED DIFFERENCE EQUATION
- y_(n+1) = 0.5 y_n + 10.
- The fixed point is 20.
- Since 0.5 is below 1 it is stable.
- From 0 the values are 10, 15, 17.5.

## WORKED MIXED UNITS
- A rate of 0.1 per hour is 2.4 per day.
- Convert before combining parameters.

## CHOOSING A SOLUTION ROUTE
- Check separable, then linear, then exact.
- Try substitution next.
- Use numerics when no form fits.

## FINAL CHECKLIST
- Conditions applied.
- Domain stated.
- Behavior makes sense.
- Source of parameters given.

## REMINDER
- Name the independent variable every time.
