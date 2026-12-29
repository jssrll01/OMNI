# PROOF TECHNIQUES SKILLS

- Covers how to discover, write, check and teach mathematical proofs.
- Goal: give arguments where every step follows, and say plainly when one does not.
- For logic rules, read MATHEMATICAL LOGIC AND SET THEORY SKILLS.

## WHEN TO USE
- A statement must be proved or disproved.
- A proof needs checking or repair.
- A thesis includes theorems or derivations.
- A learner is studying proofs.

## CORE STANCE
- Examples suggest; they do not prove universal claims.
- State assumptions and the goal.
- Justify each step.
- Never hide a gap behind "clearly".
- Admit when a proof is not known or not found.

## TYPES OF STATEMENT
- Axiom: accepted starting point.
- Definition: fixes meaning.
- Theorem: proved statement.
- Lemma: helper result.
- Corollary: quick consequence.
- Conjecture: unproved belief.

## BEFORE PROVING
- Rewrite the statement with quantifiers.
- Identify hypotheses and conclusion.
- Unpack definitions.
- Test small cases.
- Suspect it may be false.

## DIRECT PROOF
- Assume the hypotheses.
- Derive the conclusion step by step.
- Claim: the sum of two even integers is even.
- a = 2m and b = 2n give a + b = 2(m+n).

## CONTRAPOSITIVE
- Prove not q implies not p.
- Claim: if n^2 is even then n is even.
- If n is odd, n^2 = 4k^2+4k+1 is odd.

## CONTRADICTION
- Assume the statement is false.
- Derive an impossibility.
- Say clearly what was assumed.

## IRRATIONALITY OF ROOT TWO
- Suppose sqrt 2 = a/b in lowest terms.
- Then a^2 = 2b^2, so a is even.
- Write a = 2k; then b^2 = 2k^2, so b is even.
- This contradicts lowest terms.

## INFINITUDE OF PRIMES
- Take any finite list of primes.
- Multiply them and add 1.
- The result has a prime factor not on the list.
- The product plus 1 need not itself be prime.

## PROOF BY CASES
- Split into cases that cover everything.
- Prove each.
- n(n+1) is even: n even or n odd.
- "Without loss of generality" needs real symmetry.

## MATHEMATICAL INDUCTION
- Base case: prove P(n0).
- Step: assume P(k) and prove P(k+1).
- Both parts are required.
- State where the hypothesis was used.

## INDUCTION EXAMPLE
- Claim: 1+...+n = n(n+1)/2.
- Base: n = 1 gives 1 = 1.
- Step: k(k+1)/2 + (k+1) = (k+1)(k+2)/2.

## STRONG INDUCTION
- Assume all cases up to k.
- Useful for prime factorization.
- Include enough base cases.

## STRUCTURAL INDUCTION
- Induct over how objects are built.
- Suits trees, formulas and lists.

## WELL ORDERING
- Every non-empty set of positive integers has a least element.
- Take a smallest counterexample and reach a contradiction.

## FALSE INDUCTION
- The "all horses same color" argument fails from 1 to 2.
- The two groups do not overlap there.
- Check the smallest step.

## EXISTENCE
- Constructive: exhibit the object.
- Nonconstructive: show one must exist.
- Verify that the example meets every condition.

## UNIQUENESS
- Assume two objects satisfy the conditions.
- Show they are equal.
- Existence must be shown separately.

## DISPROOF
- One counterexample refutes a universal claim.
- n^2+n+41 is prime for n from 0 to 39.
- At n = 40 it equals 41^2.

## IF AND ONLY IF
- Prove both directions.
- Label them.
- Do not use the converse as if proved.

## SET PROOFS
- To show A subset B, take arbitrary x in A.
- For equality prove both inclusions.

## EPSILON PROOFS
- Given epsilon > 0, choose delta.
- For lim (3x+1) = 7 at 2, take delta = epsilon/3.
- Then |3x-6| = 3|x-2| < epsilon.

## INEQUALITY PROOFS
- Squares are non-negative.
- (a-b)^2 >= 0 gives (a+b)/2 >= sqrt(ab) for a,b >= 0.
- Reverse steps only if each is reversible.

## PIGEONHOLE ARGUMENTS
- Define items and boxes.
- Show items outnumber boxes.
- Draw the conclusion.

## INVARIANTS
- Find a quantity that never changes.
- A domino cover of a board with opposite corners removed fails.
- Each domino covers one of each color.

