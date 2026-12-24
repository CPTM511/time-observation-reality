# Uniform estimates for the spectrum

Math Appendix J5 to J6 · E2, E4 · 2026 12 23

[Appendix A2](../a-geometry/microscopic-proof.md) raises the known asymptotic form to a operator norm convergence using determinants. If the window and probe both increase, only approaching zero is insufficient. This directly provides the error order from the differential equations of finite N, without using random matrix limits, and subsequently controls the growth of the position operator. The following model and units are assumed to be the same as [Appendix J1](static-readings.md), and a continuous interval of half-filling is taken.

## J5: Quantitative boundary on the full spectrum.

Command $N\ge2,\ m=(N-1)/2,\ K=N/2,\ a=1-N^{-2}$. T is a zero off-diagonal tridiagonal matrix, with coupling between j−1 and j given by $j(N-j)$, and $Y=2T/N^2$. Define an odd function.

$$
f(B)=\int_0^B\sqrt{\frac{B-y}{y(1-y^2)}}\,dy\quad(0\le B\le1).
$$

We will prove that there exists a constant independent of N and spectral index, which is used to...

$$
\boxed{\|h/N+f(Y)\|_{\rm op}=O((\log N)/N)} .\tag{J6}
$$

Here's $h=\log(I-C)-\log C$. The constant has not been optimized, and the theorem lacks a decimal precision certification for small N. Function f has been analyzed in the context of the asymptotic behavior of [Slepian 1978](https://doi.org/10.1002/j.1538-7305.1978.tb02104.x) and [Eisler and Peschel, the equation 14 to 26](https://arxiv.org/pdf/1703.08126). The purpose of this section is to provide an independent, endpoint-inclusive rough error bound for the following section.

### Common eigenvalues

By $r C_r=\sin(\pi r/2)/\pi$, there is $(r-1)C_{r-1}+(r+1)C_{r+1}=0$. The product on both sides of T is expanded to obtain $[T,C]=0$. The positive internal key and three recursive relations uniquely determine the eigenvectors of T. The reflection matrix commutes with T. Therefore, take the real eigenvector v that satisfies the reflection parity or $Yv=Bv,\ Cv=\lambda v$. Alternating sign leads to $B\mapsto -B,\lambda\mapsto1-\lambda$, and only $B\ge0$ needs to be considered. Absolute and $a-4(j-m)^2/N^2$ give $B\le a$.

Command $\Phi(t)=\sum_{j=0}^{N-1}v_j e^{i(j-m)t}$. Write T into this and obtain

