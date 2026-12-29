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

## FINAL CHECK
- Units named.
- Zero cases handled.
- Bias considered.
- Meaning not overstated.