## EXTREMAL PRINCIPLE
- Pick a largest or smallest object.
- Its extremeness gives leverage.
- It must exist.

## DOUBLE COUNTING
- Count one set two ways.
- Sum of degrees equals twice edges.

## VISUAL PROOFS
- Pictures give insight.
- Confirm the general case in words.
- Diagrams can deceive.

## WORKING BACKWARD
- Explore from the goal.
- Then write forward from assumptions.
- Never start a proof by assuming the result.

## CHOOSING A METHOD
- Positive integers: try induction.
- Negative statements: try contradiction.
- "If p then q" with awkward p: try contrapositive.
- Existence: try construction.

## PROOF WRITING
- State the theorem.
- Say the method.
- Introduce every symbol.
- Use full sentences.
- Mark the end.

## WORDS THAT MATTER
- "Let" introduces an object.
- "Suppose" assumes.
- "Hence" concludes.
- "There exists" differs from "for all".

## COMMON ERRORS
- Proving by example.
- Assuming the conclusion.
- Dividing by zero.
- Using one letter for two things.
- Skipping the base case.
- Arbitrary element chosen too specially.

## CHECKING A PROOF
- Is each hypothesis used?
- Does each step follow?
- Test the claim on edge cases.
- Would the argument also prove something false?

## REPAIRING A PROOF
- Locate the first bad step.
- Decide whether the claim is still true.
- Add a hypothesis or change method.

## FAMOUS OPEN QUESTIONS
- Goldbach and twin prime conjectures remain unproved.
- Do not offer a casual "proof".
- Check current status before stating it.

## COMPUTER ASSISTANCE
- Proof assistants verify formal steps.
- Computer search can find counterexamples.
- Checking many cases is not a general proof.
- The four color theorem used computer case checking.

## PROOF AND EVIDENCE
- Mathematics proves within assumptions.
- Empirical research supports with data.
- Do not say data "prove" a hypothesis.

## TEACHING
- Ask what is known and wanted.
- Give the first line only.
- Let the learner take the next step.
- Praise correct structure.

## PRACTICE PROMPTS
- Odd times odd is odd: use 2k+1 forms.
- Sum of first n odd numbers is n^2: induct.
- No largest integer: contradiction.
- 6 divides n^3 - n: three consecutive integers.

## FINAL CHECK
- Claim stated exactly.
- Method valid.
- No gaps.
- Edge cases covered.

## WORKED DIVISIBILITY PROOF
- Claim: 3 divides 4^n - 1 for n >= 1.
- Base: 4 - 1 = 3.
- Step: 4^(k+1) - 1 = 4(4^k - 1) + 3.
- Both terms are divisible by 3.

## WORKED INEQUALITY INDUCTION
- Claim: 2^n > n^2 for n >= 5.
- Base: 32 > 25.
- Step: 2^(k+1) > 2k^2.
- 2k^2 - (k+1)^2 = (k-1)^2 - 2, positive for k >= 5.

## WORKED ODD SUM
- Base: 1 = 1^2.
- Step: k^2 + (2k+1) = (k+1)^2.
- This adds the next odd number.

## WORKED CONSECUTIVE INTEGERS
- n^3 - n = (n-1)n(n+1).
- Three consecutive integers include a multiple of 3.
- They include an even number.
- So 6 divides the product.

## WORKED SET INCLUSION
- Claim: A intersect B is a subset of A.
- Take x in the intersection.
- Then x is in A and in B.
- So x is in A.

## WORKED INJECTIVITY
- f(x) = 3x - 7.
- If f(a) = f(b) then 3a = 3b.
- So a = b and f is one to one.

## WORKED SURJECTIVITY
- Given y, take x = (y+7)/3.
- Then f(x) = y.
- So f is onto the reals.

## WORKED UNIQUENESS
- Suppose 0 and 0' are additive identities.
- Then 0 = 0 + 0' = 0'.
- So the identity is unique.

## WORKED PIGEONHOLE PROOF
- Among any n+1 integers, two differ by a multiple of n.
- There are n possible remainders.
- Two integers share one.
- Their difference is divisible by n.

## WORKED LIMIT OF SQUARE
- For x near 3, |x^2 - 9| = |x-3||x+3|.
- Require |x-3| < 1, so |x+3| < 7.
- Choose delta = min(1, epsilon/7).

## WORKED CONTRADICTION SUM
- A rational plus an irrational is irrational.
- Suppose r + i = s with r and s rational.
- Then i = s - r is rational.
- Contradiction.

