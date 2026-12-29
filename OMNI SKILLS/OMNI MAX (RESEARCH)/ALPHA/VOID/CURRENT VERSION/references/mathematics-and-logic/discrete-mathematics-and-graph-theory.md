# DISCRETE MATHEMATICS AND GRAPH THEORY SKILLS

- Covers counting, recurrences, number facts, algorithms, graph theory and network analysis.
- Goal: count and model discrete structures exactly and read network results with care.
- For set operations, read MATHEMATICAL LOGIC AND SET THEORY SKILLS.
- For induction, read PROOF TECHNIQUES SKILLS.

## WHEN TO USE
- A problem asks how many ways something can happen.
- Objects and links form a network.
- An algorithm or recursive rule needs analysis.
- A learner studies discrete mathematics.

## CORE STANCE
- Decide whether order matters and whether repeats are allowed.
- Check small cases by listing.
- Define what a node and a link mean before measuring.
- A network drawing is not an analysis.

## DISCRETE OBJECTS
- Countable and separate items: integers, strings, graphs.
- Contrast with continuous quantities.
- State whether the collection is finite.

## SUM AND PRODUCT RULES
- Disjoint alternatives add.
- Successive independent choices multiply.
- 3 shirts and 4 trousers give 12 outfits.
- Overlapping cases need subtraction.

## FACTORIALS
- n! = n(n-1)...1 and 0! = 1.
- 5! = 120.
- Factorials grow very fast.

## PERMUTATIONS
- Ordered choices without repeats: n!/(n-r)!.
- Choosing president and secretary from 10 gives 90.
- With repeats allowed: n^r.

## COMBINATIONS
- Unordered: C(n,r) = n!/(r!(n-r)!).
- A committee of 2 from 10 gives 45.
- C(n,r) = C(n,n-r).

## REPEATED LETTERS
- Divide by the factorials of repeat counts.
- LEVEL has 5!/(2!2!) = 30 arrangements.

## STARS AND BARS
- Non-negative solutions of x1+...+xk = n number C(n+k-1, k-1).
- 10 items into 3 boxes gives 66.
- Items are identical and boxes distinct.

## BINOMIAL THEOREM
- (a+b)^n = sum C(n,k) a^k b^(n-k).
- Row sums of Pascal's triangle are 2^n.
- C(n,k) = C(n-1,k-1) + C(n-1,k).

## INCLUSION AND EXCLUSION
- |A or B| = |A| + |B| - |A and B|.
- For three sets, add back the triple overlap.
- From 1 to 100, multiples of 2 or 5 number 60.

## PIGEONHOLE PRINCIPLE
- More items than boxes forces a box with two.
- Among 13 people, two share a birth month.
- It proves existence without naming the case.

## DERANGEMENTS
- Arrangements with no item in its own place.
- D(3) = 2 and D(4) = 9.
- The proportion tends to 1/e.

## CIRCULAR ARRANGEMENTS
- n distinct people round a table: (n-1)!.
- If reflections match, halve it for n above 2.

## RECURRENCE RELATIONS
- Define a term using earlier terms.
- Give initial conditions.
- Fibonacci: F_n = F_(n-1) + F_(n-2).

## SOLVING LINEAR RECURRENCES
- Write the characteristic equation.
- a_n = 5a_(n-1) - 6a_(n-2) gives roots 2 and 3.
- General form A 2^n + B 3^n.
- Initial values fix A and B.

## TOWER OF HANOI
- T(n) = 2T(n-1) + 1 with T(1) = 1.
- Closed form 2^n - 1.
- Prove it by induction.

## GENERATING FUNCTIONS
- A power series whose coefficients are the sequence.
- 1/(1-x) encodes all ones.
- They turn recurrences into algebra.

## DIVISIBILITY AND PRIMES
- a divides b if b = ak for an integer k.
- There are infinitely many primes.
- The sieve of Eratosthenes lists small ones.

## EUCLIDEAN ALGORITHM
- gcd(a,b) = gcd(b, a mod b).
- gcd(252,198): 54, 36, 18, 0 remainders, so 18.
- It is fast even for large numbers.

## CONGRUENCES
- a = b mod n when n divides a - b.
- Add and multiply congruences safely.
- Division needs the divisor to be coprime with n.

## CRYPTOGRAPHY NOTE
- Public key methods rely on hard number problems.
- Never design custom security for real participant data.
- Use vetted libraries and institutional tools.

## BOOLEAN ALGEBRA
- Variables take 0 or 1.
- AND, OR, NOT obey De Morgan laws.
- Used in circuits and database search strings.

## ALGORITHMS
- A finite, unambiguous procedure.
- State input, output and stopping rule.
- Argue correctness, then cost.

## GROWTH ORDERS
- 1, log n, n, n log n, n^2, 2^n, n!.
- Big O is an upper bound up to a constant.
- Theta gives matching bounds.
- Constants still matter for small inputs.

## SEARCHING AND SORTING
- Linear search is O(n).
- Binary search is O(log n) on sorted data.
- Comparison sorting needs order n log n in the worst case.

