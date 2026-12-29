# INFORMATION THEORY SKILLS

- Covers measures of uncertainty and information, coding limits, channels and research uses.
- Goal: use information measures with correct units, assumptions and estimation care.
- For probability, read PROBABILITY THEORY SKILLS.

## WHEN TO USE
- A study measures uncertainty, diversity or dependence.
- Compression, coding or communication is involved.
- A model uses cross-entropy or KL divergence.
- A learner studies information theory.

## CORE STANCE
- Information here concerns uncertainty, not meaning or truth.
- State the logarithm base.
- Probabilities must be defined and estimated.
- Estimates from small samples are biased.

## SURPRISE
- I(x) = -log p(x).
- Rare outcomes carry more.
- Certain outcomes carry none.
- Independent surprises add.

## UNITS
- Base 2 gives bits.
- Base e gives nats.
- Base 10 gives hartleys.
- 1 nat is about 1.443 bits.

## ENTROPY
- H(X) = -sum p log p.
- Average surprise.
- Zero probability terms count as 0.
- H >= 0 for discrete variables.

## MAXIMUM ENTROPY
- With n outcomes, H is at most log n.
- Equality holds when all are equally likely.
- A fair coin has 1 bit.

## WORKED ENTROPY
- Probabilities 1/2, 1/4, 1/4.
- H = 0.5 + 0.5 + 0.5 = 1.5 bits.

## BINARY ENTROPY
- H(p) = -p log p - (1-p) log(1-p).
- H(0.9) is about 0.469 bits.
- It peaks at p = 0.5.

## JOINT ENTROPY
- Uncertainty of the pair.
- At most H(X) + H(Y).
- Equality means independence.

## CONDITIONAL ENTROPY
- H(Y|X) = H(X,Y) - H(X).
- Average remaining uncertainty.
- Conditioning does not increase entropy on average.

## CHAIN RULE
- H(X,Y) = H(X) + H(Y|X).
- It extends to many variables.

## MUTUAL INFORMATION
- I(X;Y) = H(X) + H(Y) - H(X,Y).
- Symmetric and non-negative.
- Zero exactly when independent.
- Captures nonlinear dependence.

## WHAT MUTUAL INFORMATION IS NOT
- It gives no direction.
- It does not show cause.
- It gives no sign of the relation.

## NORMALIZED FORMS
- Several normalizations exist.
- Name the one used.

## KL DIVERGENCE
- D(P||Q) = sum p log(p/q).
- Non-negative; zero when P = Q.
- Not symmetric, so not a distance.
- Infinite if Q is zero where P is not.

## CROSS-ENTROPY
- H(P,Q) = -sum p log q.
- Equals H(P) + D(P||Q).
- Common classification loss.

## JENSEN-SHANNON
- Symmetric, bounded divergence from a mixture.
- In bits it is at most 1.
- Its square root is a metric.

## DIFFERENTIAL ENTROPY
- For densities it can be negative.
- It changes with units.
- A normal has 0.5 log(2 pi e sigma^2).

## DATA PROCESSING INEQUALITY
- If X to Y to Z is a Markov chain, I(X;Z) <= I(X;Y).
- Processing cannot create information about the source.

## SOURCE CODING
- Lossless coding needs on average at least H bits per symbol.
- Block coding approaches this.
- No lossless method shrinks every file.

## PREFIX CODES
- No codeword begins another.
- Decoding is immediate.

## KRAFT INEQUALITY
- Binary prefix lengths satisfy sum 2^(-l) <= 1.

## HUFFMAN CODING
- Merge the two least likely repeatedly.
- Optimal among symbol-by-symbol prefix codes.
- Average length is within 1 bit of H.

## WORKED HUFFMAN
- Probabilities 0.5, 0.25, 0.25.
- Codes 0, 10, 11.
- Average 1.5 bits, equal to H.

## ARITHMETIC AND DICTIONARY CODING
- Arithmetic coding handles fractional bits.
- Lempel-Ziv learns repeated strings.

## LOSSY COMPRESSION
- Trades size for distortion.
- Rate-distortion theory gives the limit.
- Do not compress research images so that evidence changes.

## CHANNELS
- Input, output and transition probabilities.
- Capacity is the maximum mutual information over inputs.

## BINARY SYMMETRIC CHANNEL
- Flip probability p.
- Capacity 1 - H(p).
- At p = 0.5 it is zero.

## CODING THEOREM
- Rates below capacity permit arbitrarily small error with long codes.
- Above capacity they do not.
- It does not name a practical code.

