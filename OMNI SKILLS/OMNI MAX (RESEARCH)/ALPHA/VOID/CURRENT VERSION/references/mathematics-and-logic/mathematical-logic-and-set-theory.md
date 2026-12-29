# MATHEMATICAL LOGIC AND SET THEORY SKILLS

- Covers logic, valid inference, fallacies, sets, relations, cardinality and their use in research reasoning.
- Goal: state claims precisely, test arguments for validity and keep truth apart from validity.
- For writing proofs, read PROOF TECHNIQUES SKILLS.
- For counting, read DISCRETE MATHEMATICS AND GRAPH THEORY SKILLS.

## WHEN TO USE
- An argument, definition or criterion needs checking.
- Inclusion rules or search strings combine conditions.
- A claim uses all, some, only, if or unless.
- A learner studies logic or sets.

## CORE STANCE
- Validity is about form; soundness also needs true premises.
- Define terms before arguing.
- State the domain of quantifiers.
- Do not treat a plausible conclusion as a proven one.

## PROPOSITIONS
- A statement that is true or false.
- Questions and commands are not propositions.
- Open sentences need values for variables.

## CONNECTIVES
- NOT p reverses truth.
- p AND q is true when both are.
- p OR q is true when at least one is.
- XOR is true when exactly one is.
- p IMPLIES q is false only when p is true and q false.
- p IFF q is true when they match.

## CONDITIONAL LANGUAGE
- "If p then q": p is sufficient for q.
- "q only if... " names a necessary condition.
- "p unless q" means if not q then p.
- "Only p are q" means if q then p.

## NECESSARY AND SUFFICIENT
- Necessary: without it, no result.
- Sufficient: with it, the result follows.
- Oxygen is necessary but not sufficient for fire.
- Research claims of causes should say which.

## CONVERSE, INVERSE, CONTRAPOSITIVE
- For p implies q: converse q implies p.
- Inverse: not p implies not q.
- Contrapositive: not q implies not p.
- Only the contrapositive is equivalent to the original.

## TRUTH TABLES
- List all 2^n cases.
- Evaluate inner parts first.
- A tautology is always true.
- A contradiction is always false.

## EQUIVALENCE LAWS
- not(p and q) = not p or not q.
- not(p or q) = not p and not q.
- p implies q = not p or q.
- not(p implies q) = p and not q.
- Distribution works both ways.

## NORMAL FORMS
- Conjunctive: an AND of ORs.
- Disjunctive: an OR of ANDs.
- Database searches often use conjunctive form.

## VALID INFERENCE RULES
- Modus ponens: p implies q, p, so q.
- Modus tollens: p implies q, not q, so not p.
- Hypothetical syllogism chains conditionals.
- Disjunctive syllogism: p or q, not p, so q.

## FORMAL FALLACIES
- Affirming the consequent: q, so p.
- Denying the antecedent: not p, so not q.
- Undistributed middle links two groups by a shared trait.

## PREDICATE LOGIC
- Predicates state properties or relations.
- For all x: universal.
- There exists x: existential.
- The domain changes truth.

## NEGATING QUANTIFIERS
- not(all x P) = some x not P.
- not(some x P) = all x not P.
- The negation of "all passed" is "at least one did not".
- It is not "none passed".

## QUANTIFIER ORDER
- For every student there is a book differs from
- there is a book for every student.
- Read nested quantifiers left to right.

## SCOPE AMBIGUITY
- "All respondents did not agree" is ambiguous.
- Write "no respondent agreed" or "not all agreed".

## INDUCTION AND ABDUCTION
- Deduction preserves truth.
- Induction generalizes from cases with uncertainty.
- Abduction proposes the best explanation.
- Label which one an argument uses.

## INFORMAL FALLACIES
- Ad hominem attacks the person.
- Straw man distorts the view.
- False dilemma hides options.
- Circular reasoning assumes the conclusion.
- Hasty generalization uses too few cases.
- Post hoc treats sequence as cause.
- Appeal to popularity is not evidence.

## EQUIVOCATION
- A key term shifts meaning mid-argument.
- "Significant" moving from statistical to important is common.
- Fix one definition.

## ARGUMENT ANALYSIS
- Find the conclusion.
- List stated premises.
- Add hidden premises needed for validity.
- Test each premise for truth.
- Search for a counterexample.

## COUNTEREXAMPLES
- One case with true premises and false conclusion shows invalidity.
- One counterexample defeats a universal claim.
- It does not show the claim is mostly false.

## CONSISTENCY
- A set of statements is consistent if all can be true together.
- Contradictory premises imply anything.
- Check criteria lists for clashes.