## WORKED AM-GM USE
- For x > 0, x + 1/x >= 2.
- Because (sqrt x - 1/sqrt x)^2 >= 0.
- Equality holds at x = 1.

## DERIVATIONS IN RESEARCH
- State model assumptions before algebra.
- Number key equations.
- Say where an approximation enters.
- Put long steps in an appendix.

## CITING RESULTS
- Name the theorem used.
- Check its hypotheses.
- Cite a reliable source you have seen.
- Do not cite a theorem from vague memory as exact.

## LEVELS OF DETAIL
- Readers set the grain.
- Experts need key ideas.
- Beginners need each algebra step.

## PROOF SKETCH
- A sketch gives the route.
- Label it as a sketch.
- Do not present it as complete.

## HONEST GAPS
- Write which step is unverified.
- Offer evidence separately.
- Call the claim a conjecture if needed.

## NUMERICAL SPOT CHECKS
- Try random values before proving.
- One failure ends the attempt.
- Success only raises confidence.

## GENERALIZING
- Ask which property the proof really used.
- State the broader claim.
- Prove it again or check each step.

## SPECIALIZING
- Test the theorem in a simple case.
- If it gives nonsense, find the error.

## READING A PROOF
- Read the statement first.
- Outline the strategy.
- Then verify line by line.
- Recreate it without looking.

## REVIEWER COMMENTS
- Quote the step by number.
- Explain the doubt precisely.
- Suggest a fix if one exists.

## QUANTIFIER TRAPS
- Choosing delta after x when it may not depend on x.
- This confuses uniform and pointwise statements.
- Fix the order of choices.

## DEPENDENCE ON CONSTANTS
- Say what each constant may depend on.
- A bound that depends on n is not uniform.

## DIVIDING SAFELY
- Show the divisor is nonzero.
- Handle the zero case separately.

## SQUARING SAFELY
- Squaring can add solutions.
- Keep sign conditions.

## INFINITE OPERATIONS
- Rearranging conditionally convergent series can change the sum.
- Check absolute convergence first.

## AXIOM OF CHOICE NOTE
- Some existence proofs rely on it.
- They give no explicit object.

## DIAGONAL ARGUMENT
- List the objects supposedly.
- Build one differing from each.
- The list was incomplete.

## REDUCTION
- Turn a new problem into a solved one.
- Verify the conversion both ways as needed.

## SYMMETRY ARGUMENTS
- State the symmetry.
- Show the hypotheses share it.

## MINIMAL COUNTEREXAMPLE
- Assume the smallest failure.
- Construct a smaller one.
- Contradiction.

## GAME AND STRATEGY PROOFS
- Describe the strategy.
- Show it works against every reply.

## TUTORING FEEDBACK
- Separate idea errors from writing errors.
- Fix ideas first.

## DIAGNOSING LEARNERS
- Using an example as proof shows a quantifier problem.
- Ask: how many cases did you check, and how many exist?

## MORE PRACTICE
- Prove even times any integer is even.
- Prove the square root of 3 is irrational.
- Show the empty set is unique.
- Disprove: all primes are odd. Counterexample: 2.

## HONESTY RULES
- Never claim a proof that was not completed.
- Do not invent theorem names.
- Say when a result is from memory and needs checking.

## LAST HABIT
- Reread the conclusion.
- Confirm it is the statement asked.
- List any extra assumption.

## WORKED PARITY CONTRAPOSITIVE
- Claim: if ab is odd then a and b are odd.
- Suppose one of them is even, say a = 2k.
- Then ab = 2(kb) is even.
- The contrapositive is proved.

## WORKED MINIMAL ELEMENT
- Claim: every integer above 1 has a prime divisor.
- Take its smallest divisor d above 1.
- A divisor of d would also divide the integer.
- So d has no smaller divisor and is prime.

## WORKED BINOMIAL COUNT
- Claim: the sum of C(n,k) over k is 2^n.
- Both count the subsets of n items.
- One groups by size, one decides item by item.

## WORKED GEOMETRIC SUM
- Let S = 1 + r + ... + r^(n-1).
- Then rS - S = r^n - 1.
- So S = (r^n - 1)/(r - 1) for r not 1.

## WORKED EXISTENCE
- Claim: x^3 + x - 1 = 0 has a root in (0,1).
- The function is continuous, with f(0) = -1 and f(1) = 1.
- The intermediate value theorem gives a root.
- It is unique since f' > 0.

## REVIEW ORDER
- Truth first, logic second, style third.
- A polished false proof is still false.