## SHANNON-HARTLEY
- C = B log2(1 + S/N).
- Use linear S/N, not decibels.
- Assumes a band-limited Gaussian noise channel.

## ERROR DETECTION
- Parity finds any odd number of bit flips.
- CRC catches many burst errors.

## ERROR CORRECTION
- Minimum distance d detects d-1 errors.
- It corrects floor((d-1)/2).
- Hamming (7,4) corrects one.

## REPETITION CODE
- Send three copies and take the majority.
- Simple but rate 1/3.

## CHECKSUMS IN DATA MANAGEMENT
- Hashes confirm a file is unchanged.
- Store them with archived data.

## ENCRYPTION DIFFERENCE
- Coding for errors is not secrecy.
- Compression is not encryption.

## PASSWORD ENTROPY
- Random choice of length n from k symbols gives n log2 k bits.
- Human-chosen passwords have far less.

## DECISION TREES
- Information gain = entropy before minus weighted entropy after.
- It favors many-valued features.

## PERPLEXITY
- 2^H in bits, or e^H in nats.
- An effective number of choices.

## DIVERSITY INDICES
- Shannon index is entropy of category shares.
- Effective categories = e^H.
- Evenness = H / ln S.

## WORKED DIVERSITY
- Shares 0.7, 0.2, 0.1.
- H = 0.802 nats.
- Effective number 2.23 of 3.

## MODEL SELECTION LINK
- AIC estimates relative information loss.
- Minimum description length favors short total descriptions.

## ESTIMATION BIAS
- Plug-in entropy tends to be too low in small samples.
- Plug-in mutual information tends to be too high.
- Use corrections or permutation baselines.

## CONTINUOUS DATA
- Binning changes results.
- Report bins or estimator.

## COMPARING VALUES
- Use the same categories and base.
- Different category counts need care.

## REDUNDANCY
- 1 - H/Hmax.
- Language is redundant, which aids error recovery.

## QUALITATIVE RESEARCH CAUTION
- Code diversity is not richness of meaning.
- Do not replace interpretation with entropy.

## COMMUNICATION LESSON
- Clear writing reduces reader uncertainty.
- This is analogy, not measurement.

## REPORTING
- Define variables, base, estimator, sample size and uncertainty.

## COMMON ERRORS
- Mixing bits and nats.
- Treating KL as symmetric.
- Using decibels directly.
- Reading dependence as cause.

## TEACHING
- Play a yes-or-no question game.
- Count questions needed.
- Connect to entropy.

## PRACTICE PROMPTS
- Entropy of 8 equal outcomes. Answer: 3 bits.
- Capacity of a noiseless binary channel. Answer: 1 bit.
- Correction power for distance 5. Answer: 2.

## FINAL CHECK
- Units named.
- Zero cases handled.
- Bias considered.
- Meaning not overstated.

## WORKED JOINT CASE
- Cells: (0,0) 0.4, (0,1) 0.1, (1,0) 0.1, (1,1) 0.4.
- Marginals are even, so H(X) = H(Y) = 1 bit.
- H(X,Y) = 1.722 bits.
- Mutual information is 0.278 bits.

## WORKED CONDITIONAL ENTROPY
- Using that table, H(Y|X) = 0.722 bits.
- Knowing X removes 0.278 bits of doubt about Y.

## WORKED KL
- P = (0.5, 0.5) and Q = (0.9, 0.1).
- D(P||Q) = 0.737 bits.
- D(Q||P) = 0.531 bits.
- The two differ.

## WORKED CROSS-ENTROPY
- True class probability 1, model gives 0.8.
- Loss is -ln 0.8 = 0.223 nats.
- At 0.1 the loss is 2.303.

## WORKED INFORMATION GAIN
- Ten cases, five yes and five no: 1 bit.
- A split gives groups 4 yes 1 no, and 1 yes 4 no.
- Each has 0.722 bits.
- Gain is 0.278 bits.

## WORKED CHANNEL
- Flip rate 0.1.
- H(0.1) = 0.469.
- Capacity is 0.531 bits per use.

## WORKED SHANNON-HARTLEY
- B = 3000 Hz and SNR 30 dB.
- Linear ratio is 1000.
- C is about 29,900 bits per second.

## WORKED HAMMING IDEA
- Four data bits gain three parity bits.
- Each error position gives a distinct syndrome.
- One flipped bit can be located and fixed.

## WORKED PASSWORD
- 12 random characters from 62 symbols.
- Entropy is 12 log2 62 = 71.5 bits.

## TYPICAL SEQUENCES
- Long random strings mostly fall in a typical set.
- Its size is about 2^(nH).
- This explains why compression works.

