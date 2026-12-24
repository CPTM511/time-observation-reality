# Reconstructing a finite history

**Appendix N2: Exact size, construction algorithm, and error proof**
[Premise and Phase Budget Theorem](inaccessible-history.md). A scalar query refers to the probability difference of a specified joint record, allowing for multiple retrievals to approach it. It is not equivalent to a single physical measurement. A single experiment with multiple results can provide multiple frequencies, and thus, the scalar lower bound cannot be directly replaced by the lower bound of the device settings.

## A function that operates within the current branch space.

It is known that the previous layer decomposition is Gram, and the minimal decomposition is $D=V^\dagger V$ with rank r. N1 ensures that the unknown quantity in the next step can be uniquely expressed as:

$$
X=V^\dagger F V,\qquad -I\preceq F\preceq I .
$$

Indeed, D 's nucleus is eliminated by X, and F is obtained by right compression of V. Reverse substitution can restore X. Not normalization positive or negative for a prefix u after readout is

$$
(Vu)^\dagger F(Vu).
$$

Thus, only sufficient number of $yy^\dagger$, where $y=Vu$.

**Why can it be guaranteed to add up.** Assume that the prefix of the phase number not exceeding $\lfloor\log_2 r\rfloor$ does not span all r order Hermitian matrices. There exists a non-zero Hermitian operator F that is orthogonal to all these exterior products, and a non-zero operator $V^\dagger FV$ that contains only higher-order Y terms. By the vector contraction of N2, the rank must exceed r, leading to a contradiction. It is only necessary to consider the real symmetric F, and the same proof is carried out for even budgeting. Linear solving does not require optimization to account for unseen responses.

**Construct the next layer.** is decomposed into $A^\dagger A=(I+F)/2$ and $B^\dagger B=(I-F)/2$, and the minimum number of rows is taken. Place the output in two blocks of orthogonal, bearing $L_0 y=(Ay,0)$, $L_1 y=(0,By)$. The branch coordinate for the next prefix is $u_0 L_0 y+u_1 L_1 y$, where $u_0,u_1$ denotes the operation column at the new position. During skipping, $L_0+L_1$ is an isometric mapping. The accumulated isometric mappings embed each layer projection into the same final space, providing an explicit implementation of a typical initial state and a sequence of projections. The algorithm draws more than one coordinates, Gram being the only.

**Why is it unnecessary to enumerate all prefixes.** preserves linearly independent outer products in ascending order of phase cost, with the low-cost basis already retained being available for all higher-cost bases. The extension to the specified new operation is denoted by $M yy^\dagger M^\dagger$, which is a linear mapping on the exterior product. Thus, the discarded exterior products are still represented by the retained terms that are not more expensive. Layer by layer, up to $r^2$ candidate nodes, followed by four different operations. The calculation is calculated in such a way that the amount of the excess rehem is retained until the F is questioned and the real symmetry is not projected, as another phase operation can bring the inflated weight back to the physical level.

If d is not foreseen, the precise edge of the front layer is known to select the current cost. When increasing the budget, the corresponding prefix base can be regenerated from the previously saved mapping, without requiring further inquiry regarding the previously determined F. If the data is claimed to have an exact rank, it is necessary to strictly distinguish between very small eigenvalues and zero.

## How many digital numbers are required?

Override

$$
\sum_{j=0}^{n-1}r_j^2\le\sum_{j=0}^{n-1}\min(4^j,d^2).
$$

Each item in the current situation can be modified to $r_j(r_j+1)/2$. If $d\ge2^n$, then the upper bound of the free degrees of freedom is all. In general, only one parse probability or a fixed linear combination thereof is returned per position, and no improvement over this bound is possible within a constant factor.

**Lower bound proof.** sets $d=2^k,1\le k\le n$. Before the k layers of the positive definite interior point, the rank doubles for each layer. The total number of real parameters for the first k layers that can vary freely is $(4^k-1)/3$. Each layer takes $F=2P-I$ at r=d, and P is a rank d/2 complex orthogonal projection. The sum of the ranks of the two outputs remains d, and the local coordinates of P are given by any arbitrary complex linear mapping between two half-dimensional spaces, with each layer containing $d^2/2$ real degrees of freedom. A small neighborhood is selected for smooth analytic decomposition coordinates, for example, fixing the full-rank principal block as Cholesky, and the previous layers can be reconstructed recursively from the final layer, therefore ensuring no parameter repetition. Get down below

$$
(4^k-1)/3+(n-k)d^2/2 .
$$

For the middle d, take the largest square not exceeding d. d=1 at each location with only one identifying symbol and separate treatment.

Even if the next query depends on the existing answers, all old answers can be considered as a smooth parameter family over a small region. This region has been fixed with the new inquiry. If the function is constant, the dimension is non-decreasing. Otherwise, choose a regular level set in a non-zero differential, with dimension reduced by one. The total number of questions is less than the parameter dimension, and there is always a history of unseparated couples. This is the worst-case lower bound for scalar queries, without restricting instruments that can provide a complete probability distribution on one return, and without processing queries that embed an infinite number of answers in non-physical encodings.

