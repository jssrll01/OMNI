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

## FINAL CHECK
- Tested on a known case.
- Converged.
- Error stated.
- Reproducible.