$$
[(\cos t)\Phi'(t)]'=K^2(B-a\cos t)\Phi(t).
$$

It cannot have zero in $t=\pi/2$. If the first non-zero order is d≥1, the d−1 coefficient on the left is multiplied by $-d^2$ and the same order on the right is zero. Reflection makes $\Phi$ real or imaginary. Define the actual

$$
u_+(s)=\Phi(\pi/2-s)/\Phi(\pi/2),\qquad u_-(s)=\Phi(\pi/2+s)/\Phi(\pi/2),\quad 0\le s\le\pi/2 .
$$

The Fourier representation of C and the identity equation for Parseval.

$$
\frac{\lambda}{1-\lambda}=\frac{\int u_+^2\,ds}{\int u_-^2\,ds}.
 \tag{J7}
$$

Take $p=\sin s,\ r_+=B-ap,\ r_-=-B-ap$. Both sides satisfy.

$$
(p u')'=K^2 r u,\qquad u(0)=1,\qquad (pu')(0)=0 .
$$

Mark $w=pu'/K$, or $u'=Kw/p,\ w'=Kru$. Only the positive side of $s<s_*=\arcsin(B/a)$ shows a positive r.

### Divide by zero at the turning point.

Set $\eta=1/(32N^2)$. At $0\le s\le\eta$, $|r|\le2$ is accumulated, then $p\ge2s/\pi$ is accumulated, and finally w is accumulated, followed by u.

$$
\sup|u-1|\le\pi K^2\eta\sup|u| .
$$

The coefficient on the right is not greater than $\pi/128$. Thus, u on both sides are between $1/2$ and 2. Due to $|r'|\le1$, there is $|w(\eta)|\le 2K\eta(|r(\eta)|+\eta)$.

Yes $s\ge\eta$, remember

$$
R=|r|+\eta,\quad L=\sqrt{pR},\quad v_1=w/L .
$$

Initial $v_1(\eta)$ is bounded. p increment and lower bounds $2\eta/\pi$, R single-lined on up to two paragraphs and at $[\eta,3]$, so $\int_\eta^{\pi/2}|(\ln L)'|ds=O(\ln N)$. Another $K\sqrt{\eta}\int_0^{\pi/2}p^{-1/2}ds$ of the regularized system is bounded. The following sections are treated as absolutely continuous functions, and the derivative at the turning point is not required.

1. If $r\ge0$ is present and located in the initial positive segment, the integral equation yields $u\ge1,w\ge0$. Set $Z=u+v_1$. Right now.

$$
Z'=K\sqrt{R/p}\,v_1+\frac{K r}{\sqrt{pR}}u-(\ln L)'v_1 .
$$

$\sqrt R$ is at most $\sqrt\eta$ from $r/\sqrt R$ to $\sqrt r$. So...

$$
|(\ln Z)'-K\sqrt{r/p}|\le K\sqrt{\eta/p}+|(\ln L)'|.
$$

2. If $r\le0$, put $Q=(u^2+v_1^2)^{1/2}$. The primary components of the two equations are mutually canceled, leaving the remaining.

$$
(Q^2)'=2K\eta\,u v_1/\sqrt{pR}-2(\ln L)'v_1^2,\quad
 |(\ln Q)'|\le K\sqrt{\eta/p}+|(\ln L)'| .
$$

Q is not zero, and the uniqueness of solutions of ordinary differential equations in the neighborhood of $s>0$ is known. If the first paragraph is used to introduce the transition, $Q\le Z\le\sqrt2 Q$.

These estimates are uniformly treated for $B=0$, $s_*$ near zero, and $\pi/2$ near zero. Set

$$
I=\int_0^{s_*}\sqrt{(B-a\sin s)/\sin s}\,ds=\sqrt a\,f(B/a).
$$

The action at $0\le s\le\eta$ is multiplied by K and does not exceed $O(K\sqrt\eta)=O(1)$. The upper bound of the upper limit of $\int u_-^2 ds$ is a fixed power of N, and the lower bound is at least $\eta/4$. The maximum value of $\int u_+^2 ds$ is at most $e^{2KI}$ multiplied by a fixed polynomial.

Further lower bound. If $s_*<\eta$, then $KI=O(1)$; the initial segment is sufficient. Otherwise $Z(s_*)\ge e^{KI}N^{-C_1}$. Since u increases, $w(s)\le 2K s u(s)$ reaches the turning point. $L(s_*)\ge\sqrt{2/\pi}\,\eta$ gives $u(s_*)\ge e^{KI}N^{-C_2}$, and constants are incorporated into the exponent when necessary. $\eta$ length before turning, $0\le u'/u\le\pi K^2$, so the integral is at least $\eta e^{-2\pi K^2\eta}u(s_*)^2$.

Combined J7, obtained.

$$
\ln[\lambda/(1-\lambda)]=N\sqrt a\,f(B/a)+O(\ln N).
$$

By differentiation and substitution with $y=B\sin^2 t$,

$$
f'(B)=\int_0^{\pi/2}\frac{dt}{\sqrt{1-B^2\sin^4 t}}\le C\ln\frac{e}{1-|B|},\quad |B|<1 .
$$

The upper bound can be directly integrated as $1-B^2\sin^4 t\ge c(1-|B|+(\pi/2-t)^2)$. Therefore, the continuous modulus of f is $O(\delta\ln(e/\delta))$. Due to $|B/a-B|\le N^{-2}$, replacing $\sqrt a\, f(B/a)$ with $f(B)$ does not alter the required error order. The common orthogonal eigenvectors are given by J6. The result is proved.

## J6: The wave packet in the process of growth and finite propagation.

For the normalized wave packet $\psi_N$, take position $X_{jj}=j+1/2$, and fix $0<u<1$. Extend the package to zero between sectors, assuming

$$
w_N=\|(X-Nu)\psi_N\|=o(N/\ln N),\qquad
 \|\psi_N(j+1)-e^{iq}\psi_N(j)\|_{\ell^2(\mathbb Z)}\to0 .
$$

The width varies with N. The second equation requires a clear carrier and allows truncation of the Gaussian packet. Let $b=4u(1-u),\ B=b\cos q,\ G=h/N$ and write $X(t)=e^{itG}Xe^{-itG}$. then

$$
\langle G\rangle\to-f(B),\quad
 \langle i[G,X]\rangle\to v=b\sin q\,f'(B),\quad
 \frac{\langle X(t_N)-X\rangle}{t_N}\to v
 \quad\left(0<|t_N|=o(N/\ln^2 N)\right).
 \tag{J8}
$$

Take $v=0$ at $|B|=1$ at continuous limits. The final term does not guarantee a spherical shape. $t$ denotes the scaling modulus parameter $\tau$.

**Prove it.** Keys $y_j=2j(N-j)/N^2\le1/2$ for each Y. Command $V=i[Y,X]$. By position and carrier conditions.

$$
\|(Y-B)\psi_N\|\to0,\qquad\|(V+b\sin q)\psi_N\|\to0 .
$$

For example, the right neighbor of point j corresponds to $i y_{j+1}\psi_{j+1}$, and the left neighbor corresponds to $-i y_j\psi_{j-1}$. The error due to replacing $y_j$ with $b/2$ is controlled by $C(w_N+1)/N$. Polynomial approximation and J6 provide the limit for the expectation of G.

The difficulty lies in the unboundedness of $f'$ in the spectrum and the growth of $\|X\|$. For any vector $\chi$, add to the diagonal square,

$$
\|Y\chi\|^2+\|V\chi\|^2=2\sum_j(y_j^2+y_{j+1}^2)|\chi_j|^2\le\|\chi\|^2 .
$$

Thus, expand the commutator for $\|VY^l\|\le\sup_{|x|\le1}|x|^l\sqrt{1-x^2}\le(l+1)^{-1/2}$ and $\|[Y^n,X]\|\le2\sqrt n$. Another one.

$$
f(t)=\frac{\pi}{2}\sum_{m\ge0}\frac{h_m}{2m+1}t^{2m+1},\quad
 h_m=\binom{2m}m\binom{4m}{2m}64^{-m}=O((m+1)^{-1}).
$$

This integral, derived from the above $f'$ integral, binomial expansion, and integral of sine even powers. The degree boundary can be determined by the Stirling formula or the adjacent ratio of the central binomial. The series tail of $i[-f(Y),X]$ is $O(M^{-1/2})$ on all N, and M is the truncation term. For any fixed power, apply the above two approximate eigenrelation successively, leading to the limit $b\sin q\,f'(B)$. If $|B|=1$, each term has a zero limit, the conclusion remains valid. Command $R_N=G+f(Y)$. The remaining expected value is satisfied.

$$
|\langle i[R_N,X]\rangle|\le 2\|R_N\| w_N=o(1).
$$

To control the changes during motion, first note $\|[G,X]\|=O(\ln N)$, derived from the bounded predicate and $\|R_N\|=O(\ln N/N)$. $[Y,V]$ is a diagonal matrix with elements equal to the square difference of adjacent keys multiplied by a constant, and the norm of $O(1/N)$. The series of f is terminated at N using $\|[Y^n,V]\|\le n\|[Y,V]\|$ and the remainder $O(1/N)$ to obtain $\|[G,V]\|=O(\ln N/N)$.

Command $\psi(t)=e^{-itG}\psi_N$. Due to $[G,Y]=0$, the first-order eigenvalue relation is preserved in the t error norm. Second provision is amended to a maximum of $O(|t|\ln N/N)$. Position width is at most $w_N+O(|t|\ln N)$, given by the commutator integral. Thus, the leading terms' speed contribution remains consistent and approaches zero within $|t|\le |t_N|$, and the fixed power approximation holds consistently. The integral velocity is given by the expression J8.

**A stronger propagation conclusion.** If $w_N=o(|t_N|)$ is met, the end point is concentrated in v by the $t_N$ scale. The justification is for the predicate $G_0=-f(Y)$, and the above series argument provides a vector norm convergence.

$$
\sup_{|t|\le |t_N|}\|(i[G_0,X]-v)e^{-itG_0}\psi_N\|\to0 .
$$

The integral yields $\|((X-Nu)/t_N-v)e^{-it_NG_0}\psi_N\|\to0$. For any fixed deviation threshold, the deviation probability of the main term model tends to zero. The two final state vectors are no more than $|t_N|\|R_N\|=o(1)$ apart, so any projection probability difference tends to zero. This step only transfers bounded probability and does not directly multiply the final state norm by unbounded position.

## Value verification and boundaries

[Full-spectrum table](results/uniform_all.csv) calculates the 16 roots of N in the 1,494 interval with high precision, and then approximates the interval using logarithms. Subsequently, this is compared with a floating-point integral. Negative roots are excluded due to symmetry pairing of odd N. The left side of J6 is approximately $1.2335\times10^{-3},2.9182\times10^{-4},7.1414\times10^{-5}$ in $N=64,256,1024$. The maximum value of [Summary table](results/uniform.csv) occurs in the outermost eigenvalue. The data suggests an improvement in the logarithmic factor, and this paper does not treat the sample trend as a stronger theorem. If you change to $\sqrt a f(B/a)$, you must compare it to another column in the table.

[Dynamic table](results/motion.csv) compares J5 with diagonalization and the focus finite difference that evolves forward and backward. N moves from 64 to 768, taking one-fourth and the midpoint of seven carriers. The window is truncated to a Gaussian distribution with standard deviation $\sqrt{N}/2$ at a probability of four standard deviations. The maximum absolute difference at step 0.001 is approximately $1.21\times10^{-9}$. The maximum difference at step 8 is reduced from N to 64 by 0.0734, and further reduced to N by 768, 0.000576. Only numerical values related to the evolution of known free chains are considered.

The region still has three boundaries. First, the propagation of the entire window without $t\sim N$. Second, J8 for single-particle packages, many-body relative entropy all small energy ratio cannot be brought directly into. Third, it is not possible to infer the entire universe's evolution from the high-precision fitting of the spectrum. The following will be evaluated separately: [Smooth multi-body perturbation](smooth-perturbations.md).
