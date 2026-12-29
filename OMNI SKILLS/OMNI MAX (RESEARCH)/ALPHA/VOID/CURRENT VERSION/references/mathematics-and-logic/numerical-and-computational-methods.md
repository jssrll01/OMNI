# NUMERICAL AND COMPUTATIONAL METHODS SKILLS

- Covers approximate computation, its errors, standard methods and reproducible computational research.
- Goal: compute answers that are accurate enough, know how accurate, and let others repeat them.
- For differential equation theory, read DIFFERENTIAL EQUATIONS SKILLS.

## WHEN TO USE
- No exact formula exists or it is impractical.
- Code computes research results.
- Results differ between tools.
- A learner studies numerical or computational methods.

## CORE STANCE
- Every numerical answer has an error.
- Test code on cases with known answers.
- Convergence evidence beats a single run.
- Record versions, settings and seeds.
- Never report code as run when it was not.

## SOURCES OF ERROR
- Model error: the equations are imperfect.
- Data error: inputs are uncertain.
- Truncation error: a process is cut short.
- Round-off error: finite precision.
- Programming error: the code is wrong.

## ABSOLUTE AND RELATIVE ERROR
- Absolute: |approximate - true|.
- Relative: absolute divided by |true|.
- Relative error is meaningless near zero.

## FLOATING POINT
- Numbers are stored in binary with finite bits.
- 0.1 has no exact binary form.
- 0.1 + 0.2 may not equal 0.3 exactly.
- Double precision carries about 15 to 16 digits.

## COMPARING NUMBERS
- Use tolerances, not exact equality.
- Combine relative and absolute tolerance.
- Choose them from the problem scale.

## CANCELLATION
- Subtracting nearly equal numbers loses digits.
- Rewrite sqrt(x+1) - sqrt(x) as 1/(sqrt(x+1)+sqrt(x)).

## OVERFLOW AND UNDERFLOW
- Very large or small values break.
- Sum logs instead of multiplying probabilities.
- Use the log-sum-exp method.

## SUMMATION
- Order affects rounding.
- Compensated summation reduces error.
- Use library routines.

## CONDITIONING AND STABILITY
- Conditioning belongs to the problem.
- Stability belongs to the algorithm.
- An ill-conditioned problem stays sensitive.

## BISECTION
- Needs a continuous function with a sign change.
- Halve the interval repeatedly.
- Reliable but slow.
- Error bound is width over 2^n.

## NEWTON METHOD
- x_new = x - f/f'.
- Fast near a simple root.
- Can diverge from a poor start.
- Set an iteration cap.

## SECANT AND FIXED POINT
- Secant avoids derivatives.
- Fixed point x = g(x) converges locally if |g'| < 1.

## WORKED BISECTION
- x^2 - 2 on [1,2].
- Midpoint 1.5 is high, so use [1,1.5].
- 1.25 is low, so use [1.25,1.5].
- 1.375 is low, so use [1.375,1.5].

## STOPPING RULES
- Small step, small residual and iteration limit.
- A small residual need not mean small error.

## DIRECT LINEAR SOLVERS
- LU with pivoting is standard.
- Cholesky for symmetric positive definite.
- QR for least squares.
- Avoid explicit inverses.

## ITERATIVE SOLVERS
- Jacobi, Gauss-Seidel, conjugate gradient.
- Suit large sparse systems.
- Preconditioning speeds them.

## INTERPOLATION
- Fits exactly through points.
- High degree polynomials can oscillate.
- Splines use pieces and behave better.
- Noisy data call for fitting instead.

## LINEAR INTERPOLATION
- y = y0 + (y1-y0)(x-x0)/(x1-x0).
- Between (10,4) and (20,8), x = 15 gives 6.

## NUMERICAL DIFFERENTIATION
- Forward difference error is order h.
- Central difference error is order h^2.
- Small h increases rounding.
- Automatic differentiation avoids step error.

## TRAPEZOIDAL RULE
- h/2 times (ends + twice interior).
- Error order h^2 for smooth functions.

## SIMPSON RULE
- h/3 times (1,4,2,...,4,1) weights.
- Needs an even number of intervals.
- Error order h^4 for smooth functions.

## WORKED INTEGRATION
- x^2 on [0,2] with two intervals.
- Trapezoid: 3.0.
- Simpson: 8/3, exact here.

