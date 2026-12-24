# Inferring dynamics from relative entropy

**Technical paper H.1, finite-dimensional, full-rank, and identified disturbance · in review draft.**

A static quantum state can be defined as a family of evolutions. In reverse, how much evolution information does this include, if only the values are given, each time making the state more distinguishable? This work provides a complete classification of a single system, a finite reconstruction of two systems, and an upper and lower bound on the worst-case error. The next section connects the information response to an average energy change that is independently measurable. The conclusion is a conditional mathematical result, without assigning origin to physical time or consciousness.

## 1 The physical assumptions contained in the problem

Dimension $d$ is known, state $\rho>0$, $\operatorname{tr}\rho=1$, using natural logarithm. Definitions

$$
K_\rho=-\log\rho,\qquad \alpha^\rho_s(A)=e^{is K_\rho} A e^{-isK_\rho},\quad s\in\mathbb R.
\tag{1}
$$

Call it a model for the status definition. Parameter symbols are taken according to the Heisenberg convention. $s=-t$ in the literature that defines the array using $\rho^{it}A\rho^{-it}$. Evolution leaves $K$ unchanged by a scalar. In the full matrix algebra, if the evolution of the scale of both communities is the same for all $A,s$, the difference between the orientation and the generation of the moor and all matrix commute, can only be scalar. Normalization determines $\rho$. Thus, the state is equivalent to the evolution of the modulated field with a definite direction and scale parameters.

If $\rho=e^{-\beta H}/Z$ is known and the actual generator of the system is $H/\hbar$, then $t=\hbar\beta s$ and $t$ are measured in seconds. Only by arbitrarily defining an $H$ through $\rho$ can the equation become a definition, thereby losing its physical verification value. To verify this relationship, additional data must be used to measure the actual $H$ or real-time evolution. And $\rho$ is stationary in the context of the equation (1). Which operators have been evolved, how the perturbation is prepared, and how the clock is read are all to be clarified.

The observation table is numbered by the known unitary matrix $U$, with each cell containing a scalar.

$$
R_\rho(U)=D(U\rho U^\dagger\Vert\rho)
=\operatorname{tr}K_\rho(U\rho U^\dagger-\rho).
\tag{2}
$$