## COMPLEXITY CLASSES
- P: solvable in polynomial time.
- NP: solutions checkable in polynomial time.
- Whether P equals NP is an open problem.
- NP-complete problems often need heuristics at scale.

## GRAPH DEFINITIONS
- A graph is a set of vertices and edges.
- Edges may be directed, weighted or multiple.
- A simple graph has no loops or repeated edges.

## DEGREE
- The number of edges at a vertex.
- The degree sum is twice the edge count.
- So the number of odd-degree vertices is even.

## SPECIAL GRAPHS
- Complete K_n has n(n-1)/2 edges.
- Bipartite graphs split into two sides.
- A graph is bipartite when it has no odd cycle.

## PATHS AND CONNECTIVITY
- A walk may repeat; a path does not repeat vertices.
- A cycle returns to its start.
- A graph is connected if every pair has a path.
- Directed graphs have strong and weak connectivity.

## TREES
- Connected and acyclic.
- n vertices give n - 1 edges.
- Exactly one path joins each pair.

## SPANNING TREES
- Kruskal adds cheapest edges without making cycles.
- Prim grows one tree outward.
- Both find a minimum spanning tree.

## SHORTEST PATHS
- Breadth-first search for unweighted graphs.
- Dijkstra for non-negative weights.
- Bellman-Ford allows negative edges and detects negative cycles.

## EULER AND HAMILTON
- An Euler circuit uses every edge once.
- In a connected graph it exists when all degrees are even.
- A Hamilton cycle visits every vertex once.
- No simple test decides Hamilton cycles.

## PLANARITY
- Drawable without crossings.
- Connected planar graphs satisfy V - E + F = 2.
- K5 and K3,3 are not planar.

## COLORING
- Adjacent vertices get different colors.
- The minimum number is the chromatic number.
- Planar graphs need at most four.
- Exam timetabling is a coloring problem.

## MATCHING AND FLOWS
- A matching shares no vertex between edges.
- Maximum flow equals minimum cut.
- Used for assignment and capacity problems.

## NETWORK MEASURES
- Density = links present / links possible.
- Degree centrality counts direct ties.
- Betweenness counts shortest paths through a node.
- Closeness reflects distance to others.
- Eigenvector centrality rewards well-connected neighbors.

## CLUSTERING AND COMMUNITIES
- Clustering measures closed triangles.
- Community methods can give different partitions.
- Report the algorithm and settings.

## NETWORK RESEARCH DESIGN
- Define the boundary of the network.
- State how ties were collected.
- Missing nodes distort measures.
- Observations in a network are not independent.

## NETWORK ETHICS
- Ties name people who may not have consented.
- Removing names may not hide a distinct position.
- Report aggregate results where possible.
- Read RESEARCH PRIVACY AND DATA PROTECTION SKILLS.

## VISUALIZING NETWORKS
- Layout distance often has no exact meaning.
- Explain size and color encodings.
- Avoid unreadable dense plots; summarize instead.

## WORKED DEGREE CASE
- Edges AB, AC, AD, BC.
- Degrees: A 3, B 2, C 2, D 1.
- Sum 8 equals twice 4.
- Density = 4/6 = 0.67.

## WORKED COUNTING CASE
- A 4-digit code with no repeated digit: 10x9x8x7 = 5,040.
- Leading zero is allowed in a code.
- As a number it would give 4,536.

## COMMON ERRORS
- Using permutations for unordered groups.
- Double counting overlaps.
- Adding when choices should multiply.
- Reading centrality as importance without context.

## TEACHING
- Let the learner list a tiny case.
- Ask if swapping two picks changes the outcome.
- Draw the graph before naming measures.

## REPORTING
- State the counting assumption.
- Define nodes, edges and weights.
- Name algorithm and software.
- Report network size and missingness.

## PRACTICE PROMPTS
- C(8,3). Answer: 56.
- Edges in K7. Answer: 21.
- gcd(48,18). Answer: 6.
- Handshakes among 12 people. Answer: 66.

## MULTINOMIAL COUNTS
- Split n items into labeled groups of sizes a, b, c.
- The count is n!/(a! b! c!).
- Six students into three labeled pairs gives 90.
- Unlabeled pairs give 15.

## SELECTIONS WITH RESTRICTIONS
- Count the unrestricted total first.
- Subtract the forbidden cases.
- Committees of 3 from 5 women and 4 men with a woman: 84 - 4 = 80.

## LATTICE PATHS
- Paths moving right and up in an m by n grid: C(m+n, m).
- A 3 by 2 grid has 10 paths.

## CATALAN NUMBERS
- 1, 1, 2, 5, 14, 42.
- C_n = C(2n,n)/(n+1).
- They count balanced parentheses and binary trees.

## COUNTING FUNCTIONS
- From k items to n targets there are n^k functions.
- One to one functions number n!/(n-k)!.
- Onto counts use inclusion and exclusion.

## DOUBLE COUNTING
- Count one collection in two ways.
- The handshake lemma is an example.
- It yields identities without heavy algebra.

