# LINEAR ALGEBRA SKILLS

- Covers vectors, matrices, systems, spaces, eigen methods, projections and decompositions.
- Goal: use matrix methods correctly and explain what the results represent.
- For regression use in studies, read REGRESSION AND MULTIVARIATE ANALYSIS SKILLS.
- For stable computation, read NUMERICAL AND COMPUTATIONAL METHODS SKILLS.

## WHEN TO USE
- Data form a table of cases by variables.
- Several linear equations must be solved together.
- A method mentions eigenvalues, components or least squares.
- A learner is studying matrices.

## CORE STANCE
- Write dimensions beside every matrix.
- Order of multiplication matters.
- Check that an inverse exists before using it.
- Prefer solving a system to forming an inverse.
- A component is a mathematical direction, not automatically a real trait.

## SCALARS AND VECTORS
- A scalar is a single number.
- A vector is an ordered list.
- State whether it is a row or column.
- Entries may carry different units, which limits some operations.

## VECTOR OPERATIONS
- Add entry by entry with equal lengths.
- Scalar multiplication scales each entry.
- A linear combination adds scaled vectors.
- The span is the set of all such combinations.

## DOT PRODUCT
- u . v = sum of u_i v_i.
- u . v = |u||v| cos t.
- Zero means orthogonal.
- (1,2,3) . (4,-5,6) = 12.

## NORMS AND DISTANCE
- Euclidean norm: sqrt of the sum of squares.
- Manhattan norm: sum of absolute values.
- Maximum norm: largest absolute entry.
- Distances depend on variable scales.

## COSINE SIMILARITY
- cos t = u . v / (|u||v|).
- Ignores length and compares direction.
- Common for text vectors.
- Undefined for a zero vector.

## MATRIX BASICS
- An m x n matrix has m rows and n columns.
- a_ij is in row i and column j.
- The transpose swaps rows and columns.
- A symmetric matrix equals its transpose.

## MATRIX ADDITION AND SCALING
- Shapes must match.
- Add corresponding entries.
- Scaling multiplies every entry.

## MATRIX MULTIPLICATION
- (m x n)(n x p) gives m x p.
- Entry ij is row i dotted with column j.
- AB and BA need not both exist or be equal.
- Multiplication is associative and distributes over addition.
- AB = 0 can happen with neither zero.

## WORKED PRODUCT
- A = [[1,2],[3,4]] and B = [[0,1],[1,0]].
- AB = [[2,1],[4,3]] swaps columns.
- BA = [[3,4],[1,2]] swaps rows.

## TRANSPOSE RULES
- (AB)^T = B^T A^T.
- (AB)^-1 = B^-1 A^-1 when both inverses exist.
- X^T X is symmetric and positive semidefinite.

## SPECIAL MATRICES
- Identity: ones on the diagonal.
- Diagonal: zeros elsewhere.
- Triangular: zeros on one side.
- Orthogonal: Q^T Q = I.
- Sparse: mostly zeros.

## MATRICES AS MAPS
- A matrix sends vectors to vectors linearly.
- Its columns are images of the basis vectors.
- Rotation, scaling, shear and projection are examples.
- Composition is multiplication.

## LINEAR SYSTEMS
- Write as Ax = b.
- Solutions: none, exactly one or infinitely many.
- b must lie in the column space to be solvable.

## GAUSSIAN ELIMINATION
- Swap rows, scale a row, or add a multiple of one row.
- Reach row echelon form.
- Back substitute.
- A row reading 0 = 1 means no solution.
- Columns without pivots give free variables.

## WORKED SYSTEM
- 2x + y = 5 and x - y = 1.
- Adding gives 3x = 6, so x = 2.
- Then y = 1.
- Check: 2(2) + 1 = 5.

## DETERMINANT
- For 2 x 2: ad - bc.
- It is the signed area scale factor.
- Zero means singular.
- det(AB) = det A det B.
- Scaling one row scales det by that factor.
- det(kA) = k^n det A for n x n.

## INVERSE
- A A^-1 = I, for square nonsingular A.
- 2 x 2 inverse: (1/(ad-bc)) [[d,-b],[-c,a]].
- [[2,1],[1,1]] has inverse [[1,-1],[-1,2]].
- Verify by multiplying.

## INDEPENDENCE
- Vectors are independent if only zero coefficients give zero.
- Dependence means one is redundant.
- In data this is perfect collinearity.

## BASIS AND DIMENSION
- A basis spans a space and is independent.
- Every basis of a space has the same size.
- Coordinates depend on the chosen basis.

## VECTOR SPACE AXIOMS
- Closed under addition and scalar multiplication.
- Contains a zero vector and additive inverses.
- Polynomials and functions can form vector spaces.

## SUBSPACES OF A MATRIX
- Column space: all Ax.
- Null space: all x with Ax = 0.
- Row space and left null space complete the set.

## RANK
- The number of independent columns.
- Equals the number of independent rows.
- rank + nullity = number of columns.
- Full column rank gives unique least squares coefficients.

