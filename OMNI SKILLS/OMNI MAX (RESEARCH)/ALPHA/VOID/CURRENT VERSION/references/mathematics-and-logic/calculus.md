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

## WORKED CASE: OPTIMIZATION
- A rectangle uses 40 m of fence.
- Area A = x(20 - x).
- A' = 20 - 2x = 0 gives x = 10.
- A'' = -2, so it is a maximum of 100 m^2.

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

## PRACTICE PROMPTS
- Differentiate x^2 e^x. Answer: (x^2 + 2x)e^x.
- Differentiate ln(3x). Answer: 1/x.
- Integrate 2x from 1 to 4. Answer: 15.
- Limit of (x^2-1)/(x-1) at 1. Answer: 2.

## REPORTING RESULTS
- State the model and variables.
- Name the rule or numerical method.
- Give result with units and range of validity.
- Say how it was checked.

## WORKED CASE: CHAIN RULE
- y = (3x^2 + 1)^5.
- Outer derivative: 5(3x^2 + 1)^4.
- Inner derivative: 6x.
- y' = 30x(3x^2 + 1)^4.

## WORKED CASE: PRODUCT AND QUOTIENT
- y = x/(x^2 + 1).
- y' = (1 - x^2)/(x^2 + 1)^2.
- Zeros at x = 1 and x = -1.
- The maximum is 1/2 at 1; the minimum is -1/2 at -1.

## WORKED CASE: RELATED RATES
- A circle's radius grows 2 cm per second.
- A = pi r^2, so dA/dt = 2 pi r dr/dt.
- At r = 5 the area grows 20 pi cm^2 per second.

## WORKED CASE: MINIMUM MATERIAL
- An open box has a square base x and volume 32.
- Area S = x^2 + 128/x.
- S' = 2x - 128/x^2 = 0 gives x = 4.
- Height is 2 and area is 48.
- S'' > 0 confirms a minimum.

## WORKED CASE: ACCUMULATION
- Inflow is r(t) = 3t^2 liters per minute.
- Total from 0 to 4 is t^3 evaluated, giving 64 liters.
- The average rate is 16 liters per minute.

## WORKED CASE: INTEGRATION BY PARTS
- Integral of x cos x.
- u = x and dv = cos x dx.
- Result: x sin x + cos x + C.
- Differentiating returns x cos x.

## WORKED CASE: IMPROPER INTEGRAL
- Integral of e^(-x) from 0 to infinity equals 1.
- So e^(-x) is a valid density on that range.
- Its expected value is also 1.

## WORKED CASE: TAYLOR ESTIMATE
- e^0.1 is about 1 + 0.1 + 0.005 = 1.105.
- The true value is 1.10517.
- The next term, 0.000167, explains the gap.

## WORKED CASE: LAGRANGE PREVIEW
- Maximize xy with x + y = 10.
- Gradients give y = L and x = L.
- So x = y = 5 and the product is 25.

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

## EXPLAINING TO NON-MATHEMATICIANS
- Say "how fast it changes" for derivative.
- Say "total built up" for integral.
- Give a number from their own setting.
- Avoid symbols until the idea is clear.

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

## HYPERBOLIC FUNCTIONS
- sinh x = (e^x - e^-x)/2.
- cosh x = (e^x + e^-x)/2.
- cosh^2 x - sinh^2 x = 1.
- The derivative of sinh is cosh, and of cosh is sinh.

## NEWTON STEP PREVIEW
- x_new = x - f(x)/f'(x).
- For x^2 = 2 starting at 1.5 the next value is 1.4167.
- The following step gives 1.414216.
- Convergence depends on the starting point.

## GAMMA FUNCTION
- It extends factorials: Gamma(n+1) = n!.
- It is defined by an integral of t^(x-1) e^(-t).
- It appears in several probability densities.
- Gamma(1/2) equals sqrt(pi).

## GAUSSIAN INTEGRAL
- The integral of e^(-x^2) over all reals is sqrt(pi).
- This fixes the constant in the normal density.
- It is proved by squaring and using polar coordinates.

## IMPLICIT MEANING OF ZERO SLOPE
- A flat point can be a peak, a trough or neither.
- x^3 at zero is neither.
- Inspect signs on both sides.

## STUDY PLAN FOR CALCULUS
- Limits first, then derivatives, then integrals.
- Mix problem types once basics are secure.
- Return to old techniques at spaced intervals.
- Explain one result aloud each session.

## DIAGNOSING A LEARNER
- Weak algebra often looks like weak calculus.
- Check factoring and exponent rules first.
- Ask which step felt uncertain.
- Target that step with two short problems.

## SERIES IN PRACTICE
- Truncating a series is an approximation with a bound.
- An alternating decreasing series errs by less than the next term.
- Check the radius of convergence before substituting.

## RADIUS OF CONVERGENCE
- A power series converges within a distance R of its center.
- The ratio test often finds R.
- Endpoints need separate checks.
- 1/(1-x) has R = 1.

## CONSUMER-LEVEL EXPLANATION
- Speed is the derivative of distance.
- Distance is the integral of speed.
- A speedometer and odometer show the pair.

## MODEL LIMITS
- Smooth models cannot show abrupt events.
- Fitted optima outside the data are speculation.
- State the interval where the model was tested.

## SIGN CHECK
- An increasing function has a non-negative derivative.
- A positive integrand gives a positive integral forward.
- Reversing limits flips the sign.

## LAST HABIT
- Differentiate your antiderivative.
- Plug numbers into your derivative.
- Say what the answer means.
- Note what was assumed.

## ONE MORE CHECK
- Estimate the area from a sketch.
- Compare it with the computed integral.
- A negative area for a positive function is a slip.
