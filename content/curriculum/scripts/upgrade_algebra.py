"""Ten published algebra lessons: explicit symbols, transformations and numerical checks."""
from upgrade_pilot import augment
from upgrade_python_foundations import profile

PROFILES={
'mathematics-basic-algebra-and-functions':profile(
 'An affine function scales a reading and shifts its baseline. To recover the input, undo those operations in reverse order. A zero scale erases the original reading.',
 'Every permitted input has one output, but several inputs may share an output. An inverse function requires unique recovery on the chosen domain. Composition feeds one function’s output into the next; exchanging their order changes the operation. Equality-preserving algebra must apply defined operations to both sides.',
 'With slope two and intercept three, input four maps to eleven. Undoing the shift gives eight; undoing the scale gives four. Squaring the output gives 121, whereas squaring the input first gives sixteen and then the affine function gives thirty-five.',
 'Implement a zero-slope-safe inverse. Hint 1: check a before division. Hint 2: return (y-b)/a for a nonzero slope. Worked solution: the inverse of output eleven at a=2,b=3 is four; inputs -2,0,4 round-trip from outputs -1,3,11. For a=0,b=3, output three has infinitely many candidate inputs, so reject unique inversion rather than returning one arbitrarily.',
 'Do not divide by the slope without checking it is nonzero. An inverse of squaring also needs a domain restriction: both two and minus two square to four. A malformed inequality in this lesson’s prior derivation is corrected in the retained source.',
 'Why does a zero-slope affine function lack a unique inverse on the real line?',['Every input maps to the same intercept.','Zero is outside the real numbers.','Every function must be one-to-one.'],0,'Multiplying by zero destroys information about the input; subtracting the intercept cannot recover it.'),
'mathematics-exponents-and-logarithms':profile(
 'Logs turn products into sums and represent enormous positive scales without explicitly forming them. A common shift can also keep exponential calculations in a safe numerical range.',
 'Natural logarithm is the inverse of the positive exponential. Log-sum-exp factors out the largest exponent before evaluating exponentials. For finite nonempty inputs, shifted exponents are nonpositive and cannot overflow; the method still needs explicit policies for all-infinite or empty inputs.',
 'For [1000,1000], subtracting the maximum yields [0,0]. Their exponentials are [1,1], sum two; add the maximum back after taking log, giving 1000+log(2), approximately 1000.693147. Subtracting this normalizer from each log-weight and exponentiating gives [0.5,0.5].',
 'Add seventeen to both logits. Hint 1: the maximum shifts by seventeen. Hint 2: differences from the maximum do not change. Worked solution: log-sum-exp increases by seventeen but normalized probabilities remain [0.5,0.5]. Test both identities. Reject or deliberately handle an empty vector rather than calling max without a defined policy.',
 'Maximizing a positive likelihood and its log has the same maximizers, but not identical gradients. A stable finite-input formula is not a complete policy for infinities. Do not compute log(exp(1000)+exp(1000)) directly.',
 'What changes when seventeen is added to every finite logit?',['The normalized probabilities change by seventeen.','The log-sum-exp shifts by seventeen; probabilities stay unchanged.','All exponentials become zero.'],1,'The common multiplicative factor cancels during normalization; the logarithmic normalizer retains the additive shift.'),
'mathematics-summation-notation':profile(
 'Sigma notation is a precise loop specification: name the running index, its range and the quantity added on each pass. A weighted average also needs the correct total-weight denominator.',
 'A bound index exists only within its sum and can be renamed consistently. Summing a constant once per observation gives n copies of that constant. Squaring errors before summation is different from squaring an averaged signed error, because signs can cancel before squaring.',
 'For values [2,4,8] and weights [1,2,1], products are [2,8,8]. The accumulator becomes two, ten, eighteen. Total weight is four, so the weighted mean is 4.5. Errors [1,-2,0] have squared sum five and mean squared error 5/3; their mean error is -1/3 and its square is only 1/9.',
 'Multiply all weights by seven. Hint 1: recompute both numerator and denominator. Hint 2: cancel their common factor. Worked solution: numerator 126, denominator 28, ratio 4.5. If all weights are zero, no normalized weighted mean exists; an explicit error is preferable to an arbitrary zero result.',
 'Do not divide a weighted sum by observation count unless total weight actually equals that count. State nonnegative-weight and positive-total assumptions when interpreting the result as a mixture average.',
 'Why is the weighted denominator four rather than three?',['The weights sum to four.','The largest value is four.','Every mean has denominator four.'],0,'The numerator counts contributions according to weights; matching normalization divides by their total.'),
'mathematics-scalars-vectors-matrices-and-tensors':profile(
 'Shapes describe organized measurements. Label axes by meaning before manipulating them: rows can mean observations and columns features, but the buffer itself cannot enforce those names.',
 'A scalar has no array axes, a vector one and a matrix two. A shape-(n,) vector is not a shape-(n,1) column matrix. Broadcasting compares trailing lengths, so it can form every pairwise difference instead of matching corresponding observations.',
 'Rows [1,10] and [3,14] have column means [2,12]. Subtracting gives [-1,-2] and [1,2], whose column sums vanish. Prediction column [1,2,3] minus target vector [1,2,3] forms a (3,3) table; only its diagonal is the intended three matched zero residuals.',
 'Repeat centering for one row [1,10]. Hint 1: compute mean with axis=0,keepdims=True. Hint 2: subtract the resulting (1,2) array. Worked solution: means [1,10] and centered output [0,0], shape (1,2). Repeat with three rows to avoid relying on accidental square shapes.',
 'reshape can preserve element count while changing the meaning of axes. An operation passing a shape check does not establish semantic alignment. Name every axis before selecting which one to reduce.',
 'Why can (3,1) minus (3,) create nine differences?',['Trailing singleton axes broadcast across independent row and column coordinates.','Every subtraction duplicates its inputs three times.','Targets always require nine labels.'],0,'The shapes align as (3,1) and (1,3), giving a grid rather than a matched vector.'),
'mathematics-dot-products-and-matrix-multiplication':profile(
 'A dot product is a weighted tally: multiply corresponding coordinates and add. Matrix multiplication repeats that tally for each output row/column pair.',
 'The inner feature dimension must match. For C=AB, entry C_ir sums A_ij*B_jr over the shared j dimension, leaving i and r. Projection chooses a scale on a nonzero reference direction that minimizes squared residual length; at the optimum the residual is orthogonal to that direction.',
 'The dot product [1,2] with [3,4] is three plus eight, giving eleven. In the matrix example, first-row/first-column gives 1*2+2*1=4 and first-row/second-column gives 1*0+2*2=4. Repeating gives second row [10,8]. Elementwise multiplication would instead yield [[2,0],[3,8]].',
 'Project x=[1,2] onto w=[3,4]. Hint 1: compute w@x=11 and w@w=25. Hint 2: multiply w by 11/25. Worked solution: projection [33/25,44/25], residual [-8/25,6/25]; its dot product with w is (-24+24)/25=0. Reject w=[0,0], where the scale formula divides by zero.',
 'Do not exchange A and B merely because both products happen to be dimensionally legal. * and @ perform different operations. Raw dot-product similarities also depend on feature scales.',
 'Which index is summed out in C_ir=sum_j A_ij B_jr?',['j, the shared feature dimension.','i, the output row.','r, the output column.'],0,'The contraction eliminates j and leaves the row i and output coordinate r.'),
'mathematics-transpose-and-inverse':profile(
 'Transpose swaps row/column roles. An inverse reverses a reversible transformation. These are different operations, even when a special matrix makes them coincide.',
 'A square matrix has a two-sided inverse only when its columns are independent. The two-by-two formula follows from multiplying by the proposed inverse numerator and obtaining determinant times identity. For solving a system, a factorization-based solve avoids explicitly constructing the inverse; conditioning remains a separate concern.',
 'For [[2,1],[1,1]], determinant is one and inverse [[1,-1],[-1,2]]. Multiplying the inverse by [5,3] gives [5-3,-5+6]=[2,1]. Substituting into the original gives [2*2+1,2+1]=[5,3].',
 'Verify the inverse on both sides. Hint 1: compute each of four output entries. Hint 2: diagonal entries must be one, off-diagonal zero. Worked solution: both A@inverse and inverse@A equal identity. Then solve with np.linalg.solve and check the residual against [5,3], rather than only comparing two implementations.',
 'A small determinant is not a scale-independent sensitivity test. A rectangular matrix has no two-sided inverse. Transpose reverses product order: (AB).T=B.T@A.T, not A.T@B.T in general.',
 'Why is inverse construction invalid when ad-bc equals zero?',['The proposed formula divides by zero and unique recovery fails.','Transpose stops existing.','Every matrix entry becomes zero.'],0,'The determinant condition identifies singularity; a singular matrix may still contain nonzero entries and have consistent nonunique systems.'),
'mathematics-determinants-and-rank':profile(
 'Rank counts independent directions; determinant describes signed volume scaling for square matrices. A transformation that collapses a plane onto a line loses one direction.',
 'Dependent columns have a nonzero combination that maps to zero. Full rank is needed for a unique square inverse. Numerical rank uses singular-value tolerances because measured and floating-point quantities are not exact symbolic declarations. Scaling units changes determinant magnitude.',
 'For [[1,2],[2,4]], column two is twice column one, determinant 1*4-2*2=0, and rank one. Multiplying by [-2,1] gives zero. Changing bottom-right to five makes determinant one and the two columns independent.',
 'Append a duplicate of an existing feature. Hint 1: identify the linear relation before SVD. Hint 2: count independent directions rather than columns. Worked solution: a duplicate lies in the old span, so rank does not increase. For the displayed rank-one matrix, adding a copy of either column still leaves one independent direction; use a justified tolerance in the numerical check.',
 'Do not equate number of columns with rank or exact nonzero determinant in floating arithmetic with a well-conditioned problem. A determinant sign describes orientation, not classification quality.',
 'What does the nonzero null input [-2,1] demonstrate?',['The columns have a dependence and information can be lost.','The rank must be two.','The input vector is not permitted because it is nonzero.'],0,'Distinct inputs separated by that null direction produce identical outputs, preventing unique inversion.'),
'mathematics-vector-spaces':profile(
 'A basis is a coordinate system built from independent directions. The same geometric vector has different coordinate numbers in a different basis.',
 'A span contains all linear combinations. A basis adds independence, ensuring unique coefficients. If a nonzero null vector exists for the proposed basis matrix, adding that null vector to any coefficient solution produces the same represented vector. An affine set shifted from zero need not be a vector subspace.',
 'Basis directions [1,1] and [1,-1] combine as 3*[1,1]+1*[1,-1]=[4,2]. Thus [3,1] are coefficients in the new basis, while [4,2] are the standard coordinate values. The rank-one 2-by-3 example has two independent lost input directions by rank-nullity.',
 'Replace the second basis direction with twice the first. Hint 1: all combinations then lie on the line through [1,1]. Hint 2: ask whether [4,2] lies on that line. Worked solution: it does not, so there is no representation for this target. A target [4,4] instead has infinitely many representations; distinguish nonexistence from nonuniqueness.',
 'Do not confuse coordinates with the represented vector. A set containing zero is not automatically a subspace; closure must also hold. A dependent spanning collection is not a basis.',
 'Why are the coordinates [3,1] unique in the original two-vector basis?',['The basis columns are independent.','Every pair of vectors is independent.','Their entries are positive.'],0,'If two coordinate solutions existed, their difference would be a null vector; independence forces that difference to zero.'),
'mathematics-eigenvalues-and-eigenvectors':profile(
 'Most vectors change direction under a matrix. An eigenvector follows a special direction that is only scaled, possibly with a sign reversal.',
 'Rearranging Av=lambda*v gives a homogeneous shifted system. A nonzero solution requires the shifted matrix to be singular. Real symmetric matrices admit an orthonormal eigenbasis; eigenvector signs are arbitrary, and repeated eigenvalues allow choices of basis within their eigenspaces.',
 'Matrix [[2,1],[1,2]] sends [1,1] to [3,3], scale three, and [1,-1] to itself, scale one. Their squared lengths are two, so division by sqrt(2) normalizes them. The example stores eigenvalues [1,3] in the same order as the corresponding columns of Q.',
 'Negate the second column of Q and reconstruct A. Hint 1: the column remains a valid eigenvector. Hint 2: its corresponding row in Q.T changes sign too. Worked solution: the rank-one contribution contains both signs and remains unchanged. Compare eigenpair residuals and reconstruction instead of requiring a solver’s exact eigenvector signs.',
 'The zero vector satisfies Av=lambda*v for every lambda but is excluded from the eigenvector definition. Nonsymmetric real matrices can have complex eigenpairs; do not apply the symmetric guarantee universally.',
 'Why does negating an eigenvector preserve its eigenvalue?',['A(-v)=-Av=lambda*(-v).','The eigenvalue must change sign too.','Negation always gives the zero vector.'],0,'Linearity preserves the same scale along the same one-dimensional direction.'),
'mathematics-svd':profile(
 'SVD finds orthogonal input directions, stretches them by nonnegative amounts and places them along orthogonal output directions. Truncation discards weaker directional components.',
 'Reduced factors reconstruct the matrix as U diag(s) V.T. The singular values measure directional stretch, not signed eigenvalues. Their squared sum equals squared Frobenius norm. Keeping the largest k minimizes rank-k squared reconstruction error, but this is not automatically predictive accuracy or centered PCA variance.',
 'For diagonal stretches three and one in a 3-by-2 matrix, squared energy is nine plus one, totaling ten. Rank zero predicts the zero matrix and loses ten. Rank one retains the stretch-three component and loses one; rank two reconstructs everything and loses zero.',
 'Reconstruct at ranks zero, one and two. Hint 1: use zero columns for rank zero. Hint 2: scale retained U columns by matching singular values. Worked solution: A_k=(U[:,:k]*s[:k])@Vt[:k,:], with squared errors [10,1,0]. A ninety-percent retained squared norm here does not establish ninety-percent downstream task accuracy.',
 'Compare reconstruction, not the exact signs of singular vectors. Computing A.T@A can square the condition number; its derivation is not an instruction to implement a numerically inferior SVD algorithm.',
 'What squared reconstruction error remains after retaining singular value three and discarding one?',['One.','Three.','Ninety percent predictive error.'],0,'The discarded rank-one component contributes the square of its singular value: one squared.'),
}

