# Simultaneous limits under smooth perturbations

Appendix J8 · E2 E4 · 2026, 12 Month 23

[Appendix A](../a-geometry/microscopic-proof.md) leaves a question open. The real energy approaches zero as the width and region grow together. The scaled operator error tends to zero, but this does not necessarily control the ratio after dividing by energy. The following condition is sufficient to cover [First-round preliminary smooth pulse selection](../a-geometry/numerical-plan.md). By contrast, preparation has always been only two cells adjacent to each other, leaving a non-zero deviation of about 5.57% in the regional centre.

## Theorem and Units

Take a half-filled infinite free fermion chain. Three-Dial Matrix with $A=T/N$, key $t_j=j(1-j/N)$. Use [J5](spectrum.md), C, h, and $Y=2A/N$ as specified. $\phi$ is a continuous derivative Lipschitz function on $[0,1]$, take

$$
U_{jj}=\exp[i\phi((j+1/2)/N)],\qquad D_N=\operatorname{tr}h(UCU^\dagger-C).
$$

U is the single-particle phase, and $D_N$ is equal to the corresponding many-body relative entropy. then

$$
\boxed{D_N=\sum_{j=1}^{N-1}t_j|U_{jj}-U_{j-1,j-1}|^2+o(1)
 \longrightarrow \int_0^1 u(1-u)|\phi'(u)|^2\,du.}
 \tag{J11}
$$

The coefficient of $\theta^2$ after substituting $\phi$ with $\theta\phi$ remains the same, and the square of the difference between the sum and the real function values is maintained. The non-constant limit is positive and can be taken as a ratio. If the right-hand side is interpreted as the integration of all energy input on the infinite chain, with phases taken as tight support within the internal region to exclude the independent energy of the external bonds. The theorem itself only concerns the state in the region.

The sum is exactly equal to the result obtained by substituting h with $-\pi A$, and this is directly verifiable by $C_{j,j+1}=1/\pi$. The last step is Riemann and. The control of error is performed in a manner that is linearized, particularly in regions outside the Fermi surface. The precise relationship concerning the semi-infinite line is discussed in [Eisler 's study of half-infinite non-relativistic Fermions](https://arxiv.org/abs/2410.16433). Control of low spectra in a column of growth within a finite interval and the entire high spectra.

## First step: Quantitative comparison in the transition zone.

Command $A v=\lambda v$, with the first coordinates $v_0=1$, and $Cv=P_N(\lambda)v$. We pre-licensed the presence of a fixed $c,\gamma>0$, consistent with all $|\lambda|\le c\ln N$ eigenvalue

$$
\ln\frac{P_N(\lambda)}{1-P_N(\lambda)}
       =\pi\lambda+O(N^{-\gamma}).\tag{J12}
$$

Extend the same recurrence relation to the positive semiaxis, replace the variable with j, resulting in the vector $v^\infty(\lambda)$. Its generating function satisfies

$$
(1+z^2)V'(z)+zV(z)=\lambda V(z),\qquad
 V(z)=\sum_{j\ge0}v^\infty_j z^j=\frac{\exp(\lambda\arctan z)}{\sqrt{1+z^2}} .
$$

To use it when approaching the unit circle, one must first control the recursive process along the lattice points.

**Recursive stability.** takes $1\le j\le (N-1)/2$ in finite systems and any $j\ge1$ in infinite systems. Use $t_j=j(1-j/N)$ or j. Yes $Y_j=\sqrt{t_j}(v_j,v_{j-1})^\top$,

$$
Y_{j+1}=B_jY_j,\qquad
 B_j=\begin{pmatrix} a_j&-1/b_j\\b_j&0\end{pmatrix},
 \quad a_j=\lambda/\sqrt{t_jt_{j+1}},\quad b_j=\sqrt{t_{j+1}/t_j}.
$$

Here $1\le b_j\le\sqrt2,\ |a_j|\le 2|\lambda|/j$ (the last two keys are equal when the odd number N is in the middle). At time $j\le J_0=\lceil 8(1+|\lambda|)\rceil$, the norm of any matrix product is at most $e^{C(1+|\lambda|)}$. It can be written as $\prod_{j=1}^{J_0} C'(1+J_0/j)=(C')^{J_0}\binom{2J_0}{J_0}$.

$j>J_0$

$$
H_j=\begin{pmatrix}b_j&-a_j/2\\-a_j/2&1/b_j\end{pmatrix},\qquad B_j^\top H_j B_j=H_j .
$$

H is positive definite and bounded, $b_j$ is decreasing, $|a_j|$ is decreasing, therefore $\sum\|H_{j+1}-H_j\|\le C$. At each step, the square norm factor is changed to at most $1+C\|H_{j+1}-H_j\|$, and the product remains bounded. From $v_1=\lambda/t_1$, we obtain

$$
|v_j|+|v_j^\infty|\le e^{C(1+|\lambda|)}(j+1)^{-1/2}
$$

The public half-zone was established. The boundary of the infinite system holds on the entire half-axis. Finite vectors satisfy $|v_j|=|v_{N-1-j}|$.

For $j\le M=\lfloor N^{1/3}\rfloor$, direct comparison of adjacent key ratios and multipliers, $|b_j-b_j^\infty|\le C/N,\ |a_j-a_j^\infty|\le C|\lambda|/N$. The difference between the two initial vectors is at most $C(1+|\lambda|)/N$. Replace each term of the matrix product with any given interval, and compare $t_j^{-1/2}$.

$$
|v_j-v_j^\infty|\le e^{C'(1+|\lambda|)}\frac{\sqrt{j+1}}{N}.
$$

**From the initial coordinate, the probability.** has $P_N(\lambda)=1/2+\sum_{j=1}^{N-1}\sin(\pi j/2)v_j/(\pi j)$. The error of the former M replacement is not more than $e^{C'(1+|\lambda|)}O(\sqrt M/N)$. The tails of both sides are at most $e^{C'(1+|\lambda|)}O(M^{-1/2})$, where the latter half is summed by reflection and only $1/j\le2/N$ is used. Infinite and sum

$$
\begin{aligned}
 P_\infty(\lambda)
 &=\tfrac12+\frac1\pi\int_0^1\frac{\operatorname{Im} V(it)}t\,dt
 =\tfrac12+\frac1\pi\int_0^\infty\frac{\sin(\lambda x)}{\sinh x}\,dx\\
 &=\tfrac12+\tfrac12\tanh(\pi\lambda/2)=(1+e^{-\pi\lambda})^{-1}.
 \end{aligned}
$$

The absolute convergence of the step-by-step integration is derived from the upper bound $j^{-3/2}$ in the first step, and the second step is governed by $t=\tanh x$. The final form can express $1/\sinh x$ as an odd exponential series, and the integral of $2\sum_{j\ge0}\lambda/((2j+1)^2+\lambda^2)$ is the logarithmic derivative of $\cosh(\pi\lambda/2)=\prod_{j\ge0}(1+\lambda^2/(2j+1)^2)$. Due to $\min(P_\infty,1-P_\infty)\ge e^{-\pi|\lambda|}/2$, take $c>0$ such that $c(C'+\pi)<1/6$, and, if necessary, reduce it to convert the probability error of $e^{C'(1+|\lambda|)}O(N^{-1/6})$ into the form of J12.

## Step two: saturation and saturation

The following two upper bounds are required. Note $r_N=c\ln N$, c taken from the first step. The following constants may be different.

$$
\#\{|\lambda|\le L\}\le C(1+L)\ln(2N),\qquad
 \min(P_N(\lambda),1-P_N(\lambda))\le e^{-\alpha|\lambda|}
 \quad(|\lambda|\ge r_N/2)
 \tag{J13}
$$

The second equation requires that N be sufficiently large and that $\alpha>0$ be fixed, and that the negative term involving $\lambda$ is $1-P_N$.

**Count.** and $1,2,4,8,\ldots$ are divided into binary blocks at the midpoint, with $\min(j+1,N-j)\in[2^k,2^{k+1})$ used for the division at the midpoint, and the left and right halves are formed accordingly. The rank of the matrix required to disconnect different blocks is $O(\ln N)$. The count in a closed interval is increased by at most a factor of two compared to the rank. Each segment of length $\ell\le2^k$ has key-value pairs within the range $c_12^k$ and $c_22^k$ and is monotonic. Blocks can be written as $2^k D H D$, H is a matrix with a length $\ell$, zero-diagonal, 1 -neighbour, and D is a face-to-face. Take the first term as 1, and sequentially compute $d_jd_{j+1}=t/2^k$. Each $\ln d_j$ is the alternating partial sum of a bounded, monotonically increasing sequence, hence D and its inverse are bounded. By the principle of extremal values, the singular values within the block are not less than H multiplied by $c_3 2^k$. The eigenvalues of H are $2\cos(l\pi/(\ell+1))$. The number of elements with absolute value at most $C L/2^k$ is at most $C'(1+\ell L/2^k)$. Adding in blocks gives the first equation.

**The region beyond the transition zone.** is at least J6 and $f(B)\ge\pi B/2$ ($B\ge0$) when $\lambda\ge C_0\ln N$, and $\pi\lambda/2$ can be taken as sufficiently large $C_0$. The remaining interval can be proven by the monotonicity of eigenvalues pairs, see [Appendix A2 First step](../a-geometry/microscopic-proof.md). To use it, ensure that there is an eigenvalue in the specified segment.

Order $J=\lfloor\sqrt N\rfloor$, take any non-flip wrap $\chi$ to hold tight on $(-1/10,1/10)$. Unitized test vector $e^{iqj}\chi((j-J)/J)$, take $2J\cos q=r_N/4$. Due to the support of $t_j/J=1+O(1/10)+O(J/N)$, more precisely $|t_j/J-1|\le1/10+O(1/J)$, when comparing A and $r_N/4$, the amplitude of the envelope term $2t_j\cos q-r_N/4$ is at most $r_N/40+o(1)$. The adjacent key difference bounded, with a normalization parameter $O(1/J)$ times the key $O(J)$ and bounded for a package finite difference. Thus, the residual norm is at most $r_N/40+O(1)<r_N/8$. The Spectral Theorem gives $\lambda_*\in[r_N/8,3r_N/8]$. By J12 and the monotonicity of $r_N/2\le\lambda\le C_0\ln N$, the logarithm of the odds is at least $\pi r_N/8-o(1)$, which is greater than some normal number multiplied by $\lambda$. The negative side is determined by the interlocking symmetry. Proof.

## Step three. phase only mixes limited intensity on the spectrum.

In the eigenbasis of A, denoted by $p_i=P_N(\lambda_i)$.
$e_i=-\ln[p_i/(1-p_i)]+\pi\lambda_i$. relative entropy as

$$
\sum_i e_i d_i,\qquad d_i=\sum_j |U_{ij}|^2(p_j-p_i).
 \tag{J14}
$$

For the second order of the weak disturbance, replace the U here with a real diagonal phase function $\phi$ in the matrix at the A base, which is available either by $e^{i\theta\phi}$ or by looking only at the first order of off-diagonal element.

Let B represent any of the above matrices. The operator norm is bounded.

$$
\|[A,[A,B]]\|\le K,\qquad
 \sum_j |\lambda_i-\lambda_j|^4 |B_{ij}|^2\le K^2 .
$$

To verify the first equation, return to the lattice basis. diagonal element for
$2t_i^2(B_i-B_{i-1})+2t_{i+1}^2(B_i-B_{i+1})$, the binary distance is $t_{i+1}t_{i+2}(B_i-2B_{i+1}+B_{i+2})$, and there is its transpose. Second difference is $O(N^{-2})$, first difference is $O(N^{-1})$, adjacent key squared difference is $O(N)$, missing endpoint keys are set to zero, and the remaining single-key bounds are bounded. Every row is absolutely convergent and bounded. The second expression bounds the squared norm of one row of the double commutator.

When $|\lambda_i|\le r_N$ is used with J12 and $\sum |e_i d_i|=O(N^{-\gamma}\ln^2 N)$ as the counting boundary. If $|\lambda_i-\lambda_j|\le|\lambda_i|/2$ is external and has the same sign and is saturated, use J13. The remaining items are in double commutator bounds. So...

$$
|d_i|\le C(e^{-\alpha|\lambda_i|/2}+|\lambda_i|^{-4}) .
$$

J6 and $f(t)-\pi t/2=O(|t|^3)$ hold on $[-1,1]$.

$$
|e_i|\le C(\ln N+|\lambda_i|^3/N^2).
$$

Group the external data according to $L<|\lambda_i|\le2L,\ L=2^k r_N$. Index ends zero by J13 summation. At most.

$$
C\sum_{k:\,L<N} L\ln N\left(\ln N+\frac{L^3}{N^2}\right)L^{-4}
 =O((\ln N)^2/r_N^3)+O((\ln N)^2/N^2)=o(1).
$$

This provides control over the total, without depending on the cancellation of positive and negative terms. J11 is proved. The logarithmic upper bound obtained here is conservative and does not incorporate the faster speeds into the theorem.

## Impact of the first round results

When $\phi(u)$ is a constant multiple of $[1-((u-u_0)/w)^2]_+^m$, with the internal support fixed, and the integer $m\ge2$ is satisfied as stated. In the first round of the main group and backup group, the interval with a width one-eighth of the original window is scaled to a fixed proportional size, and the phase remains from a fixed smooth function. The precise relative entropy of the two windows converges to the ratio of the geometric sum. Press [The asymptotic expression for the interval entropy of Jin and Korepin.](https://arxiv.org/abs/quant-ph/0304108), $S_j=(\ln j)/3+c_0+o(1)$. The distance from each key to both ends is proportional to N, leading to consistent error reduction on these keys. The ratio of $\exp[3(S_j+S_{N-j}-S_N)]$ to $t_j$ converges to a constant normal number. The constant terms in the two intervals cancel out. **This compensated for the limit of the two smooth groups when simultaneously magnified.** distributions with non-zero widths still need to be weighed at energy weight summation and cannot be transferred to the center at will.

[Repeated table](results/smooth.csv) is model re-computation. At 1024, the finite phase response of the main group and the backup group, relative to the geometric sum, is approximately 0.003052% and 0.001701% respectively. Only occupying the central two squares, the corresponding high 5.57198%. [Spectrum Transition Table](results/transition.csv) lists the maximum errors for different sampling ranges. Extra $m=1$ for angles, the deviation is approximately 0.03139% and derivative for jumping at both ends, not within the proof. Only this sequence can neither confirm nor refute the weaker regularity is sufficient or insufficient.

Linear generation meta-metry for **Distinction from and limitations on existing work** semiaxis, geometry of continuous field theory, grid distance correction has been fully studied; see also [Limitation of the continuous limit paper](https://arxiv.org/abs/1902.04474). The content presented here is intended to supplement the uniform control of eigenvalues, spectral windows, and phase tails on finite intervals, in response to specific relative entropy ratios. It is a candidate derivation at level L9, not verified by an independent peer reviewer. The conclusion has not been proven for all smoothness, all growth rates, finite temperature, interactions, or other dimensions.