## LINEAR TRANSFORMATION TEST
- T(u + v) = T(u) + T(v).
- T(cu) = cT(u).
- A shift by a constant is affine, not linear.

## EIGENVALUES
- Av = lambda v with v nonzero.
- Solve det(A - lambda I) = 0.
- The eigenvector keeps its line under A.
- Trace equals the sum of eigenvalues.
- Determinant equals their product.

## WORKED EIGEN CASE
- A = [[2,1],[1,2]].
- (2 - L)^2 - 1 = 0 gives L = 3 and 1.
- Vectors: (1,1) for 3 and (1,-1) for 1.
- They are orthogonal because A is symmetric.

## DIAGONALIZATION
- A = P D P^-1 when there are enough independent eigenvectors.
- Powers become easy: A^k = P D^k P^-1.
- Not every matrix is diagonalizable.
- Real symmetric matrices are orthogonally diagonalizable.

## POSITIVE DEFINITE
- x^T A x > 0 for all nonzero x.
- Symmetric case: all eigenvalues positive.
- Covariance matrices are positive semidefinite.

## ORTHOGONALITY AND GRAM-SCHMIDT
- Orthonormal sets have unit, perpendicular vectors.
- Gram-Schmidt builds them one at a time.
- The classical version can lose accuracy numerically.

## PROJECTION
- Onto vector a: (a.b / a.a) a.
- The error is orthogonal to a.
- Onto a column space: X (X^T X)^-1 X^T y.

## LEAST SQUARES
- Minimize |y - Xb|^2.
- Normal equations: X^T X b = X^T y.
- QR methods are more stable in computation.
- Residuals are orthogonal to the columns of X.

## WORKED LEAST SQUARES
- Points (1,2), (2,3), (3,5).
- Means are 2 and 3.333.
- Slope = 3/2 = 1.5.
- Intercept = 3.333 - 3 = 0.333.
- Residuals sum to zero.

## SINGULAR VALUE DECOMPOSITION
- A = U S V^T for any real matrix.
- Singular values are non-negative.
- They are square roots of eigenvalues of A^T A.
- Truncation gives the best low-rank approximation in least squares.

## PRINCIPAL COMPONENTS
- Center the data first.
- Components are eigenvectors of the covariance matrix.
- Eigenvalues give variance along each.
- Standardize when units differ.
- Signs of components are arbitrary.

## PCA CAUTIONS
- PCA is not the same as factor analysis.
- Large variance is not necessarily important.
- State the rule for keeping components.

## OTHER DECOMPOSITIONS
- LU for solving systems.
- Cholesky for positive definite matrices.
- QR for least squares.
- Choose by matrix structure.

## CONDITION NUMBER
- Ratio of largest to smallest singular value.
- Large values mean small input errors can grow.
- Near collinearity gives large values.

## MARKOV MATRICES
- Entries are non-negative.
- Rows or columns sum to 1, depending on convention.
- A steady state satisfies pi P = pi for row convention.
- Uniqueness needs conditions such as irreducibility.

## DATA AS MATRICES
- Rows are cases and columns variables by common convention.
- Document coding of categories.
- Missing values need a stated method before matrix steps.

## DUMMY CODING
- k categories need k - 1 indicators with an intercept.
- Using all k causes perfect collinearity.
- The omitted group is the reference.

## COMMON ERRORS
- Assuming AB = BA.
- Canceling matrices like numbers.
- Using an inverse of a non-square matrix.
- Skipping centering in PCA.
- Comparing distances across unscaled variables.

## TEACHING
- Start with 2 x 2 pictures.
- Show columns as moved basis vectors.
- Ask the learner to check dimensions first.

## PRACTICE PROMPTS
- Determinant of [[3,1],[2,4]]. Answer: 10.
- Rank of [[1,2],[2,4]]. Answer: 1.
- Dot of (2,0) and (0,5). Answer: 0.
- Eigenvalues of diag(4,7). Answer: 4 and 7.

## REPORTING
- Define matrices and dimensions.
- Name the decomposition and software.
- State preprocessing.
- Report explained variance or residuals.
- Note sensitivity to scaling.

## FINAL CHECK
- Shapes are compatible.
- Existence conditions were checked.
- Results were verified by substitution.
- Interpretation does not exceed the mathematics.

## MATRIX TRACE
- The trace is the sum of diagonal entries.
- tr(AB) = tr(BA) when both products exist.
- It appears in degrees of freedom of linear fits.

## BLOCK MATRICES
- Partition large matrices into blocks.
- Multiply blocks like entries when shapes fit.
- Block diagonal systems solve separately.

## OUTER PRODUCT
- u v^T is a matrix of rank one for nonzero vectors.
- Covariance matrices are sums of outer products.

## COVARIANCE MATRIX
- With centered data X, S = X^T X/(n - 1).
- Diagonals are variances.
- Off-diagonals are covariances.
- The correlation matrix is the standardized version.

