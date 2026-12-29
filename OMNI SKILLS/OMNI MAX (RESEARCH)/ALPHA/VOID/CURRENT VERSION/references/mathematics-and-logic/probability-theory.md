# PROBABILITY THEORY SKILLS

- Covers probability axioms, conditioning, random variables, distributions, limit theorems and processes.
- Goal: model uncertainty with stated assumptions and compute probabilities correctly.
- For drawing samples, read PROBABILITY SAMPLING SKILLS.
- For estimation and inference theory, read STATISTICAL THEORY SKILLS.

## WHEN TO USE
- A question involves chance, risk or uncertainty.
- A screening or test result needs interpretation.
- A model assumes a distribution.
- A learner studies probability.

## CORE STANCE
- Define the experiment, outcomes and events first.
- State independence only when justified.
- Keep the direction of conditioning straight.
- Probabilities lie between 0 and 1.
- Rare events still happen across many trials.

## SAMPLE SPACE AND EVENTS
- The sample space lists all outcomes.
- An event is a set of outcomes.
- Union means either or both.
- Intersection means both.
- Complement means not.

## AXIOMS
- P(A) >= 0.
- P(sample space) = 1.
- Countably many disjoint events add.
- All other rules follow from these.

## INTERPRETATIONS
- Classical: equally likely outcomes.
- Frequency: long-run proportion.
- Bayesian: degree of belief under coherence.
- Say which is meant when it matters.

## BASIC RULES
- P(not A) = 1 - P(A).
- P(A or B) = P(A) + P(B) - P(A and B).
- Disjoint events have zero overlap.
- "At least one" is often easiest through the complement.

## CONDITIONAL PROBABILITY
- P(A|B) = P(A and B)/P(B), with P(B) > 0.
- The condition shrinks the reference group.
- P(A|B) is generally not P(B|A).

## MULTIPLICATION RULE
- P(A and B) = P(A) P(B|A).
- Chains extend term by term.
- Drawing without replacement changes later chances.

## INDEPENDENCE
- P(A and B) = P(A)P(B).
- Equivalently, P(A|B) = P(A).
- Disjoint events with positive chance are not independent.
- Pairwise independence does not ensure joint independence.

## TOTAL PROBABILITY
- Split by a partition B1 to Bk.
- P(A) = sum of P(A|Bi)P(Bi).
- The partition must be disjoint and complete.

## BAYES THEOREM
- P(B|A) = P(A|B)P(B)/P(A).
- Prior updates to posterior.
- The base rate matters greatly.

## WORKED SCREENING CASE
- Prevalence 1%, sensitivity 90%, specificity 95%.
- Per 10,000: 100 have it and 90 test positive.
- Of 9,900 without it, 495 test positive.
- P(condition | positive) = 90/585 = 15.4%.
- This is illustrative, not clinical advice.

## TEST ACCURACY TERMS
- Sensitivity: positive among those with the condition.
- Specificity: negative among those without.
- Positive predictive value depends on prevalence.
- So does negative predictive value.

## ODDS
- Odds = p/(1-p).
- p = odds/(1+odds).
- Posterior odds = prior odds x likelihood ratio.
- Odds of 3 mean p = 0.75.

## RANDOM VARIABLES
- A function from outcomes to numbers.
- Discrete ones take countable values.
- Continuous ones have densities.
- Capital letters name the variable, small letters values.

## DISTRIBUTION FUNCTIONS
- CDF: F(x) = P(X <= x).
- PMF gives point probabilities.
- PDF gives density, not probability.
- A density may exceed 1.
- A continuous variable has zero chance at any single point.

## EXPECTATION
- E[X] = sum x p(x) or integral x f(x).
- E[aX+b] = aE[X]+b.
- E[X+Y] = E[X]+E[Y] even when dependent.
- The expected value need not be attainable.

## VARIANCE
- Var X = E[(X-mu)^2] = E[X^2] - mu^2.
- Var(aX+b) = a^2 Var X.
- Var(X+Y) = Var X + Var Y + 2 Cov.
- SD is the square root.

## COVARIANCE AND CORRELATION
- Cov = E[XY] - E[X]E[Y].
- Correlation lies between -1 and 1.
- Independence implies zero covariance when moments exist.
- The converse is false.

## BERNOULLI AND BINOMIAL
- Bernoulli: success with probability p.
- Binomial: count in n independent trials.
- P(k) = C(n,k) p^k (1-p)^(n-k).
- Mean np, variance np(1-p).

## WORKED BINOMIAL
- Ten guesses with p = 0.25.
- P(0) = 0.75^10 = 0.056.
- P(at least one) = 0.944.
- Expected correct is 2.5.

## GEOMETRIC AND NEGATIVE BINOMIAL
- Geometric: trials until first success, mean 1/p.
- Negative binomial: until r successes.
- Check which definition software uses.

## HYPERGEOMETRIC
- Sampling without replacement from a finite group.
- Mean n K/N.
- Near binomial when the sample is a small share.

## POISSON
- P(k) = e^(-L) L^k/k!.
- Mean and variance both L.
- Suits counts of independent events at a steady rate.
- Overdispersion calls for another model.