MATH={
'mathematics-basic-algebra-and-functions':[
 (r'y=ax+b','Let x be the real input, y the output, a the slope and b the intercept.'),
 (r'y-b=ax','Subtract the same intercept from both sides to undo the shift.'),
 (r'x=(y-b)/a,\quad a\ne0','Divide by the nonzero slope to undo the scale; this condition is necessary.'),
 (r'x=(11-3)/2=4','Insert the worked output and parameters.'),
 (r'a((y-b)/a)+b=y','Substitute the proposed inverse to verify the original output is recovered.')],
'mathematics-exponents-and-logarithms':[
 (r'S=\sum_{i=1}^n e^{z_i},\quad m=\max_i z_i','Let z_i be finite log-weights, n their positive count, S their unnormalized weight sum, and m the largest log-weight.'),
 (r'S=e^m\sum_i e^{z_i-m}','Factor out the same positive e^m from every term.'),
 (r'\log S=m+\log\sum_i e^{z_i-m}','Use log of a product to avoid directly forming the large factor.'),
 (r'\log S=1000+\log(1+1)\approx1000.693147','The two shifted teaching logits are zero, so both exponentials are one.'),
 (r'p_i=e^{z_i-\log S}=1/2','Each p_i is a normalized probability; equal weights share the total equally.')],
'mathematics-summation-notation':[
 (r'N=\sum_{i=1}^3 w_ix_i=1(2)+2(4)+1(8)=18','N denotes the numerator, x_i a value, and w_i its nonnegative weight.'),
 (r'W=\sum_iw_i=1+2+1=4','W is total weight, assumed strictly positive.'),
 (r'\mu_w=N/W=18/4=4.5','Normalize the weighted sum by its total weight.'),
 (r'\frac{\sum_i7w_ix_i}{\sum_i7w_i}=\frac{7N}{7W}=\mu_w','A common positive scaling cancels; relative weights determine the mean.')],
'mathematics-scalars-vectors-matrices-and-tensors':[
 (r'X=\begin{bmatrix}1&10\\3&14\end{bmatrix},\quad X\in\mathbb R^{2\times2}','X has two observation rows and two feature columns in this fixture.'),
 (r'\mu=( (1+3)/2,(10+14)/2 )=(2,12)','mu lists the feature means across observations.'),
 (r'Z_{ij}=X_{ij}-\mu_j','Center entry i,j by its feature j mean; Z is the centered matrix.'),
 (r'Z=\begin{bmatrix}-1&-2\\1&2\end{bmatrix},\quad\sum_iZ_{ij}=0','Compute every entry and check zero sums per feature.')],
'mathematics-dot-products-and-matrix-multiplication':[
 (r'J(c)=\lVert x-cw\rVert^2=x^Tx-2c\,w^Tx+c^2w^Tw','Let x be the vector to approximate, nonzero w the reference direction, c its scalar coefficient and J squared residual length.'),
 (r'J\prime(c)=-2w^Tx+2c\,w^Tw','Differentiate with respect to c, treating vectors as fixed.'),
 (r'J\prime(c)=0\Longrightarrow c=(w^Tx)/(w^Tw)','Set the derivative to zero; nonzero w makes the denominator positive and the quadratic strictly convex.'),
 (r'c=11/25,\quad w^T(x-cw)=11-(11/25)25=0','Use the worked vectors to verify the orthogonal residual.')],
'mathematics-transpose-and-inverse':[
 (r'A=\begin{bmatrix}a&b\\c&d\end{bmatrix},\quad D=ad-bc','Define the four entries of A and its two-dimensional determinant D.'),
 (r'A\begin{bmatrix}d&-b\\-c&a\end{bmatrix}=\begin{bmatrix}D&0\\0&D\end{bmatrix}','Multiply row by column: cross terms cancel and both diagonal terms equal D.'),
 (r'A^{-1}=D^{-1}\begin{bmatrix}d&-b\\-c&a\end{bmatrix},\quad D\ne0','Divide the product by nonzero D to obtain identity.'),
 (r'x=\begin{bmatrix}1&-1\\-1&2\end{bmatrix}\begin{bmatrix}5\\3\end{bmatrix}=\begin{bmatrix}2\\1\end{bmatrix}','For A=[[2,1],[1,1]], apply the inverse to the right-hand side and then verify Ax.')],
'mathematics-determinants-and-rank':[
 (r'A=\begin{bmatrix}1&2\\2&4\end{bmatrix},\quad\det A=1(4)-2(2)=0','Define the example matrix and calculate its determinant from the two cross-products.'),
 (r'A(-2,1)^T=-2(1,2)^T+(2,4)^T=(0,0)^T','A nonzero input produces zero because column two doubles column one.'),
 (r'\mathrm{rank}(A)=1','One nonzero column spans all outputs; two columns do not provide two independent directions.'),
 (r'B=\begin{bmatrix}1&2\\2&5\end{bmatrix},\quad\det B=5-4=1','The modified B no longer collapses a direction and has rank two.')],
'mathematics-vector-spaces':[
 (r'x=c_1(1,1)^T+c_2(1,-1)^T=(4,2)^T','Let c_1,c_2 be coefficients in the displayed two-direction basis for target vector x.'),
 (r'c_1+c_2=4,\quad c_1-c_2=2','Equate the first and second standard coordinates separately.'),
 (r'2c_1=6\Longrightarrow c_1=3','Add the equations to cancel c_2.'),
 (r'c_2=4-c_1=1','Substitute the first coefficient into the first coordinate equation.'),
 (r'B(3,1)^T=(4,2)^T','With B storing the two basis columns, reconstruct the target to verify the coefficients.')],
'mathematics-eigenvalues-and-eigenvectors':[
 (r'Av=\lambda v\Longrightarrow(A-\lambda I)v=0,\quad v\ne0','A is the matrix, v a nonzero eigenvector, lambda its scale, and I identity.'),
 (r'\det(A-\lambda I)=(2-\lambda)^2-1','A nonzero null vector requires singularity; expand the shifted determinant of the example.'),
 (r'\lambda^2-4\lambda+3=(\lambda-1)(\lambda-3)=0','Expand and factor the characteristic polynomial.'),
 (r'\lambda\in\{1,3\}','One factor must vanish, giving the two eigenvalues.'),
 (r'A(1,1)^T=(3,3)^T=3(1,1)^T','Substitute the stretch-three direction to check the defining relation.')],
'mathematics-svd':[
 (r'A=\sum_{j=1}^r s_ju_jv_j^T','A is the matrix, r its rank, s_j positive singular stretches in descending order, and u_j/v_j orthonormal output/input directions.'),
 (r'\lVert A\rVert_F^2=\sum_js_j^2=3^2+1^2=10','Orthogonality makes squared component energies add; the Frobenius norm sums squared entries.'),
 (r'A_1=3u_1v_1^T','Retain only the largest-stretch component for the rank-one approximation.'),
 (r'\lVert A-A_1\rVert_F^2=1^2=1','The discarded orthogonal component supplies the entire squared reconstruction error.'),
 (r'\text{retained squared energy}=9/10=0.9','Compute the retained norm fraction without interpreting it as downstream prediction quality.')]
}

if __name__=='__main__':
    for lid,activity in PROFILES.items():
        activity['derivation']=MATH[lid]
        if lid=='mathematics-basic-algebra-and-functions': activity['sourceFixes']=[('If $a\ne0$',r'If $a\ne0$')]
        augment(lid,activity,stage='algebra-linear-10')