## GAUSSIAN QUADRATURE
- Chooses points and weights cleverly.
- High accuracy for smooth integrands.

## EULER METHOD
- y_(n+1) = y_n + h f(t_n, y_n).
- First order.
- Halving h roughly halves global error.

## RUNGE-KUTTA
- Classic fourth order uses four slopes.
- Adaptive methods adjust the step.
- Stiff problems need implicit solvers.

## MONTE CARLO
- Random sampling estimates quantities.
- Standard error = s/sqrt(N).
- 100 times more draws gains one digit.

## RANDOM SEEDS
- Pseudorandom generators are deterministic.
- Set and report the seed.
- Check that results hold across seeds.

## NUMERICAL OPTIMIZATION
- Gradient, Newton and quasi-Newton methods.
- Check convergence flags.
- Try several starts.

## FFT NOTE
- Computes frequency content quickly.
- Sampling must exceed twice the highest frequency to avoid aliasing.

## ALGORITHM COST
- Count operations as size grows.
- Dense solving costs order n^3.
- Memory can bind before time.

## DATA STRUCTURES
- Arrays for indexing.
- Hash tables for lookup.
- Sparse formats for mostly zero data.

## CODE QUALITY
- Small functions with clear names.
- Comments explain why.
- Handle missing and invalid input.

## TESTING
- Unit tests for pieces.
- Known solutions for methods.
- Edge cases such as empty or single values.

## CONVERGENCE STUDY
- Refine step or mesh.
- Compare successive results.
- Observed order should match theory.

## REPRODUCIBLE WORKFLOW
- Scripts from raw data to output.
- Version control.
- Pinned dependencies.
- A readme with run steps.

## DOCUMENTING ENVIRONMENT
- Language, libraries, hardware if relevant.
- Parallel runs may change sum order.

## SPREADSHEET LIMITS
- Hidden errors and auto-formatting occur.
- Identifiers can be turned into dates.
- Keep raw data read-only.

## DATA SAFETY IN CODE
- No passwords or personal data in shared code.
- Use placeholders and access controls.

## VERIFICATION AND VALIDATION
- Verification: solving the equations right.
- Validation: solving the right equations.

## REPORTING METHODS
- Algorithm, tolerance, step, iterations, software and checks.
- State estimated error.

## COMMON ERRORS
- Integer division surprises.
- Off-by-one indexing.
- Degrees for radians.
- Silent type conversion.
- Leaking test data into training.

## TEACHING
- Compute three iterations by hand.
- Then code it.
- Plot the error.

## PRACTICE PROMPTS
- One Newton step for x^2 = 5 from 2. Answer: 2.25.
- Trapezoid on x over [0,4] with one step. Answer: 8.
- Relative error of 3.14 for pi. Answer: about 0.05%.

## FINAL CHECK
- Tested on a known case.
- Converged.
- Error stated.
- Reproducible.

## WORKED NEWTON ITERATIONS
- f(x) = x^2 - 10 from x = 3.
- x1 = 3.1667.
- x2 = 3.16228.
- The true root is 3.1622777.
- Correct digits roughly double each step.

## WORKED FIXED POINT
- x = cos x from 1.
- Values: 0.540, 0.858, 0.654, 0.793.
- They close in on 0.739.

## WORKED EULER
- y' = y, y(0) = 1, h = 0.5.
- y(0.5) = 1.5 and y(1) = 2.25.
- True e = 2.718.
- With h = 0.25 the value is 2.441.

## WORKED RK4 STEP
- Same problem with h = 1.
- k1 = 1, k2 = 1.5, k3 = 1.75, k4 = 2.75.
- y1 = 1 + 10.25/6 = 2.708.

## WORKED TRAPEZOID ERROR
- x^2 on [0,2] with four intervals gives 2.75.
- True value is 2.667.
- Error 0.083 is a quarter of 0.333 with two intervals.

## WORKED MONTE CARLO PI
- Draw points in a unit square.
- Count those inside the quarter circle.
- Multiply the share by 4.
- With 10,000 points the standard error is about 0.016.

## WORKED CANCELLATION
- For small x, 1 - cos x loses digits.
- Use 2 sin^2(x/2) instead.

## QUADRATIC FORMULA STABILITY
- When b^2 is much larger than 4ac, one root cancels.
- Compute the larger root first.
- Get the other from c/(a x1).

## RUNNING VARIANCE
- The formula sum of squares minus square of sum can fail.
- Welford's update is stable.