## UNIFORM
- Constant density on [a,b].
- Mean (a+b)/2, variance (b-a)^2/12.

## EXPONENTIAL
- Waiting time with rate L.
- Mean 1/L.
- Memoryless property.
- Poor fit where wear or aging matters.

## NORMAL
- Bell-shaped with mean mu and SD sigma.
- z = (x-mu)/sigma.
- About 68%, 95% and 99.7% lie within 1, 2 and 3 SDs.
- Many real variables are not normal.

## OTHER DISTRIBUTIONS
- Lognormal: log is normal.
- Gamma: positive skewed quantities.
- Beta: proportions on 0 to 1.
- Chi-square, t and F arise in inference.

## JOINT AND MARGINAL
- A joint distribution covers several variables.
- Summing or integrating gives marginals.
- Marginals alone do not fix the joint.

## CONDITIONAL EXPECTATION
- E[Y|X] is the mean of Y at a given X.
- E[E[Y|X]] = E[Y].
- Regression models this function.

## INEQUALITIES
- Markov: P(X >= a) <= E[X]/a for non-negative X and a > 0.
- Chebyshev: at most 1/k^2 lies k SDs away or more.
- They hold without a normal assumption.

## LAW OF LARGE NUMBERS
- Sample means approach the true mean under standard conditions.
- It does not promise short-run balancing.
- The gambler's fallacy misreads it.

## CENTRAL LIMIT THEOREM
- Standardized means of independent, identically distributed data with finite variance approach normal.
- The needed n depends on skew and tails.
- It concerns means, not raw data.

## STANDARD ERROR
- SD of the sample mean is sigma/sqrt(n).
- Four times the sample halves it.
- Clustering inflates it.

## MARKOV CHAINS
- The next state depends only on the current one.
- Transition matrices give step probabilities.
- A stationary distribution stays fixed.

## POISSON PROCESS
- Events occur at a constant average rate.
- Counts in separate intervals are independent.
- Gaps are exponential.

## SIMULATION
- Monte Carlo estimates probabilities by repeated draws.
- Report the number of runs and the seed.
- Error shrinks like 1/sqrt(runs).

## FAMOUS TRAPS
- Birthday problem: 23 people give just over 50%.
- Monty Hall: switching wins 2/3 under the standard rules.
- Prosecutor's fallacy swaps the conditional.
- Base rate neglect ignores prevalence.

## RISK COMMUNICATION
- Use natural frequencies such as 15 in 100.
- Give absolute and relative risk together.
- State the time period and population.

## TEACHING
- Ask the learner to draw a tree or table.
- Name the reference group each time.
- Predict before computing, then compare.

## PRACTICE PROMPTS
- Two heads in two fair tosses. Answer: 1/4.
- At least one six in two rolls. Answer: 11/36.
- Mean of Binomial(20, 0.3). Answer: 6.
- P(sum is 7) with two dice. Answer: 1/6.

## REPORTING
- State the model and assumptions.
- Show formula and values.
- Check against simulation or an extreme case.
- Say how sensitive the answer is.

## FINAL CHECK
- Probabilities sum to 1 across a partition.
- Conditioning runs the intended way.
- Independence was justified.
- Plain-language meaning is given.

## WORKED CONDITIONAL CASE
- Of 200 students, 120 attended review and 90 of them passed.
- Of 80 who did not, 40 passed.
- P(pass | attended) = 0.75.
- P(pass | not attended) = 0.50.
- P(attended | pass) = 90/130 = 0.69.
- The gap does not prove the review caused passing.

## WORKED TOTAL PROBABILITY
- Line A makes 60% with 2% defects.
- Line B makes 40% with 5% defects.
- P(defect) = 0.012 + 0.020 = 0.032.
- P(B | defect) = 0.020/0.032 = 0.625.

## WORKED WITHOUT REPLACEMENT
- A box has 5 red and 3 blue.
- P(two red) = 5/8 x 4/7 = 5/14.
- With replacement it would be 25/64.

## WORKED EXPECTED VALUE
- A ticket costs 50 and wins 1,000 with chance 0.03.
- Expected net = 30 - 50 = -20.
- It is a long-run average, not one outcome.

## WORKED DIE VARIANCE
- A fair die has mean 3.5.
- E[X^2] = 91/6.
- Variance = 35/12 = 2.92.

## WORKED POISSON
- Average 3 calls an hour.
- P(0) = e^-3 = 0.050.
- P(1) = 0.149 and P(2) = 0.224.
- P(more than 2) = 0.577.

## WORKED EXPONENTIAL
- Mean wait 10 minutes.
- P(wait over 20) = e^-2 = 0.135.
- Having waited 5 does not change the remaining law.

## WORKED NORMAL
- Scores with mean 70 and SD 8.
- A score of 86 has z = 2.
- About 2.3% lie above it if normality holds.

## WORKED NORMAL APPROXIMATION
- Binomial n = 100, p = 0.5.
- Mean 50 and SD 5.
- P(X >= 60) uses 59.5 with continuity correction.
- z = 1.9, giving about 0.029.