The equation is derived directly from the unitary conjugate of entropy. Remove the label and retain only the numerical values in the histogram, and the conjugate basis will be lost immediately. Allow global control over the system, rather than control only at a few locations. Quantum relative entropy can be interpreted via an asymmetric hypothesis test under independent replication, as stated in [Hayashi and Stein theorem analysis](https://arxiv.org/abs/quant-ph/0208020). **A single numerical value is not a single reading.**. Direct estimation, through tomographic calculations, and the energy changes under thermally calibrated conditions all have different costs and required prior knowledge. The estimated reference state is given in [Hayashi](https://arxiv.org/abs/2406.17299), and the quantum algorithm with two-state unknowns has additional access conditions, as stated in [Lu and Fang](https://arxiv.org/abs/2501.07292). The following counts refer to the number of entries in the table.

## 2 what would a single system hide?

Take Hermitian matrix $X$, command

$$
\begin{aligned}
g_\rho(X)&=\tfrac12\left.\partial_t^2 R_\rho(e^{itX})\right|_{t=0}
=\operatorname{tr}\rho(XK_\rho X-K_\rho X^2),\\
J(u,v)&=(u-v)\log(u/v),\\
g_\rho(X)&=\sum_{i<j}J(p_i,p_j)\|P_i X P_j\|_{\rm HS}^2.
\end{aligned}\tag{3}
$$

$\rho=\sum_i p_i P_i$, $p_i$ are distinct vectors of probability, and $p_i$ may have multiple degenerate states. From the second-order expansion and the cyclicity of the trace. It is a quadratic form on the unitary orbits, normalized according to equation (3). See [covariance and Fisher information for Petz](https://doi.org/10.1088/0305-4470/35/4/305) for details on quantum information geometry.

**The data can be reconstructed to a limited extent.** is known values of the $d^2$ elements and the sum of each pair of basis elements, leading to a complete quadratic form in $d^2(d^2+1)/2$ directions. No numerical differentiation is required. For any projection $P$

$$
h_\rho(P):=R_\rho(I-2P)=4g_\rho(P).
\tag{4}
$$

Decompose $X$ into a linear combination of orthogonal projections, and since the sum of any two such projections is still a projection, it can be further expressed in terms of polarization for $g_\rho(X)$. This access involves only reflection. Any reflection can be given by a projection. Thus, the complete quadratic form and the complete reflection table are equivalent under exact data.

**Theorem H1: Single classification.** set $m$ is a different number of $p_i$ s. The following candidate numbers are evaluated based on the matrix itself, with the label fixed.

| $m$ |All second-order responses or reflections are known.|All directed unitary responses are known.|The degrees of freedom left by the data.|
|---|---|---|---|
| 1 |Only|Only|Only gradual evolution|
| 2 |Exactly two solutions.|Exactly two solutions.|Opposite directions, the velocity can be different.|
| 3 |One or two solutions may occur, both of which are possible.|Only|The difference between the third cycle and its inverse can be used to determine the result.|
|At least 4|Only|Only|Finite reflection is sufficient.|

The null space of **Prove the first step, determining the subspace.** (3) is the whole Hermitian matrix with $\rho$ commute. The block full matrix algebra obtained by taking the linearly independent elements, with the central minimal non-zero projection exactly being each $P_i$. Therefore, the candidates share the same set of unlabelled projections and corresponding ranks. If only one projection is performed, normalization is given as $I/d$. Take one unit vector from each of the two different blocks, and set the matrix (3) in the form of an Hermitian matrix with exchange of the two vectors and zero elsewhere. This yields each labeled $J_{ij}$.

**Step two, determine all solutions by calculating the probabilities for both cases.** with projective $P$ and $I-P$ with $r,s$ and $d=r+s$ with two probabilities

$$
a=(1+s\delta)/d,\qquad b=(1-r\delta)/d,\qquad
-\tfrac1s<\delta<\tfrac1r .
$$

The given positive $J=\delta\log[(1+s\delta)/(1-r\delta)]$ is solved on both sides of the zero. The logarithm is strictly increasing, has the same sign as $\delta$, and the product increases from zero to infinity as it moves away from the origin. The complete unitary response is exactly given by

$$
R_\rho(U)=J\,\|P U(I-P)\|_{\rm HS}^2 .
\tag{5}
$$

Substitute $\rho=bI+\delta P$ and $K=cI-\log(a/b)P$. Two candidate generators, when deprived of the scalar, become inversely proportional. The magnitude, order, or direction of a unitary perturbation cannot be distinguished by the same (2). Each experiment retains only the final response relative to the original state; if intermediate measurements are provided, the observation convention has changed.

**Third step, at least three probabilities of rigidity.** represents each value as a plane point $z_i=(p_i,\log p_i)$, and $Q(x,y)=xy$ is a quadratic form. The known number is $Q(z_i-z_j)$. Three points are based on two differences vector from a logarithmic cavity and not a comline. The doubly linear Gram matrix of the polarization recovery group is uniquely determined by the non-degenerate bilinear form. Between any two solutions, there must be a affine transformation that preserves $Q$. The linear part remains in alignment with the two zero axes, and thus can only be of the following two types, $\lambda\ne0$.

1. **Maintain the axis.** $p'=\lambda p+b,\ \log p'=\lambda^{-1}\log p+c$. The derivative of function $F(p)=\log(\lambda p+b)-\lambda^{-1}\log p-c$ in the positive definite interval satisfies $\lambda(\lambda-1)p-b=0$. Three distinct zero points require at least two derivative zero points, leaving only the identity transformation.
2. **Interchange the axes.** $p'=\lambda\log p+b,\ \log p'=\lambda^{-1}p+c$. The derivative of the difference function has zeros at $\lambda^2=p(\lambda\log p+b)$. The second-order derivative on the right is $\lambda/p$, therefore at most two critical points. When $\lambda>0$ is satisfied, the function on the right is strictly increasing in the positive definite interval and has at most one maximum. So this is not possible at four and only $\lambda<0$ at three. Any composite transformation of two successive axial swaps preserves the axis, hence at most one additional candidate remains.

Trivalent ambiguity can occur. Let $1<b<4$ satisfy $J(1,b)=J(b,4)$, and the left side strictly increases while the right side strictly decreases, hence unique. Divide $(1,b,4)$ and $(4,b,1)$ by $5+b$ as diagonal elements, and all eigenvalues are the same, even the same spectrum. If the rank of each of the three subspaces is changed to $(1,1,2)$, and the original three-valued quantity is divided by $9+b$. The only possible other direction is reversed, and the trace is $(6+b)/(9+b)<1$, therefore there is only one solution.

**Step four, break the three-point ambiguity in the direction.** takes three vectors in the direction of $1\to2\to3\to1$ in a cyclic manner, and the rest remain unchanged. (2) gives the equation.

$$
R(U)-R(U^\dagger)
=-\det
\begin{pmatrix}
1&p_1&\log p_1\\
1&p_2&\log p_2\\
1&p_3&\log p_3
\end{pmatrix}.
\tag{6}
$$

Strict concavity ensures non-zero. The determinant of the affine transformation of the axis is $-1$, which inverts the quantity. Therefore, the two candidates are distinguishable. The theory is clear.

### 2.1 does not depend on numerical optimization methods.

The farthest pair must be the smallest and largest probability. The rotation assumes that one end is the smallest value and the other point is sorted by the $J$ at that end. Take three points, $a<b<c$, and write $u=b-a,v=c-b,P=\log(b/a),Q=\log(c/b)$. Note $A=J(a,b),B=J(b,c),S=J(a,c)-A-B$. then

$$
A=uP,\qquad B=vQ,\qquad S=uQ+vP.
$$

The maximum root of equation $x^2-Sx+AB=0$ is $vP$, and the minimum root is $uQ$, which is guaranteed by $P/u>Q/v$. The roots are divided by $A$ to obtain $r_0=v/u,s_0=Q/P$. Then solve

$$
r_0=\frac{e^{s_0P}-1}{1-e^{-P}},\quad
a=\frac{A}{P(e^P-1)},\quad b=ae^P,\quad c=be^{s_0P}.
\tag{7}
$$

The right-hand side of the first equation is the product of two strictly increasing positive functions, $(e^{s_0P}-1)/P$ and $P/(1-e^{-P})$, from $s_0$ to infinity. Due to $r_0>s_0$, there is exactly one solution. Other points are determined in a monotonic reverse order, and all paired values and normalized values with rank are verified. If two intervals are closely spaced, the floating-point algorithm becomes ill-conditioned. The error bound provided in Section 4 is applicable only to the complete double table and cannot be applied to the single algorithm.

### 2.2: Is the entropy value sufficient?

If $r>s$, positive root $z$ and negative root $-w$ meet $0<z<w$. $zL_+(z)=wL_-(w)$ because $L_+(z)=\log[(1+sz)/(1-rz)]$ is greater than $L_-(z)=\log[(1+rz)/(1-sz)]$. Purity $1/d+rs\delta^2/d$, sufficient to distinguish. Entropy is sufficient. Let $\phi(t)=zL_+(zt)-wL_-(wt)$ and $t=0,1$ be zero. derivative symbol by

$$
z^2-w^2+(r-s)zw(z+w)t
$$

Decision, therefore, $\phi$ is strictly negative internally. An entropy loss $\log d-S(\rho)$ to $\delta$ derivative is $rs\log(a/b)/d$. The integral gives a higher entropy for the positive root. If $r<s$ is exchanged with the other block.

**At the rank, even if all true sub-system density matrices and complete spectra are given, it may still be insufficient.** takes $N\ge2$, $d=2^N$, and $Z=Z_1\otimes\cdots\otimes Z_N$ as the product of all Pauli $Z$ 's, and $0<a<1$ is omitted.

$$
\rho_\pm=(I\pm a Z)/d,\qquad
K_\pm=cI\mp\operatorname{atanh}(a)Z .
\tag{8}
$$

Any true subsystem trace is maximally mixed, and both two-state systems are classical mixtures under the product basis. (5) ensures all single-response agreements are consistent. Take a probe that opposes the initial derivative in the direction of $Z$. Read the global parity expectation sign directly to break the ambiguity. The difficulty can occur in a separable state and cannot be used to demonstrate that consciousness or entanglement are necessary conditions.

## 3 eliminates ambiguity using two systems.

Limit the input to independently prepared $\rho\otimes\tau$. There may be different dimensions on each side. Defines $C_{\rho,\tau}(P,Q)=R_{\rho\otimes\tau}(I-2P\otimes Q)$. This door applies a negative sign only to components that simultaneously fall into two specified subspaces and cannot be treated as independent operations on either side.

For any projection, **Theorem H2: Reflection reconstruction.**, $p=\operatorname{tr}\rho P$, and $q=\operatorname{tr}\tau Q$ are written.

$$
\begin{aligned}
C_{\rho,\tau}(P,Q)&=p\,h_\tau(Q)+q\,h_\rho(P),\\
p&=\frac12+\frac{C_{\rho,\tau}(P,Q)-C_{\rho,\tau}(I-P,Q)}{2C_{\rho,\tau}(I,Q)}
\quad \text{if } h_\tau(Q)>0 .
\end{aligned}
\tag{9}
$$

**Prove it.** $K_{\rho\otimes\tau}=K_\rho\otimes I+I\otimes K_\tau$. Substitution of (3) leads to a more general identity.

$$
g_{\rho\otimes\tau}(A\otimes B)=
g_\rho(A)\operatorname{tr}\tau B^2+
\operatorname{tr}\rho A^2\,g_\tau(B).
$$

The projection formula for (4) is derived in the first line. The reflection of $P$ and $I-P$ differs only by a sign, hence the response is the same. Subtracting the two, $h_\rho(P)$ is eliminated, and the denominator $C(I,Q)=h_\tau(Q)$. Proof.

Take $\tau=\rho$, without an external non-trivial known reference state. $d^2$ ray $C(I,Q)$ of the base vector $e_i$, $(e_i+e_j)/\sqrt2$, $(e_i+i e_j)/\sqrt2$ ($i<j$) are projected. Zero only commutes with each projection of the Hermitian space $\rho$, and this can only be $I/d$. Otherwise, fix one non-zero $Q$, and solve for (9) in the same group of $P$, restoring all the diagonal and off-diagonal real and imaginary parts. At most $3d^2$ specified response values. If the direction only requires the measurement of a local probability, $P$ can be restricted to that local region, but (2) still refers to the response of the complete system.

This explains the role of independence. If two operations are allowed only for their respective unitary operation, the formula (2) is permanently reserved for the square volume, the formula (5) is ambiguous. Add any arbitrary maximum mixture to the system, even in the enlarged space, the equation (5) remains valid, and the pairwise ambiguity persists. The independent reference frame without maximal mixing leads to a non-zero denominator in the expression (9).

## 4 What is the maximum possible error, given the exact and reversible process?

Define the trace distance between two states, $D_*=\tfrac12\|\rho-\sigma\|_1$, and the maximum difference in response tables for **Double**, and the maximum single-reflection response.

$$
\eta=\sup_U|R_{\rho\otimes\rho}(U)-R_{\sigma\otimes\sigma}(U)|,\qquad
M=\max_{\omega\in\{\rho,\sigma\},\,Q} h_\omega(Q).
$$

Set $\operatorname{diam}(X)$ to represent the difference between Hermitian matrix and the smallest eigenvalue, $\Gamma=\operatorname{diam}(K_\rho-K_\sigma)$. It is the norm of the difference of the derivative of the initial model evolution as a functional operator. The upper bound is obtained by subtracting the eigenvalues, and the lower bound is achieved by the transition operator or exchange operator between the extreme eigenvectors.

**Theorem H3: Stability of the state and generators.** Yes

$$
M D_*\le \tfrac32\eta,\qquad D_*^3\le\tfrac32\eta,
\qquad
\boxed{\ \Gamma(1-e^{-\Gamma/2})^2\le5d^2\eta\ } .
\tag{10}
$$

The first two conditions require that $\eta$ be taken as the upper limit of the projection of (9) onto the difference. The final one uses a response of twice $U\otimes I$. When $d$ is fixed, there is no uniform lower bound for the minimal eigenvalue of $\rho,\sigma$. For small $d^2\eta$, the last term provides $\Gamma=O((d^2\eta)^{1/3})$. Section 5 proves that the dimensionality of the power law and the interval of small errors is not consistent with improvement, and the constant remains unproven as optimal.

**Prove it.** The reference projection to achieve $M$ $Q$ the extraction (9) the complementarity of the first line. The two sets of tables have a maximum $2\eta$ variance, the $h(Q)$ difference in denominators is at most $\eta$ and $2M|\operatorname{tr}P(\rho-\sigma)|\le3\eta$ for $|2p-1|\le1$. Let $P$ be the positive spectral projection of $\rho-\sigma$.

For any state $\omega$ in the eigenbasis, the reverse permutation achieves the maximum response. This is a reordering difference between the approximate and the large negative logarithm paired, inverse to reflect itself. The mean response of all permutations is $D(\omega\Vert I/d)+D(I/d\Vert\omega)$. Each quantity is at least $2D_*(\omega,I/d)^2$. Only classic cases are used here to combine probabilities by positive and negative deviations, using logarithmics and dichotoms relative entropy to the second order of the first parameter derivative $1/[x(1-x)]\ge4$. triangle inequality gives at least one distance of $I/d$ in two states not less than $D_*/2$, so $M\ge D_*^2$. The spectrum reordering with maximum relative entropy can be referred to as [Zhang and Fei](https://arxiv.org/abs/1305.1472).

Let $k$ be the spectrum diameter of two $K$ s, and let it come from $\rho$. $k=0$ conclusion is evident. $\rho$ units with maximum and minimum probability vector $u,v$, command

$$
a=\rho_{uu}-\rho_{vv}\ge (1-e^{-k})/d,\qquad
b=\sigma_{uu}-\sigma_{vv}.
$$

Exchange $u,v$ with $M\ge ak$ and $|a-b|\le2D_*$. For any orthogonal unit vector $x,y$, write $\Delta_{xy}K=K_{xx}-K_{yy}$. Consider the unitary operation that sends $u,v$ to $x,y$, performed independently in the input basis containing $u,v$, and averaged over all possible outcomes, resulting in the cancellation of the off-diagonal elements of the two inputs. Similarly, the operation of averaging and adjusting $x,y$ is performed in the same manner, with the rest remaining unchanged. The initial terms of each state are canceled out by subtracting the average responses. The difference between each item in the two tables is at most $\eta$.

$$
|a\Delta_{xy}K_\rho-b\Delta_{xy}K_\sigma|\le 2\eta .
$$

Select $x,y$ to $K_\rho-K_\sigma$ to two extremes vector to be selected
$a\Gamma\le2\eta+2D_*k\le2\eta+3\eta/a$. Because $a\le1$, $\Gamma\le5\eta/a^2$. The lower bounds of $\Gamma\le 2k$ and $a$ are established as shown. Finally, by interpolation integration, any bounded probe satisfies.

$$
\|\alpha^\rho_s(A)-\alpha^\sigma_s(A)\|
\le\min(2,|s|\Gamma)\|A\| .
\tag{11}
$$

The evolution of the same label operator is compared in the two sets of intrinsic parameters, without considering different laboratories in seconds.

**Use the following three types of errors when applying.** Assuming that the error in each table item is not more than $\epsilon$, only two models that can be prepared simultaneously for the full table are $\eta\le2\epsilon$. A finite number of selected rays ensures the direct use of the probability precision for equation (9). If the three terms each have an error of at most $\epsilon$ and the true denominator contains $h>\epsilon$, then the single probability error is at most $3\epsilon/[2(h-\epsilon)]$. This is an algebraic error bound. The conversion to a sampling model requiring numerical readings for confidence intervals is necessary. If any independent reference $\tau$ and $h_\tau(Q)>0$ are fixed, and the denominator is completely identical when comparing two $C_{\rho,\tau}$ tables, then directly $D_*\le\sup|\Delta C|/h_\tau(Q)$ follows, and the system is linearly stable.

## 5: What was the extent of the worst case?

**Theorem H4: Optimal Discriminatory Amplitude of Binary Ambiguity.** adopts the method (5), let $r\le s$, $x=r/d,\ y=s/d,\ T=P-xI$, and two candidate variables.

$$
\rho=I/d+zT,\qquad \sigma=I/d-wT,\qquad z,w>0 .
$$

Write $K_\rho=cI-LT,\ K_\sigma=c'I+L'T$, where $L,L'>0$ and $J=zL=wL'$. then

$$
\begin{aligned}
D_*&=ry(z+w),\quad M=rJ,\quad \Gamma=L+L',\\
\eta&=M D_*\min(2,s/r).
\end{aligned}
\tag{12}
$$

The maximum single **Prove it.** value is reached by $r$ vector and is replaced by another block. Double substituting (2) spread, first order status is offset by $zL=wL'$ with the remaining difference

$$
-J(z+w)\operatorname{tr}[(P\otimes I+I\otimes P)\,U(T\otimes T)U^\dagger] .
$$

The initial term is zero, denoted by $\operatorname{tr}T=0$. The eigenvalue $2,1,0$ weights of the previous matrix are $r^2,2rs,s^2$. The eigenvalues of the subsequent matrix are given by $y^2,x^2,-xy$ with multiplicity $r^2,s^2,2rs$. The unitary matrix elements between two basis states are taken modulo the square of the double random matrix, and the two endpoints of the rearranged pair are reached by permutation. The value is divided by $r^2$ and is at most $\min(2y,y^2/x)$ and at least $x-2y$. The maximum is not less than the absolute value of the minimum.

1. When the rank is equal, use the formula **State power.**, (8), $D_*=a$, $\eta=2a^2\operatorname{atanh}a\sim2a^3$. Even if all possible composite unitary operations are considered, the cube root of equation (10) cannot be replaced by a higher power in the worst case.
2. **Evolutionary dimensional cost.** command $r=1,\ d\ge3,\ z=t/d$. When $t\to0$ occurs, $w\sim t/d,\ L,L'\sim t$ follows, therefore $\Gamma\sim2t$ and $\eta\sim4(1-1/d)t^3/d^2$. These expansions are consistent with $d\ge3$, since $L=\log(1+yt)-\log(1-xt)=t+O(t^2)$, and similarly for the other branch. Fix $t$ to a small value while increasing $d$, keeping $\Gamma$ non-zero and allowing $\eta$ to be arbitrarily small. The worst operator comparison allows direct coupling of the probe to the rare energy level, indicating that ordinary equilibrium measurements are not subject to the same degree of influence.
3. **Bias-compensated reference.** equation (8) with known $\tau=(I+bZ_{\rm a})/2$, $0\le b<1$. Mark $A=\operatorname{atanh}a,\ B=\operatorname{atanh}b$, the maximum response difference in all joint unitary is $2(Ab+aB)$. The proof involves separately representing the ontology and reference as $u,v=\pm1$, and outputting $u',v'$. Four subspaces are of equal rank, so the optimal value is achieved at four label permutations. The difference is $-2[Ab\,\mathbb E(vu')+aB\,\mathbb E(uv')+abB\,\mathbb E(uvv')]$, and the expected value is taken uniformly from four input labels. Any equilibrium output symbol may only be $\pm u,\pm v,\pm uv$, and the sum of the absolute values of the latter two is at most $aB$. Exchanging the two labels to reach the upper bound. Thus, the fixed bias is increased by a cubic order to a linear scale at $a$ hours. This indicates that resource differences arise from independent referents that are controllable.

### 5.1 A scale check

As above, the value of $t=0.2$ is given by the formula (12) and the high-precision monotonic inversion. A small dimension is checked by a linear distribution solver with a separate (12) mode. Dimension refers to the dimension of a Hilbert space.

| $d$ |The spectrum diameter of the generator difference $\Gamma$|The maximum relative entropy difference for two copies of a unitary operator $\eta$|
|---:|---:|---:|
| 3 | 0.394805 | $2.264\times10^{-3}$ |
| 100 | 0.383266 | $2.764\times10^{-6}$ |
| 1,000 | 0.382964 | $2.782\times10^{-8}$ |
| 10,000 | 0.382934 | $2.784\times10^{-10}$ |
| 1,000,000 | 0.382931 | $2.784\times10^{-14}$ |

The last line only involves two different closed-form expressions, without the need to construct a million-dimensional matrix. Sources are given in [Table of numbers](results/rare.csv) and [Optimization correspondence](results/assignment.csv).

## 6 What does this hypothesis imply?

Mutual information, observable response, and internal evolution are subject to a clear reversible condition. This relationship is strong under global ideal control in fixed dimensions, and weakens in cases of few local readings, unknown preparation correlations, and high-dimensional scenarios. (8) indicates that even with the sharing of all local records and the complete cost of single-instance differentiation, the evolutionary direction may still be given opposing answers. (9) indicates the information that needs to be supplemented. (10)–(12) explains what this supplement implies for finite precision.

This derivation only employs existing quantum mechanics and linear algebra. It does not require subjective experience, provides no evidence for extra spatial dimensions, and does not convert the balance of states into memory and the thermodynamic arrow of time. To argue that a specific physical system uses this evolution as a clock, one must compare independent dynamical systems, while specifying the temperature, permissible observation algebras, and error bounds.

[Mean value reading and independence test](energy-calibration.md) · [Algorithm, Evidence, and Boundary](replication.md)