## WORKED COVARIANCE
- x = (1,2,3) and y = (2,4,6).
- Centered: (-1,0,1) and (-2,0,2).
- Var x = 1, var y = 4, covariance = 2.
- Correlation is 1.

## WORKED PROJECTION
- Project (3,4) onto (1,0) to get (3,0).
- The error (0,4) is perpendicular.
- Lengths satisfy 9 + 16 = 25.

## WORKED INCONSISTENT SYSTEM
- x + y = 2 and x + y = 3.
- Elimination gives 0 = 1.
- There is no solution.
- Least squares would give x + y = 2.5.

## WORKED FREE VARIABLE
- x + y + z = 6 and y - z = 0.
- Let z = t.
- Then y = t and x = 6 - 2t.
- There are infinitely many solutions.

## HOMOGENEOUS SYSTEMS
- Ax = 0 always has x = 0.
- Nonzero solutions exist when rank is below the column count.
- Solutions form a subspace.

## GENERAL SOLUTION
- One particular solution plus any null space vector.
- This describes every solution of Ax = b.

## COFACTOR EXPANSION
- Expand along the row with most zeros.
- Signs alternate in a checkerboard.
- It is too costly for large matrices; use elimination.

## TRIANGULAR DETERMINANT
- Multiply the diagonal entries.
- Row swaps flip the sign.
- Adding a row multiple leaves it unchanged.

## PSEUDOINVERSE
- It generalizes the inverse to any matrix.
- It gives the minimum norm least squares solution.
- It is computed from the SVD.

## REGULARIZATION
- Ridge adds lambda to the diagonal of X^T X.
- It stabilizes near-collinear problems.
- It biases coefficients toward zero.
- State how lambda was chosen.

## LOW-RANK USES
- Image compression and text topics use truncated SVD.
- Recommendation systems use matrix factorization.
- Interpret factors with caution.

## ROTATION MATRIX
- [[cos t, -sin t],[sin t, cos t]] rotates counterclockwise.
- Its determinant is 1.
- Its inverse is its transpose.

## CHANGE OF BASIS
- x = P c links coordinates.
- A map in the new basis is P^-1 A P.
- Similar matrices share eigenvalues.

## COMPLEX EIGENVALUES
- Real matrices can have complex pairs.
- A rotation by 90 degrees has i and -i.
- They signal rotation or oscillation.

## REPEATED EIGENVALUES
- Algebraic multiplicity counts roots.
- Geometric multiplicity counts independent eigenvectors.
- Too few eigenvectors means not diagonalizable.

## SPECTRAL RADIUS
- The largest absolute eigenvalue.
- Powers of A tend to zero when it is below 1.
- This governs stability of x_(k+1) = A x_k.

## QUADRATIC FORMS
- x^T A x collects squared and cross terms.
- Symmetrize A before analysis.
- Signs of eigenvalues classify the form.

## MULTICOLLINEARITY SIGNS
- Large standard errors with good overall fit.
- Coefficients that flip when a variable is added.
- High variance inflation factors.
- Cutoffs are guides rather than laws.

## NETWORK MATRICES
- Adjacency matrices record links.
- Powers count walks between nodes.
- Read DISCRETE MATHEMATICS AND GRAPH THEORY SKILLS.

## INPUT-OUTPUT STYLE MODELS
- (I - A)x = d links production with demand.
- Solve only when the inverse exists.
- Check that solutions are non-negative.

## CHECKING SOFTWARE OUTPUT
- Confirm Av is close to lambda v.
- Confirm residual orthogonality.
- Watch for warnings about singularity.
- Signs and ordering of vectors may differ across tools.

## EXPLAINING PLAINLY
- A matrix is a table that can also act on lists of numbers.
- An eigenvector is a direction that only stretches.
- A component is a summary direction of spread.

## REVIEW QUESTIONS FOR A PAPER
- Were variables standardized?
- How many components were kept and why?
- Was rank deficiency handled?
- Are loadings reported?

## DIAGNOSING LEARNER ERRORS
- Multiplying entry by entry signals confusion with addition.
- Forgetting order signals a number habit.
- Have them compute AB and BA side by side.

## HONESTY RULES
- Never report decompositions that were not computed.
- Label hand examples as illustrative.
- State tolerance used to call a value zero.

## LAST HABIT
- Substitute the answer back.
- Compare dimensions once more.
- State the meaning in one sentence.
- Record the method used.

## IDEMPOTENT MATRICES
- P^2 = P marks a projection.
- The regression hat matrix is one.
- Its trace equals its rank.

## NILPOTENT AND PERMUTATION
- A nilpotent matrix has some power equal to zero.
- A permutation matrix reorders entries and is orthogonal.

## TEACHING EIGENVECTORS
- Draw a few vectors before and after the map.
- Ask which ones kept their line.
- Then introduce the equation.

## ONE MORE HABIT
- Name what each row and column stands for.
- A result without labels is hard to trust.