## SETS AND MEMBERSHIP
- A set is a collection of distinct elements.
- Order and repetition do not matter.
- x in A states membership.
- The empty set has no elements.

## DESCRIBING SETS
- Roster: {1,2,3}.
- Rule: {x : x > 0}.
- State the universal set.

## SUBSETS
- A is a subset of B when every member of A is in B.
- The empty set is a subset of every set.
- A set with n elements has 2^n subsets.
- Membership differs from inclusion.

## OPERATIONS
- Union: in A or B.
- Intersection: in both.
- Difference: in A but not B.
- Complement: in the universe but not A.
- Symmetric difference: in exactly one.

## SET LAWS
- De Morgan: complement of union is intersection of complements.
- Union and intersection distribute over each other.
- A = B is shown by two inclusions.

## VENN DIAGRAMS
- Useful for two or three sets.
- Fill the innermost region first.
- They illustrate but do not replace proof.

## WORKED SET CASE
- 80 students: 45 read journals, 38 read books, 15 both.
- At least one = 45 + 38 - 15 = 68.
- Neither = 12.
- Journals only = 30.

## PARTITIONS
- Non-empty, disjoint pieces covering the set.
- Good coding categories for single choice form a partition.
- Check for gaps and overlaps in age bands.

## CARTESIAN PRODUCT
- A x B is all ordered pairs.
- Its size is |A| times |B|.
- It underlies factorial designs.

## RELATIONS
- A set of ordered pairs.
- Reflexive: every a relates to itself.
- Symmetric: aRb gives bRa.
- Transitive: aRb and bRc give aRc.

## EQUIVALENCE AND ORDER
- Equivalence relations split a set into classes.
- Partial orders are reflexive, antisymmetric and transitive.
- Total orders compare every pair.
- Preference data may break transitivity.

## FUNCTIONS AS SETS
- Each input pairs with exactly one output.
- Injective, surjective and bijective as usual.
- A record ID should map to one participant.

## CARDINALITY
- Two sets match in size when a bijection exists.
- Integers and rationals are countable.
- Reals are uncountable.
- Cantor's diagonal argument shows it.

## PARADOXES AND AXIOMS
- The set of all sets not containing themselves leads to contradiction.
- Axiomatic set theory, such as ZFC, restricts set formation.
- The continuum hypothesis is independent of ZFC if consistent.

## LIMITS OF FORMAL SYSTEMS
- Goedel: consistent, effectively axiomatized systems rich enough for arithmetic are incomplete.
- It does not mean nothing can be known.
- Avoid loose uses outside logic.

## BOOLEAN SEARCH
- AND narrows, OR broadens, NOT excludes.
- Parenthesize OR groups.
- (teen* OR adolescent*) AND sleep.
- NOT can remove relevant records.
- Syntax varies by database.

## ELIGIBILITY LOGIC
- Write inclusion rules as testable conditions.
- State whether all or any must hold.
- Age 18 to 25 should say whether ends count.
- Test with borderline cases.

## SPREADSHEET LOGIC
- IF, AND, OR follow these laws.
- Blank cells may act as zero or false.
- Test each branch.

## DEFINITIONS
- Say what is inside and what is outside.
- Avoid circular wording.
- Keep one term for one idea.

## FUZZY AND MANY-VALUED IDEAS
- Some concepts have vague borders.
- Missing is a third state in databases.
- Do not force unknown into false.

## TEACHING LOGIC
- Use everyday cases, then symbols.
- Show why a false premise makes an implication true by convention.
- Ask for a counterexample.

## PRACTICE PROMPTS
- Negate "every file was coded". Answer: some file was not coded.
- Contrapositive of "if rain then wet". Answer: if not wet then no rain.
- Subsets of a 4-element set. Answer: 16.

## REVIEWING AN ARGUMENT
- State what follows and what does not.
- Point to the exact step that fails.
- Offer a repair, such as an added premise.
- Be respectful to the author.

## FINAL CHECK
- Terms defined.
- Quantifiers and domain clear.
- Form valid.
- Premises supported.

## WORKED TRUTH TABLE
- Test (p implies q) and p, therefore q.
- Rows: TT, TF, FT, FF.
- Both premises are true only in row TT.
- There q is true, so the form is valid.

## WORKED INVALID FORM
- If a program works, scores rise.
- Scores rose.
- Therefore the program works.
- This affirms the consequent.
- Practice, maturation or an easier test could explain it.

## WORKED MODUS TOLLENS
- If all items loaded as planned, the factor count is three.
- The count is not three.
- So not all items loaded as planned.
- The premise itself still needs support.