## STANDARDIZING BEFORE SOLVING
- Centering and scaling improve conditioning.
- Store the constants used.

## POWER METHOD
- Multiply and normalize repeatedly.
- It finds the dominant eigenvector under usual conditions.

## SPARSE THINKING
- Store only nonzero entries.
- Keep operations sparse.
- Dense conversion can exhaust memory.

## PARALLEL COMPUTING
- Split independent tasks.
- Give each its own random stream.
- Speedup is limited by serial parts.

## VECTORIZATION
- Array operations are often faster and clearer.
- Watch broadcasting shape errors.

## PROFILING
- Measure before optimizing.
- Fix the slowest part first.

## CACHING
- Save costly results with their inputs.
- Invalidate when code changes.

## INPUT VALIDATION
- Check ranges, types and counts.
- Fail loudly.

## ASSERTIONS
- State what must be true, such as totals matching.

## LOGGING
- Record row counts at each step.
- Explain every dropped record.

## VERSION CONTROL HABITS
- Small commits with reasons.
- Tag the analysis used in the thesis.

## PSEUDOCODE
- Show inputs, steps, stopping and outputs.
- Keep it language neutral.

## REVIEWING SOMEONE'S CODE
- Run it on tiny data.
- Compare with a hand result.
- Read joins and filters closely.

## DEBUGGING
- Reproduce the fault.
- Shrink the example.
- Change one thing at a time.

## DIFFERENT TOOLS DIFFERENT ANSWERS
- Check defaults such as variance divisor.
- Check missing value handling.
- Check quantile definitions.
- Check coding of categories.

## SIGNIFICANT OUTPUT
- Do not print 15 digits as if meaningful.
- Round in reporting, not in computing.

## MACHINE LEARNING NOTE
- Split data before fitting transforms.
- Report a simple baseline.

## TOLERANCE CHOICE
- Tighter than the data precision wastes effort.
- Looser than the decision margin misleads.

## ITERATION DIAGNOSTICS
- Plot residual against iteration.
- Stalling or oscillation signals trouble.

## FINITE DIFFERENCE GRIDS
- Replace derivatives by differences.
- Stability limits the time step in explicit schemes.

## FINITE ELEMENT NOTE
- Divide the domain into elements.
- Refine the mesh where change is sharp.

## ROOT SCANNING
- Sample the interval to find sign changes.
- Even-multiplicity roots may show none.

## ARCHIVING RESULTS
- Keep outputs with the code version.
- Name files by date and purpose.

## SHARING CODE
- Include a license and a small sample without personal data.

## AI-GENERATED CODE
- Read it before running.
- Test it on known cases.
- Verify that functions exist.

## HONESTY RULES
- Separate code written from code executed.
- Show actual output only.
- Say when a result is an estimate.

## DIAGNOSING LEARNERS
- Exact equality tests reveal float confusion.
- Ask them to print more digits.

## LAST HABIT
- Change the step size and rerun.
- Change the seed and rerun.
- Report what moved.

## SAMPLING A FUNCTION
- Too few points can miss a narrow spike.
- Adaptive methods add points where change is sharp.

## QUANTILES IN CODE
- Several definitions exist.
- Name the one used when results are close.

## DATE AND TIME HANDLING
- Record time zones.
- Differences across clock changes can surprise.

## TEXT ENCODING
- Use UTF-8 and check special characters after import.

## BACKUPS
- Keep raw data in two protected places.
- Test that a backup can be restored.

## PEER CHECK
- Ask a colleague to run the work from the readme.
- Every stumble is a gap to fix.

## ACCURACY BUDGET
- Decide the needed accuracy first.
- Spend effort on the largest error source.

## CLOSING RULE
- A number from a computer is still a claim to check.

## WORKED RELATIVE TOLERANCE
- Values 1,000,000 and 1,000,001 differ by one in a million.
- Values 0.001 and 0.002 differ by 100 percent.
- The same absolute rule cannot serve both.

## ORDER OF CONVERGENCE
- If error falls 4 times when h halves, the order is 2.
- If it falls 16 times, the order is 4.

## EXTRAPOLATION OF RESULTS
- Richardson extrapolation combines two step sizes.
- It removes the leading error term.

## FINAL REMINDER
- State what was computed by hand and what by machine.

## ONE MORE CHECK
- Compare with a rough hand estimate.
- A wild result usually means a units or input slip.
