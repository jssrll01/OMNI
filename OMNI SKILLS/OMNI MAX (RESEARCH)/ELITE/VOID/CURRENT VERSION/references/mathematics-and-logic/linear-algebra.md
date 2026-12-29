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