## WORKED NEGATION
- Claim: every school that adopted the plan improved.
- Negation: at least one adopting school did not improve.
- One verified case refutes the claim.

## WORKED EQUIVALENCE
- not(p and not q) equals not p or q.
- That equals p implies q.

## WORKED POWER SET
- The set {a,b,c} has 8 subsets.
- They include the empty set and the set itself.

## WORKED THREE SETS
- A = 40, B = 35, C = 30, AB = 15, AC = 12, BC = 10, ABC = 5.
- Union = 105 - 37 + 5 = 73.
- Exactly two = 15 + 12 + 10 - 15 = 22.

## WORKED EQUIVALENCE RELATION
- Integers related when their difference is divisible by 3.
- It is reflexive, symmetric and transitive.
- It gives three classes.

## VACUOUS TRUTH
- "All members of the empty set are even" is true.
- "All dropouts completed the posttest" means little with none.
- Report that the group was empty.

## IMPLICATION IS NOT CAUSE
- Material implication concerns truth values only.
- Causal claims need design and evidence.

## NECESSITY AND POSSIBILITY
- "Can", "may" and "must" express different strength.
- Match the word to the evidence.

## ENTHYMEMES
- Arguments often omit a premise.
- Supply it charitably.
- Then ask whether it is true.

## STEEL-MANNING
- State the strongest form of a view before testing it.
- This avoids straw man errors.

## TOULMIN MODEL
- Claim, data, warrant, backing, qualifier and rebuttal.
- It suits research argument in prose.

## ARGUMENT MAPPING
- Draw premises supporting conclusions.
- Separate linked from independent support.
- Weak links become visible.

## BURDEN OF PROOF
- The one making a claim supplies support.
- Lack of disproof is not proof.

## ABSENCE OF EVIDENCE
- It counts against a claim only when evidence was expected and sought.
- State how hard the search was.

## DEFINITION TYPES
- Lexical reports usage.
- Stipulative fixes a meaning for this work.
- Operational states how to measure.

## CATEGORY CHECKS
- Codes should be mutually exclusive when single coding is required.
- They should be exhaustive or include "other".

## DATABASE LOGIC
- An inner join keeps matches in both tables.
- A left join keeps all rows of the left.
- A wrong join silently changes the sample.

## NULL VALUES
- In SQL, comparison with NULL gives unknown.
- Filters may drop those rows.
- Test for NULL explicitly.

## OPERATOR PRECEDENCE
- NOT usually binds before AND, and AND before OR.
- Search databases may differ.
- Use parentheses.

## MODAL AND TEMPORAL NOTE
- Some logics handle necessity or time.
- Name the system if a claim relies on it.

## PARACONSISTENCY NOTE
- Real records can contradict each other.
- Flag and resolve them; do not reason from both.

## FORMALIZING A CLAIM
- "Every participant who consented was interviewed."
- For all x: C(x) implies I(x).
- It does not say everyone consented.

## QUANTITY WORDS
- "Most" means more than half unless defined.
- "Some" means at least one in logic.
- Prefer counts in results.

## PUZZLE SOLVING
- List conditions.
- Assume one case and follow consequences.
- Reject cases that contradict.

## AUDITING CRITERIA
- Run invented test records through the rules.
- Label them as test records.
- Check that each is classified once.

## HONESTY IN ARGUMENT
- Do not hide a weak premise in wording.
- Say when a step is an assumption.

## DIAGNOSING LEARNERS
- Converse errors are very common.
- Ask for a case where the converse fails.

## MORE PRACTICE
- Is p or not p a tautology? Answer: yes.
- Size of A x B for sizes 3 and 4. Answer: 12.
- Is "divides" symmetric? Answer: no.

## WRITING CONDITIONS
- Use "if and only if" only when both directions hold.
- Use "provided that" for a required condition.

## LAST HABIT
- Look for the counterexample first.
- Then try to prove the claim.
- Report which one succeeded.

## LOGIC OF SURVEY SKIPS
- A skip rule is a conditional.
- If no job, skip job questions.
- Check that answers never violate it.

## DOUBLE BARRELED ITEMS
- "Clear and useful" joins two claims.
- A single answer cannot show which holds.
- Split the item.

## NEGATIVE WORDING
- Double negatives invite errors.
- Prefer a direct statement.

## DECISION TABLES
- List every condition combination.
- Assign an action to each.
- Gaps and conflicts become obvious.

## CLOSING THOUGHT
- Clear logic is clear writing.
- One claim per sentence helps both.

## ONE MORE TEST
- Ask what would make the statement false.
- If nothing could, say it is true by definition.
