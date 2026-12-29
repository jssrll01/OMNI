# CALCULUS SKILLS

- Covers limits, derivatives, integrals, series and multivariable ideas with their research meanings.
- Goal: compute change and accumulation correctly and explain what they mean.
- For equations of change, read DIFFERENTIAL EQUATIONS SKILLS.
- For constrained problems, read OPTIMIZATION AND OPERATIONS RESEARCH SKILLS.

## WHEN TO USE
- A model involves rates, totals, maxima or approximations.
- A paper uses derivatives or integrals that need explaining.
- A probability density or expected value requires integration.
- A learner is studying calculus.

## CORE STANCE
- A derivative is a rate; an integral is an accumulation.
- Check that the function behaves well enough for the rule used.
- Attach units to every rate and total.
- Verify derivatives numerically and integrals by differentiating.

## LIMIT IDEA
- lim f(x) as x approaches a is the value f nears.
- f need not be defined at a.
- Left and right limits must agree.
- A table of values suggests but does not prove a limit.

## LIMIT DEFINITION
- For every epsilon > 0 there is a delta > 0.
- If 0 < |x - a| < delta then |f(x) - L| < epsilon.
- Epsilon is the challenge; delta is the reply.

## LIMIT LAWS
- Limits of sums, products and quotients split when parts exist.
- Quotients need a nonzero denominator limit.
- 0/0 is indeterminate and needs more work.
- Factor, rationalize or use a standard limit.

## STANDARD LIMITS
- sin x / x tends to 1 as x tends to 0, in radians.
- (1 + 1/n)^n tends to e.
- (e^x - 1)/x tends to 1 as x tends to 0.
- ln x grows more slowly than any positive power.
- Exponentials eventually outgrow polynomials.

## CONTINUITY
- f is continuous at a when the limit equals f(a).
- Intermediate value theorem: a continuous function takes all values between.
- Extreme value theorem: on a closed bounded interval it attains max and min.

## DERIVATIVE DEFINITION
- f'(x) = limit of (f(x+h) - f(x))/h as h tends to 0.
- It is the slope of the tangent.
- Differentiable implies continuous.
- The converse fails, as with |x| at 0.

## BASIC DERIVATIVES
- x^n gives n x^(n-1).
- e^x gives e^x.
- a^x gives a^x ln a.
- ln x gives 1/x.
- sin x gives cos x.
- cos x gives -sin x.
- tan x gives sec^2 x.

## DERIVATIVE RULES
- Sum: differentiate term by term.
- Product: f'g + fg'.
- Quotient: (f'g - fg')/g^2.
- Chain: f'(g(x)) g'(x).
- The chain rule is the most often forgotten.

## IMPLICIT AND LOG DIFFERENTIATION
- Differentiate both sides treating y as a function of x.
- x^2 + y^2 = 25 gives y' = -x/y.
- Take logs first for products and variable exponents.

## HIGHER DERIVATIVES
- f'' measures how the rate changes.
- Position, velocity, acceleration form a chain.
- Positive f'' means concave up.

## MEAN VALUE THEOREM
- For f continuous on [a,b] and differentiable inside,
- some c has f'(c) = (f(b) - f(a))/(b - a).
- A zero derivative on an interval means a constant there.

## CURVE ANALYSIS
- Critical points have f' = 0 or undefined.
- Sign change from plus to minus marks a local maximum.
- f'' > 0 at a critical point marks a minimum.
- f'' = 0 is inconclusive.
- Always check endpoints.

## MARGINAL QUANTITIES
- Marginal cost is the derivative of cost.
- It approximates the cost of one more unit.
- The approximation weakens with large steps.

## ELASTICITY
- E = (dy/dx)(x/y).
- It gives percent change in y per percent change in x.
- It has no units.
- It usually varies along the curve.

## LINEAR APPROXIMATION
- f(x) is near f(a) + f'(a)(x - a).
- sqrt(4.1) is about 2 + 0.1/4 = 2.025.
- Error grows with distance from a.
- It underlies error propagation.

## L'HOPITAL'S RULE
- Applies to 0/0 or infinity over infinity.
- Differentiate top and bottom separately.
- Check conditions before applying.

## ANTIDERIVATIVES
- F is an antiderivative when F' = f.
- Add a constant C for the general form.
- x^n integrates to x^(n+1)/(n+1) for n not -1.
- 1/x integrates to ln|x|.
- e^x integrates to e^x.

## DEFINITE INTEGRAL
- The limit of Riemann sums.
- It is signed area under the curve.
- Area between curves uses the upper minus the lower.
- Total distance integrates speed, not velocity.

## FUNDAMENTAL THEOREM
- d/dx of the integral from a to x of f equals f(x), for continuous f.
- The integral from a to b of f equals F(b) - F(a).
- It links rates with totals.

## SUBSTITUTION
- Reverses the chain rule.
- Choose u so that du appears.
- Change the limits with the variable.

## INTEGRATION BY PARTS
- Integral of u dv = uv - integral of v du.
- Useful for x e^x or x ln x.
- x e^x integrates to (x - 1)e^x + C.

## PARTIAL FRACTIONS
- Split a rational function into simple pieces.
- 1/(x(x+1)) = 1/x - 1/(x+1).
- Do long division first if the top degree is too high.

## IMPROPER INTEGRALS
- Take limits for infinite ranges or unbounded values.
- Integral of 1/x^p from 1 to infinity converges when p > 1.
- Do not integrate across a singularity blindly.