## BIJECTIVE ARGUMENTS
- Match each object with exactly one in another set.
- Equal sizes follow.
- Subsets of n items match binary strings of length n.

## BASE CONVERSION
- Binary 1011 equals 11.
- Divide repeatedly by the base and read remainders upward.
- Hexadecimal groups four bits.

## CHECK DIGITS
- Modular sums catch common typing errors.
- They detect errors but do not secure data.
- Useful when coding participant forms.

## HASHING NOTE
- A hash maps data to fixed-length strings.
- Hashing small identifier sets can be reversed by guessing.
- It is not anonymization by itself.

## FINITE STATE MACHINES
- States, inputs and transitions.
- Useful for participant flow or protocol logic.
- Every state needs a rule for each input.

## FLOWCHARTS AND DECISION TREES
- Each branch needs a clear condition.
- Paths should be exhaustive.
- Check for unreachable boxes.

## LOOP INVARIANTS
- A statement true before and after each pass.
- Show start, maintenance and end.
- This proves an algorithm correct.

## MASTER THEOREM IDEA
- T(n) = aT(n/b) + f(n) covers many divide-and-conquer costs.
- Merge sort has T(n) = 2T(n/2) + n.
- Its cost is order n log n.

## DYNAMIC PROGRAMMING
- Solve overlapping subproblems once.
- Store the results.
- Knapsack and shortest paths are examples.

## GREEDY METHODS
- Take the best local choice each step.
- It is optimal only for some problems.
- Coins 1, 3, 4 making 6: greedy gives 4+1+1, but 3+3 is better.

## BACKTRACKING
- Build a solution step by step.
- Abandon branches that break constraints.
- Used for timetables and puzzles.

## GRAPH REPRESENTATIONS
- Adjacency matrix: fast lookup, large memory.
- Adjacency list: efficient for sparse graphs.
- Edge list: easy to collect and store.

## GRAPH TRAVERSAL
- Breadth-first explores level by level.
- Depth-first follows a branch before returning.
- Both take order V + E time with lists.

## DIRECTED ACYCLIC GRAPHS
- No directed cycles.
- They admit a topological order.
- Used for task dependencies and causal diagrams.

## CAUSAL DIAGRAM NOTE
- Arrows are assumptions, not findings.
- Common causes open confounding paths.
- Conditioning on a collider can create bias.
- Justify each missing arrow.

## CRITICAL PATH
- The longest path through a task network.
- It sets the minimum project time.
- Delay on it delays the whole study.

## BIPARTITE NETWORKS
- Two node types, such as authors and papers.
- Projection to one type loses information.
- Say how projected weights were set.

## CITATION NETWORKS
- Co-citation links works cited together.
- Coupling links works sharing references.
- Counts show attention, not quality.

## EGO NETWORKS
- One focal person and their ties.
- Suited to survey collection.
- Protect the named contacts.

## SMALL WORLD AND SCALE FREE
- Small worlds have short paths and high clustering.
- Heavy-tailed degrees are often claimed too quickly.
- Test against alternative distributions.

## COMPONENTS
- Report the number and the largest size.
- Many path measures are undefined across components.
- State how these were handled.

## CUT POINTS AND BRIDGES
- Removing them disconnects parts.
- They mark fragile links in a system.

## RECIPROCITY AND TRIADS
- Reciprocity is the share of two-way ties.
- Transitivity is closed triples over all connected triples.

## RANDOM GRAPH BASELINE
- Compare a measure with random graphs of similar size.
- State the null model used.

## WORKED SHORTEST PATH
- AB = 4, AC = 1, CB = 2, BD = 5, CD = 8.
- Best distance to B is 3 through C.
- Best distance to D is 8 by A, C, B, D.

## WORKED SPANNING TREE
- On the same edges Kruskal picks AC 1, CB 2 and BD 5.
- AB 4 would form a cycle.
- Total weight is 8.

## WORKED RECURRENCE
- a_0 = 2, a_1 = 5 with a_n = 5a_(n-1) - 6a_(n-2).
- A + B = 2 and 2A + 3B = 5.
- So A = B = 1 and a_2 = 13.

## PROBABILITY LINK
- Counting gives probabilities when outcomes are equally likely.
- State that assumption.
- Read PROBABILITY THEORY SKILLS.

## SAMPLING LINK
- C(N,n) counts possible samples.
- From 50 people, samples of 5 number 2,118,760.

## REVIEW QUESTIONS FOR NETWORK PAPERS
- How were boundaries set?
- What share of members responded?
- Are directed ties treated as directed?
- Do the measures answer the question?

## HONESTY RULES
- Never invent ties or nodes to complete a network.
- Label toy graphs as illustrations.
- Say when a heuristic was used instead of an exact method.

## DIAGNOSING LEARNERS
- Mixing order and no order is the usual fault.
- Ask for two concrete outcomes and compare.
- Build the formula from the small case.

## LAST HABIT
- Test the formula at n = 1 and n = 2.
- Recount by another method.
- Keep definitions consistent.
