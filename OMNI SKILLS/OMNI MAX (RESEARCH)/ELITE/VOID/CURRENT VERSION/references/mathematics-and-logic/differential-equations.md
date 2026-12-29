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

## UNITS CHECK
- In P' = rP(1 - P/K), r is per time.
- P/K has no units.
- Both sides are individuals per time.

## WHEN A MODEL IS ENOUGH
- It answers the question within tolerance.
- Extra terms need data to support them.

## CHOOSING A SOLUTION ROUTE
- Check separable, then linear, then exact.
- Try substitution next.
- Use numerics when no form fits.

## FINAL CHECKLIST
- Conditions applied.
- Domain stated.
- Behavior makes sense.
- Source of parameters given.
