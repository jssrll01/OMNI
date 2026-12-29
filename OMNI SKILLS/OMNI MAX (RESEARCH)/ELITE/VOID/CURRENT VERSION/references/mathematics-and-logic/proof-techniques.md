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

## FINAL CHECK
- Claim stated exactly.
- Method valid.
- No gaps.
- Edge cases covered.
