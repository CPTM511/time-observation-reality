# What can a complete set of observations still miss?

**Appendix N1: Theoretical Conditions and Executable Counterexamples**
[Reconstruction and stability proof](reconstruction.md) [Cost and Time](static-constraints.md) [External records](memory-access.md) [Experimental data](ion-bounds.md) [Recompute with adversarial review](reproducibility.md)

An observer can read at each moment, repeat the preparation, or skip any number of moments. Even if one knows all the joint probabilities, it is still possible that two physical models give opposite forecasts for the same experimental result, **0 and 1**. The missing information can have a strict scale limit. The dimensionality listed here is the required state space dimension for a closed quantum description, with the additional spatial directions separated.

## One, what are the observers allowed to do?

There are n ordered positions. All programs share the same initial state, the same inter-state evolution, and a pair of complementary projections at each position $P_{j0},P_{j1}$. Absorb the fixed positive semi-definite evolution into the Heisenberg projection. If there is a mix, environment or trans-exposure switch, put it into the common world of purification. Equivalent branch rank can be much less than the dimension of complete purification.

|Selection|The amplitude operator used in this record|The physical meaning|
|---|---|---|
|0 or 1|$P_{j0}$ or $P_{j1}$|Read the following once according to Lüders rule, and retain the listed results.|
| · | $I$ |Skip directly, without a copy.|
| s | $P_{j0}+iP_{j1}$ |No output for this query.|

Add the two probabilities together. Skip directly, add the two amplitudes. The difference between them is precisely one of the observable disturbances. As per the initial readings, subsequent classical selections may be made, with each fixed record employing a fixed sequence of operations. No arbitrary adjustment of axes or unauthorized use of coherent auxiliary systems may be made outside this menu.

If the general phase $e^{i\phi}$ is used, the single-phase interference is still counted as one position. Phase zero can be skipped for free. The numbers in this paper are based on the number of times phase doors are applied on a single experimental path, not the number of operating parameters or all experiments. After the last phase gate, if no measurements are made, only the amplitude is altered, and the total probability is not changed.

## Two instances where only two early positions are given.

Take two qubits in the initial state $|+\rangle|+\rangle$. Sequentially allow the first and second Z. Thirdly, model A reads $Y_1Y_2$ and model B reads $-Y_1Y_2$. All output labels are fixed across programs. The last instrument may be fixed to the same $Y_1Y_2$, and an $Z_1$ is applied only in the first two positions of position B.

The results from Z are fair. If any one of the items has been read or directly skipped, the average value of Y is zero. Thus, the final readings are fair in both models, and the same holds for each combination of initial readings. Only at one moment the phase is added. Both positions are only added with the phase, and both are the positive eigenstates with the label Y. The measurement result of A is positive, and that of B is negative. Any number of ordinary records cannot replace the two phase control operations.

This is only non-identifiable under the specified operational restrictions. A different external experiment that can directly identify the last device may allow for an earlier distinction. If the example is interpreted as involving two distinct cosmic principles, it has exceeded the scope of proof.

## Three. All possible readings incorporated into a single object.

The signed string x of length j is defined as $v_x=P_{j,x_j}\cdots P_{1,x_1}\psi$, and the columns are arranged as $V_j$. History Gram matrix is $D_j=V_j^\dagger V_j$. Read, jump, and add phase correspond to local column $e_0,e_1,(1,1)^\mathsf T,(1,i)^\mathsf T$. The pole vector u of the operation string is the tensor product of the local columns. The probability of this record is $u^\dagger D_j u$. Projectors can have any rank, and the branch vectors do not need to be normalized.

**Theorem N1.** can be realized in this way if and only if $D_0=[1]$, each of the two terminal symbols of j is zero, and there exists an Hermitian $X_j$ satisfying

$$
D_j^{00}=(D_{j-1}+X_j)/2,\quad
 D_j^{11}=(D_{j-1}-X_j)/2,\qquad
 -D_{j-1}\preceq X_j\preceq D_{j-1}.
 \tag{N1}
$$

The minimal pure state closed dimension is ${\rm rank}\,D_n$.

**Prove it.** is orthogonal and sums to I, therefore both diagonal blocks are Gram matrices, and the sum is from the previous layer. Select the smallest Gram from the last layer. Add each pair of terminal vector elements to form the parent vector, and use cross-correlation to ensure the correctness of the parent layer Gram. Two orthogonal subspaces are formed by these two sub-vectors, and any pair of complementary projections on the remaining space can be used to obtain the sub-vectors from the parent vector. Recursive to the root, the root norm is 1, and the dimension is not expanded throughout. The necessary lower bound is given directly by the column rank. Proof.

The condition is stronger than "the matrix is positive semi-definite." It also specified which parent branches must be consistent when removing the last question in time. It does not require all off-diagonal elements to be zero. If D is known, all records in the experimental series are known. Specific devices, unoccupied extra spatial dimensions, and sensory experiences remain uncertain.

