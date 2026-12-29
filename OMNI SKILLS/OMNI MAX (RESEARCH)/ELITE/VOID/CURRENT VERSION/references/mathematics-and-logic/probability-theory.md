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