## ENTROPY RATE
- The per-symbol uncertainty of a process.
- Dependence lowers it below single-symbol entropy.

## TRANSFER ENTROPY
- A directed measure of predictive information.
- It is not proof of causation.
- Hidden drivers can produce it.

## FISHER INFORMATION DIFFERENCE
- It measures how sharply data identify a parameter.
- It is not Shannon entropy.
- Read STATISTICAL THEORY AND MODELING SKILLS.

## KOLMOGOROV COMPLEXITY
- Length of the shortest program producing a string.
- It is uncomputable in general.

## MAXIMUM ENTROPY MODELS
- Choose the flattest distribution meeting known constraints.
- Known mean on positive reals gives exponential.
- Known mean and variance on the reals gives normal.

## GIBBS INEQUALITY
- Cross-entropy is at least entropy.
- This is why KL is non-negative.

## LOG-LIKELIHOOD LINK
- Minimizing average cross-entropy maximizes likelihood.

## SEARCH AND QUESTIONS
- A yes-or-no question gives at most 1 bit.
- The best one splits probability evenly.

## IDENTIFIABILITY OF PEOPLE
- About 33 bits can single out one person among the world's population.
- A few attributes add up quickly.
- Protect combinations, not only names.

## TEXT ANALYSIS USES
- Entropy of word choice describes variability.
- Text length affects it.
- Compare equal sample sizes.

## SURVEY USES
- Entropy can flag items with little variation.
- It does not judge item validity.

## SIGNAL IN NOISE
- More noise lowers information per observation.
- Repetition can recover it at a cost.

## SAMPLING AND QUANTIZATION
- Sampling discretizes time.
- Quantization discretizes value.
- Both can lose information.

## BIT DEPTH
- n bits give 2^n levels.
- 16 bits give 65,536.

## FILE SIZE ARITHMETIC
- Uncompressed audio = rate x bytes per sample x channels x seconds.
- Plan storage before recording interviews.

## BITS AND BYTES
- A byte is 8 bits.
- Network speed is often in bits per second.

## LOSSLESS FOR ARCHIVES
- Keep master files lossless where possible.
- Record the format.

## ESTIMATOR OPTIONS
- Plug-in, Miller-Madow and Bayesian estimators exist.
- Report the choice.

## PERMUTATION BASELINE
- Shuffle one variable and recompute mutual information.
- Compare the observed value with that spread.

## INTERVALS
- Bootstrap with care since entropy estimates are biased.

## REVIEWING CLAIMS
- "More information" may mean only more variability.
- Ask what variable and what base.

## ETHICAL NOTE
- Do not treat low entropy behavior as low human worth.
- Measures describe distributions only.

## EXPLAINING PLAINLY
- Entropy is how unsure you are before looking.
- Mutual information is how much one thing tells about another.

## HONESTY RULES
- Never report entropy without the probabilities or data.
- Label worked values as illustrations.

## DIAGNOSING LEARNERS
- Confusing high entropy with disorder of meaning is common.
- Use a coin and a die.

## MORE PRACTICE
- Surprise of probability 1/8 in bits. Answer: 3.
- Entropy of a certain event. Answer: 0.
- Perplexity for 2 bits. Answer: 4.

## LAST HABIT
- Check entropy lies between 0 and log n.
- Check mutual information is not above either entropy.
- State the base once more.

## WORKED EFFECTIVE CHOICES
- Four equal categories give 2 bits and perplexity 4.
- Shares 0.97, 0.01, 0.01, 0.01 give about 0.24 bits.
- The effective number is then about 1.2.

## FINAL REMINDER
- Say what random variable the measure describes.
- Say how its probabilities were obtained.
- State what the number cannot tell us.

## WORKED REDUNDANCY
- A source with 1.5 bits over 4 symbols has a maximum of 2 bits.
- Redundancy is 1 - 0.75 = 0.25.
- An ideal code saves a quarter over 2 bits per symbol.

## COMMON QUESTION
- Can random data be compressed?
- On average, no.
- A fair random bit needs one bit to store.
- Apparent savings on random files are chance or format overhead.

## STUDY ROUTE
- Probability first, then entropy, then coding, then channels.
- Work each idea with a three-symbol source.
- Return to the definitions often.

## REVIEW PROMPT
- Ask which decision the measure will inform.
- If none, say it is descriptive only.

## CLOSING RULE
- Count bits, not meanings.

## ONE MORE PRACTICE
- Entropy of shares 1/2 and 1/2 in nats. Answer: about 0.693.
- Bits needed to label 30 items at fixed length. Answer: 5.