## WORKED MARKOV CASE
- States pass and fail.
- After pass, stay with 0.9; after fail, pass with 0.6.
- Stationary pass share p solves p = 0.9p + 0.6(1-p).
- p = 6/7.

## WORKED BAYES UPDATE
- Start with Beta(1,1) for a proportion.
- Observe 7 successes in 10.
- Posterior is Beta(8,4) with mean 0.667.

## PRIORS
- State the prior and why.
- Check sensitivity to other priors.
- Weak priors matter less with much data.
- A prior of exactly zero can never be updated.

## GENERATING FUNCTIONS
- The moment generating function is E[e^(tX)].
- Derivatives at zero give moments.
- It may not exist for heavy tails.

## HEAVY TAILS
- Some distributions lack a finite variance or mean.
- The Cauchy has neither.
- Averaging does not tame it.
- Check for extreme values in data.

## TRANSFORMATIONS OF VARIABLES
- For increasing g, F_Y(y) = F_X(g^-1(y)).
- Densities pick up a derivative factor.
- E[g(X)] is generally not g(E[X]).

## JENSEN INEQUALITY
- For convex g, E[g(X)] >= g(E[X]).
- So mean of squares is at least the squared mean.
- The log of a mean exceeds the mean log.

## SUMS OF VARIABLES
- Independent normals sum to a normal.
- Independent Poissons sum to a Poisson.
- Binomials with the same p add their trial counts.
- Densities of independent sums convolve.

## ORDER STATISTICS
- The maximum of n independent draws has CDF F^n.
- Extremes grow as samples grow.
- Do not judge risk from the mean alone.

## MULTIPLE CHANCES
- With 20 independent tests at 0.05 and all nulls true,
- P(at least one false positive) = 1 - 0.95^20 = 0.64.
- Correlated tests change the number.

## REGRESSION TO THE MEAN
- Extreme first scores tend to be followed by less extreme ones.
- It occurs without any intervention.
- Use comparison groups in evaluations.

## CONDITIONAL INDEPENDENCE
- A and B may be independent given C but not overall.
- Common causes create association.
- Selecting on a common effect can also create it.

## SELECTION EFFECTS
- Survivors are not a random sample.
- Hospital cases differ from community cases.
- State how cases entered the data.

## RANDOMNESS CHECKS
- Short random sequences contain streaks.
- People under-produce streaks when faking randomness.
- A pattern seen after the fact is weak evidence.

## RANDOM ASSIGNMENT
- Balances groups in expectation, not exactly.
- Use a documented generator and seed.
- Conceal allocation where feasible.

## RELIABILITY SYSTEMS
- Series parts: multiply reliabilities when independent.
- Parallel parts: 1 minus product of failure chances.
- Two 0.9 parts give 0.81 in series and 0.99 in parallel.

## QUEUE NOTE
- Arrival and service rates set waiting behavior.
- The queue grows without bound if arrivals reach capacity.
- Read OPTIMIZATION AND OPERATIONS RESEARCH SKILLS.

## WHEN INPUTS ARE UNKNOWN
- Give a formula with symbols.
- Show a range of plausible values, labeled.
- Ask for the real prevalence or rate.
- Do not present a guessed rate as fact.

## ELICITING SUBJECTIVE CHANCES
- Ask for frequencies, not vague words.
- Record who judged and on what basis.
- Separate judgment from data.

## REVIEW QUESTIONS
- Is independence plausible here?
- What is the reference class?
- Was the event chosen before seeing data?
- Are absolute numbers reported?

## WRITING ABOUT PROBABILITY
- Prefer "estimated chance" for model outputs.
- Name the model.
- Avoid "impossible" for merely unlikely.
- Avoid "proves" for high probability.

## ETHICS OF RISK STATEMENTS
- Individual predictions carry large uncertainty.
- Group rates can stigmatize.
- Health and legal decisions need qualified judgment.

## DIAGNOSING LEARNERS
- Multiplying without independence is common.
- So is adding overlapping events.
- A two-way table exposes both.

## LAST HABIT
- Test with p = 0 and p = 1.
- Recompute through the complement.
- State what would change the answer.

## COUPON COLLECTING
- Collecting all n types takes about n times the sum 1 + 1/2 + ... + 1/n draws.
- For 6 die faces that is 14.7 rolls.
- It assumes equally likely types.

## WAITING FOR A FIRST SUCCESS
- With p = 0.2 the expected wait is 5 trials.
- P(no success in 5) = 0.8^5 = 0.33.
- An average is not a guarantee.

## BOUNDS FOR UNIONS
- P(A or B) is at most P(A) + P(B).
- This holds without independence.
- It gives a safe upper limit for combined risk.

## CHANCE IN RESEARCH CLAIMS
- A surprising match may be expected among many comparisons.
- Count how many chances there were.
- Ask whether the hypothesis came first.

## CLOSING RULE
- Words like likely need a number when a decision rests on them.

## FINAL REMINDER
- Say what the sample space is.
- Say what was assumed about chance.