**Numerical self-check.** and [Independent reconstruction program](recover.py) are inputted only through the prefix query. 80 random sequences with two expressions, d=1 to 10, n for 4, 7, 9, 20. There are 8 odd-even extreme models. A total of 18,360 scalar answers were obtained to float point precision, and each 265 reading tests containing continuous phase s were taken, with 23,320 entries within $4.06\times10^{-10}$. n≤9 is no more than Gram in terms of maximum Frobenius error within $2.31\times10^{-10}$. n=20 and d=8 's duplicate uses 1,109 numbers, and the examples use 626 instances. The most unfavorable step matrix condition number is approximately $8.62\times10^7$, indicating that the inverse may be highly unstable. [Case by case](results/reconstruct.csv), [Progressively](results/stages.csv).

This step uses the probability provided by the generator. The following proof establishes the conservative stability of the system without relying on the inverse algorithm or its sufficient minimum singular value.

## If one set of explanations is low-dimensional and another is arbitrary, how will the error behave?

The **Meaning** of the two candidates may vary in projection and initial state. Let the first prefix rank always not exceed d, and the second one be arbitrary. Let $\epsilon_b$ be the maximum value of the joint record probability difference, under any phase intervention at most b times, and including all prefixes. readout is not conditional. Take

$$
k=\lfloor\log_2 d\rfloor,\quad
 C_r=\sqrt{(26^r-9^r)/2^r}.
$$

The following boundaries are intentionally kept conservative and can be truncated at 1. If n is sufficient to permit the corresponding additional control, then

$$
\epsilon_{k+1}\le 2^{k+1}(n-k)C_{k+1}\epsilon_k,\qquad
 \epsilon_t\le 2^{k+3} C_{k+2}\epsilon_{t-1}\quad(t\ge k+2).
 \tag{N2}
$$

Previously, k arbitrary phase angles were available. If only four basic readings are measured, up to k general phase can be first used for $I+\cos\phi\,X+\sin\phi\,Y$ expansion, with each position coefficient absolute value not exceeding $2+3\sqrt2$. The following error bounds must be considered within the budget: **All**, and the previous section's few reconstructions do not suffice to establish this premise.

**Prove it.** fixes the phase of a precisely t times used target, selecting r positions where the operation matrix is variable, and the remaining r positions are fixed. The probability of each specified record is the quadratic form of the r number of column tensor products, with coefficients $M,N$, the positive definite matrices of the two candidates, of order $m=2^r$. The construction method divides the variable positions into two temporary branches, 0 and 1, with the operations on the remaining positions executed as originally planned, and Gram is taken as the final branch. Each final vector is formed within the space of the corresponding branch in the original historical layer.

Command $M-N=\lambda Y^{\otimes r}+B$, B not fully Y. Expand the remaining bubble coefficients, with a single parameter for measuring the spread factors I, Z, X, Y, up to 2, 2, 3, 3, respectively. Each term's phase position is at least one less than the error, controlled by $\epsilon_{t-1}$. Pauli exclusion principle.

$$
\|B\|_{\rm op}\le\|B\|_{\rm F}
 \le C_r\epsilon_{t-1}=a .
$$

If $|\lambda|>a$, then the half of the characteristic values of Y will not change their sign. So M and N each have at least $m/2$ thongs. For example, on the positive definite space of the positive ion, M is strictly positive. Only r=k+2 positions can be selected for t≥k+2, and thus $m/2>d$ is impossible. $|\lambda|\le a$, the target operating column squared is m, the difference is not greater than $2ma$.

When t=k+1, select r=t. After the last phase position has not received any results, the two branches at this position are orthogonal, so $\lambda=0$. Each time the matrix is read out, the parent matrix is divided into two positive definite matrices, and the total Y coefficient is summed. If the absolute values of the two sub-coefficients exceed a, then each of the two end vectors formed by the first candidate is at least m/2 -dimensional. Due to the orthogonality of the two results at the same position, the total dimension is at least m, violating $d<m$. At least one value does not exceed a. Along the selected path, the absolute value of each step does not exceed a. At most n−t times are read, plus the cost of B, which is the first boundary. Proof.

The argument permits another set of candidates to use any large space. It did not incorporate control error, axis misalignment, and system prior program changes into the model, and therefore should not be directly applied to [Real superconducting data](../m-quantum-memory/superconducting-qubits.md). It also fails to extend the stability of combined probability to any normalized probability under arbitrary sparse conditions.

**Why is the number of trials important?** does not admit a complete prediction error bound that is valid for any n, depends only on d, and tends to zero with $\epsilon_k\to0$. The two-dimensional counterexample in the next section even causes the total performance of low-budget **Output Distribution** to approach zero, while the single-determined result of high-budget remains completely opposite. [Proof and cost](static-constraints.md)