## Four. How much information was lost by the ordinary reading method.

Expand the coordinates of $X_j$ in the Pauli strings composed of $I,X,Y,Z$ over a length j−1, where Y denotes the imaginary anti-symmetric direction between two historical labels. The unnormalized probability difference for the u prefix and the j -th positive or negative result is obtained as $u^\dagger X_j u$.

Four local measurement effects are $(I+Z)/2,(I-Z)/2,I+X,I+Y$. The first four symmetric spatial configurations, the fourth of which is completed by Y. The one-way phase budget is b, and the visible linear coordinate is no more than Y factors of b. Necessity is directly given by the tensor product. The sufficiency is obtained by adding the two diagonal readings to obtain I, subtracting them to obtain Z, and then subtracting I from the latter two readings to obtain X or Y. Classic feedback, selection of output, and mixing programs can only reorganize path probabilities.

Thus, the number of determinable real parameters is determined when there is no low-rank constraint.

$$
R(n,b)=\sum_{j=0}^{n-1}\sum_{\ell=0}^{\min(j,b)}
 {j\choose\ell}3^{j-\ell},\qquad
 R(n,n-1)=\frac{4^n-1}{3}.
$$

The adjacent layers have a strict positive definite adjacent area near $X_j=0$, so these linear dimension parameters are not miscalculated as free. If the convention involves real numbers, all coordinates with an odd number of Y are zero, and only even numbers of $\ell$ are counted, with the total being $\sum_{j=0}^{n-1}(4^j+2^j)/2$. Even if all dynamics can be represented as a real matrix, the product of two Y s may still be omitted. [Integer rank check](results/integer_rank.csv)

Standard reading has $(3^n-1)/2$ visible real parameters. For example, n=10 is only 29,524/349,525. The large number of records does not guarantee the prediction of another operation. Conversely, it is known that low-rank can significantly reduce this gap.

## In the worst case, how many phase positions are required?

In the above finite model, the minimum worst-case phase budget required to recover all D is **Theorem N2.**, provided that the maximum rank of the true history is less than or equal to d.

$$
b_*=\min(n-1,\lfloor\log_2 d\rfloor).
$$

The value is taken as the largest even number not exceeding this value. Even a single compatible explanation satisfies the rank bound. Any higher rank of another explanation, if all readings are consistent within the budget, will be identical to D. Each time the angle is allowed to vary arbitrarily, the number of times each phase position is counted remains unchanged.

**Upward.**: If two histories are different, take the earliest differing $X_j$, and keep the same $D_{j-1}$. By N1, both $X_j$ are only supported on the support of D. For any given nuclear vector, the positive matrix $D\pm X_j$ must vanish on it, and this vanishing is necessary for the quadratic form on the vector. The difference operator is therefore not greater than d.

Take the Y smallest set in the non-zero differential Pauli expansion, with Y position set as S and size h. Use the same real vector to contract each of the remaining positions from left to right. All terms containing Y outside of S are zero, and all terms containing fewer than h copies of Y within S are also zero. Thus remaining $cY^{\otimes h}$. The total energy c is not zero because the actual vector extra volume of tensor product span contains all combinations of $I,X,Z$ only. The rank cannot be increased by contraction, and the minimal rank difference is at least $2^h$. If the visible data are equal, $h>b_*$, contradiction. The situation can only be even, h.

**Down bounds.** takes $k=b_*$ (even numbers adjusted), with k of $|+\rangle$ bits providing k early Z questions, and $\pm Y^{\otimes k}$ is read at the end, with empty positions added at the end if necessary. If zero projection is not allowed, repeatable terminal readings may be used with the same final projection. Each prefix with an ordinary prefix or a phase number less than k is given the same joint probability in both models. Each passing phase $\phi_j$, last expectation

$$
\pm\prod_{j=1}^k\sin\phi_j .
$$

All $\pi/2$ are taken in the opposite definite reading. The initial state plus k times Z has all its leaf vectors linearly independent, and the branch rank is exactly $2^k$. If k is even, both the initial state and the projection can be taken as real. The bottom line of the zero budget is automatically established. Proof. [Worst-case enumeration](results/hidden.csv)

N2 's d is the upper bound of the branch rank. If only the dimension of a physical system is known as p, the rank of the initial state is r, and the system evolves in a closed manner, then $d=pr$ is a safe and sufficient upper bound. The physical dimension for a given physical rank is not proven to be necessary. If the device and environment can retain additional states, p must be expanded. [Experimental equipment limitations](../m-quantum-memory/superconducting-qubits.md) involves this situation.

**Associated with H01, H02, H08, H17.** A high-dimensional structure appears indistinguishable under finite local read-operation and the degree of indistinguishability can be quantified. There is a deducible minimal pure state description, a complete operational probability object, and many possible actual devices. The distinction among the three is precisely the step that must be resolved in moving from "the existence of a unified mathematical representation" to "the existence of a common physical mechanism."