## NUMERICAL INTEGRATION
- Many integrals have no elementary form.
- The normal density is one example.
- Use trapezoidal or Simpson rules.
- Read NUMERICAL AND COMPUTATIONAL METHODS SKILLS.

## APPLICATIONS OF INTEGRALS
- Total from a rate over time.
- Average value = integral / interval length.
- Probability = area under a density.
- Expected value = integral of x f(x).
- Area under a curve in pharmacology measures exposure.

## SEQUENCES AND SERIES
- A series converges when its partial sums settle.
- Terms tending to zero is necessary, not sufficient.
- The harmonic series diverges.
- The geometric series converges for |r| < 1.

## CONVERGENCE TESTS
- Comparison, ratio, root, integral and alternating tests.
- p-series converges for p > 1.
- Ratio limit 1 is inconclusive.
- Absolute convergence implies convergence.

## TAYLOR SERIES
- f(x) = sum of f^(n)(a)(x-a)^n / n!.
- e^x = 1 + x + x^2/2 + x^3/6 + ...
- sin x = x - x^3/6 + ...
- ln(1+x) = x - x^2/2 + ... for -1 < x <= 1.
- State the order and the remainder concern.

## PARTIAL DERIVATIVES
- Differentiate in one variable holding others fixed.
- For f = x^2 y, df/dx = 2xy and df/dy = x^2.
- In models this is the effect of one input, others held.

## GRADIENT AND HESSIAN
- The gradient collects first partials.
- It points in the direction of steepest increase.
- The Hessian collects second partials.
- Its definiteness classifies critical points.

## TWO VARIABLE TEST
- D = fxx fyy - fxy^2 at a critical point.
- D > 0 and fxx > 0 means minimum.
- D > 0 and fxx < 0 means maximum.
- D < 0 means saddle; D = 0 is inconclusive.

## MULTIPLE INTEGRALS
- Integrate one variable at a time.
- Draw the region to set limits.
- Changing variables needs the Jacobian factor.
- Polar coordinates add a factor r.

## VECTOR CALCULUS PREVIEW
- Divergence measures net outflow.
- Curl measures local rotation.
- Green, Stokes and Gauss theorems link boundaries with interiors.

## NUMERICAL CHECK OF A DERIVATIVE
- Use (f(x+h) - f(x-h))/(2h).
- For x^3 at 2 with h = 0.001 it gives about 12.
- Too tiny an h causes rounding error.

## DATA ARE NOT FUNCTIONS
- Differences from noisy data amplify noise.
- Smooth with a stated method before differentiating.
- Report the time step.

## INTERPRETING IN RESEARCH
- "Rate is falling" differs from "quantity is falling".
- An inflection marks the peak growth rate, not the peak level.
- An optimum in a model depends on its assumptions.

## COMMON ERRORS
- Forgetting the chain rule.
- Dropping the constant of integration.
- Treating dy/dx as ordinary cancellation without care.
- Using degree mode.
- Assuming every critical point is an extremum.

## TEACHING CALCULUS
- Start from a rate the learner knows.
- Connect graph, numbers and symbols.
- Ask for units of the derivative.
- Let the learner choose the technique first.

## REPORTING RESULTS
- State the model and variables.
- Name the rule or numerical method.
- Give result with units and range of validity.
- Say how it was checked.

## DIFFERENTIALS
- dy = f'(x) dx approximates a small change.
- Relative change of x^n is about n times that of x.
- A 1% radius error gives about 2% area error.
- It gives about 3% volume error.

## LOGISTIC GROWTH RATE
- For P' = kP(1 - P/K) the rate peaks at P = K/2.
- The peak rate is kK/4.
- This marks the inflection of the S curve.

## IS THE RULE ALLOWED
- Differentiating inside an integral needs regularity.
- Swapping limits and sums needs convergence conditions.
- State the condition or say it was assumed.

## ASYMPTOTIC NOTATION
- o(h) means smaller than h as h tends to 0.
- O(h^2) means bounded by a multiple of h^2.
- These describe approximation error.

## DISCRETE VERSUS CONTINUOUS CHANGE
- A difference is the discrete partner of a derivative.
- A sum is the partner of an integral.
- Annual data do not give instantaneous rates.

## AREA FROM SAMPLED DATA
- Trapezoid rule: add average heights times widths.
- Readings 2, 5, 6 at times 0, 1, 3 give 3.5 + 11 = 14.5.
- Unequal spacing is allowed.
- State that straight lines were assumed between points.

## CONVEXITY
- A function with f'' >= 0 is convex.
- Any local minimum of a convex function is global.
- This underpins many estimation methods.

## STATISTICS LINKS
- Maximum likelihood sets a derivative of log likelihood to zero.
- Least squares minimizes a sum of squares.
- Density integrates to one.
- The cumulative function differentiates to the density.

## REVIEWING A CALCULUS CLAIM
- Are the functions differentiable where used?
- Was a minimum confused with a maximum?
- Were boundary values considered?
- Do units of each term match?
- Is a fitted curve treated as known truth?

## SYMBOLIC TOOL USE
- Computer algebra can return forms that look different.
- Check equality numerically at several points.
- It may assume positive or real variables.
- Record the tool and version when it matters.

## FINAL CHECK
- Conditions of each theorem hold.
- Endpoints and singularities were examined.
- The sign and size are sensible.
- The meaning is stated in plain words.
