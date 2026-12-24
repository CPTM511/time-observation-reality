# Q3 · Hidden motion between independent particles

Consider three particles that initially move independently and have the same variance, denoted by 1. Press the variance on both sides to $5/7$, and place the middle value at $9/7$, while ensuring that they remain independent at the end. Only when two adjacent couplings are present, the system can operate in full independence. If the three are mutually coupled, there must exist an intermediate moment of correlation. All three coupons take 0.49, control the agility from 0 to 2.5, and then 0.7, and we prove the end point **Indeed, reachable.** and give the lower limit where no viable control can break.

Further, there may be counterbalancing measurement blind spots. Even if all moments of time have identical complete joint snapshots, the directional correlation between the two observations can still be opposite. Only the acquisition of more precise snapshots cannot eliminate this ambiguity.

## 1 Which networks allow for full independence?

From [Two-body equation](optical-trap-audit.md). Here, the equilibrium heat energy is 1, and the time $\tau$ is expressed in units of the initial single-well relaxation time. $X$ is the displacement relative to each control center, and the migration rate matrix $M$ is a constant, symmetric, and positive definite. $K$ is an externally specified non-negative definite stiffness, neither directly coupling particles nor feedbacking to observations. Noise is related to mobility by the same temperature fluctuations. Initial state is zero-mean independent Gaussian. And...

$$
dX=-MK(\tau)X\,d\tau+\sqrt{2M}\,dW,\qquad
 \dot C=2M-MKC-CKM,\quad C=\mathbb E[XX^\top].
$$

All zero mean Gaussian on the journey. Set $m_i=M_{ii}, k_i=K_{ii}$, non-zero $M_{ij}\ (i\ne j)$, to draw an undirected edge, which does not affect the drawing side rules with size and positive or negative.

**Title 1.** The octopus containing each connection fraction can only maintain the initial variance unchanged. There is one scalar function degree of freedom, including the singularity. If, in the latter, the variable alternates in succession as $\eta_i=\pm1$, then all the throughout-independent solutions are of the form.

$$
v_i(\tau)=C_{ii}(\tau)=v_i(0)+m_i\eta_i q(\tau),\qquad
 k_i(\tau)=\frac{1-\eta_i\dot q(\tau)/2}{v_i(\tau)},\qquad q(0)=0 .
$$

The function must be absolutely continuous, have a positive variance, and the resulting control satisfies the additional constraints. Different components may each take one function. Can the extraordinary motion be reached within a given time?

**Prove it.** command $u_i=\dot v_i/m_i$. At $C$ diagonalization, the diagonal equations give $u_i=2(1-k_i v_i)$. Non-diagonal $0=M_{ij}(u_i+u_j)/2$. The border symbols alternate and the odd steps return to their own forced $u_i=0$ and spread to the entire connection fraction. In each component, one root is taken per case, and the integral is performed in accordance with the parity. Substitute all equations in reverse, and use the initial conditions to prove uniqueness of the solution. This simultaneously provides sufficiency. If three particles are arranged in a straight line, the remote hydrodynamic coupling is typically not set to zero due to their distance. This conclusion exhibits a discontinuity at **Precise zero**, and the 3 section addresses the error.

The graph theory section presents the standard zero space of the unsigned Laplacian matrix, as stated in [Cvetković, Rowlinson, Simić (2007), corollary 2.2](https://www.storre.stir.ac.uk/bitstream/1893/18460/1/Signless%20Laplacians%20Open%20Archive.pdf). The special structure of two particles is shown in [Dago et al. (2020)](https://doi.org/10.21468/SciPostPhys.9.5.064). The study examines the constraints on reachability, directionality, and information content after the two are linked. The originality of the generalization proposition that has not been confirmed.

## 2 Each frame is independent, dynamics is still distinguishable

When the proposition 1 is satisfied, the probability flow speed is $B X=M(C^{-1}-K)X$. In the case of underdamped, even-time-reversal coordinates, no magnetic field, and equal temperature, the dimensionless total entropy production rate is:

$$
\dot\Sigma=\operatorname{tr}(B^\top M^{-1}BC)
 =\sum_i\frac{\dot v_i^2}{4m_i v_i}.
$$

The equality is derived from $BC=M\,\mathrm{diag}(u_i/2)$. In the equation, the off-diagonal migration rate has been omitted. For a family of coupled systems that maintain a single independent path, the entropy production rate, probability density, and all time-invariant single-point and joint statistical quantities are identical. Agreement is made between [Seifert (2012)](https://arxiv.org/abs/1205.4176) and [Nakazato and Ito discussion on optimal transport](https://arxiv.org/abs/2103.00503).

The negative of the symmetric mutual correlation slope measured a step forward.

$$
A_{ij}(\tau)=\lim_{h\downarrow0}\frac{
 \mathbb E[X_i(\tau+h)X_j(\tau)]-\mathbb E[X_j(\tau+h)X_i(\tau)]}{h}
 =\frac{M_{ij}}2(u_j-u_i).
$$

This is the short time when the condition mean is used to spread $\mathbb E[X(\tau+h)X(\tau)^\top]=C-h MKC+o(h)$, taking the right limit at the number of consecutive block-controlled leaps. The relevant methods are described in [The cyclic frequency of an out-of-equilibrium system.](https://arxiv.org/abs/1901.03132) and [Directed area review of linear processes](https://arxiv.org/abs/2411.07613). This form allows for non-stationary driving.

Two particles, $M_{11}=M_{22}=1, M_{12}=\pm0.49$. Take Q1 's $k_f=1.4,\Gamma=4.19$ and the reversion scheme. The point $\dot\Sigma=1.56751$ is driven, and the two points $A_{12}$ approximate $+0.85546,-0.85546$. [Direct calculation of combined transfer](results/short_lag.csv), at interval $10^{-5}$, has the positive value 0.85544. Invert the second coordinate, and the two complete processes will be exchanged. The entire process of the first coordinate remains completely unchanged. The second coordinate, considered separately, is also distributed identically, as the joint Gaussian is centered at the origin. The symbols only possess physical meaning when the coordinate directions of the two sets of sensors are fixed and calibrated separately.

**The comparison is of directed motion in opposition, and the thermodynamic time arrow has not reversed.** Coupling inversion is not reversing the same experiment. The classes can have the same dissipation. Non-zero $u_i$, the two-time measurements can recover the signed intensity of the edge. If one considers the symmetric short-term cross-differential, $\mathbb E[\Delta X_i\Delta X_j]/(2h)\to M_{ij}$, no driving is required. This is a simpler coupling measurement comparison. If the sensors measure separately in separate trials, the two combined pieces of information are missing.

## 3 How much of the connection is the least from the end-of-life readings?

It is assumed that the intermediate is independent. Time duration $T$ is defined.

$$
U_i=\frac{\Delta v_i}{m_i},\qquad F_{hi}=\int_0^T k_h C_{hi}\,d\tau\quad(h\ne i),\quad
 P_{ij}=U_i+U_j-2\Delta C_{ij}/M_{ij}.
$$

Direct integration of the diagonal equation yields $\int k_i v_i=T-U_i/2-\sum_{h\ne i}M_{ih}F_{hi}/m_i$. Substituting the off-diagonal integral form yields the exact equation on any side.

$$
P_{ij}=\frac{2}{M_{ij}}\left[
 \sum_{h\ne i}\left(M_{jh}-\frac{M_{ij}M_{ih}}{m_i}\right)F_{hi}
 +\sum_{h\ne j}\left(M_{ih}-\frac{M_{ij}M_{jh}}{m_j}\right)F_{hj}
 \right].
$$

Mark the coefficients of $F_{hi}$ for each right to $b^{ij}_{hi}$. If $0\le k_h\le K_h$, command $c=\max_{h\ne i}|C_{hi}|$. then

$$
D=\frac1T\int_0^T c\,d\tau\ \ge\
 d=\max_{\text{edge }ij}\frac{|P_{ij}|}{T\sum_{h\ne i}|b^{ij}_{hi}|K_h}.
$$

When the denominator is zero, the expression is directly required to have a zero numerator. The instantaneous maximum value throughout the process is not lower than this. When the coupling becomes weak, the lower bound approaches zero. When there are measurement errors at the endpoints, all parameters compatible with the error should be included and taken as the limit.

**Equilateral triangle.**, $m_i=1,M_{ij}=e>0$, $I$, $(1-a,1+a,1-a)$, $a=2/7$, $K_h=K=2.5$. Both sides with the same sign.

$$
d=\frac{e a}{2KT(1+e-2e^2)}.
$$

If $T=1/4.19$ of the double particle is copied, 0.11618 at $e=0.49$. This is a necessary condition, and the existence of a feasible solution within such a short time frame has not been proven. [Different coupling values.](results/triangle.csv). The following is using the proven $T=0.7$. At this point, $d=0.0396118$ is the covariance measured with the initial variance as the unit, and it cannot be directly regarded as the Pearson correlation coefficient or as the experimental precision.

**Information entropy also has a lower bound.** diagonalizes $v_i\le 1+2T+4KeT D$. Let $\rho_{\max}$ be the maximum absolute correlation coefficient. Therefore, the time average of $\overline{\rho_{\max}}\ge D/(1+2T+4KeTD)\ge d/(1+2T+4KeTd)$. The relative entropy of the three-particle joint distribution with respect to the product of their marginal distributions is less than or equal to any pair's mutual information. By using the Gauss formula and convexity, we obtain.

$$
\frac1T\int_0^T D_{\rm KL,2}\!\left(p_\tau\middle\|\prod_i p_{i,\tau}\right)d\tau
 \ge-\tfrac12\log_2\!\left[1-\left(\frac{d}{1+2T+4KeTd}\right)^2\right]
 >0.0001760\ \text{bit}.
$$

This quantity describes the statistical dependence of different particles at the same time. It is different from the positive-reverse information of the path. If only the initial and final frames are considered, and both frames have zero statistical dependence.

## 4: Can the finish line be reached?

The model allows for switching of the stiffness. Take $T=0.7,e=0.49$. Initial and final stiffness are taken as $I$ and the inverse of the final state covariance. Two 0.35 s in the middle, without the need to move particles in the instant of the switch.

|Period|Both sides' stiffness.|Middle stiffness|
|---|---:|---:|
|First half| 2.45315707536 | 0.09612509453 |
|The second half.| 1.21225310658 | 0.99803097166 |

The value is an approximation. The following is proof that a set of exact values have been set down in [Preserved binary floating-point center](results/reachable.csv) within their respective $\pm2^{-40}$ neighborhoods. Only consider the symmetry of particle exchange between the first and third particles. Four independent end-point errors are taken as $C_{11}-5/7,C_{22}-9/7,C_{12},C_{13}$. The exact thrust of each of the controls is

$$
C'=K^{-1}+E(C-K^{-1})E^\top,\qquad E=e^{-MK T/2}.
$$

Compute the derivative of the exponential with respect to each control using the upper-right block of the block matrix exponential. The arithmetic mean of the error $f(x)$ within the central $x$ interval 224 and the Jacobian $J(X)$ within the box $X$ is Arb. Makes $Y$ a binary midpoint opposite, checking determinant without zero. Yes $z\mapsto z-Yf(z)$,

$$
\|I-YJ(X)\|_\infty<1.3\times10^{-8},\qquad
 -Yf(x)+(I-YJ(X))(X-x)\ \subset\ 0.00350\,(X-x).
$$

The compression theorem guarantees a unique zero point within the box, without asserting a unique zero point outside the box. All calculations for the 30 group, including duration and coupling, are strictly included. [Procedures](endpoint.py) Additionally, a case study with 401 frames demonstrates that the covariance absolute value is approximately 0.11154, and the particles on both sides of the 128 th interval. This sampling peak only describes the current control, and the proof from the 3 section of the generalization is used.

Similarly, if two 0.49 edges are retained in the triple-chain structure of $T=0.7$, the matrix remains positive definite. Take $q=a(3-2s)s^2,\ s=\tau/T,\ \eta=(-1,+1,-1)$. There is $\dot q\le1.5a/T$, with the stiffness between 0 and 2.5. This provides a testable contrast regarding the initial and final distributions, as well as the nature of the connections and whether the process can proceed entirely independently.

## 5: Rechecking and Failure Conditions

[Figure and Dynamics Program](network.py) checked [Simple graphs with at most seven vertices, 1,252 non-empty labeled simple graphs](results/atlas.csv), where [71: A connected non-trivial bipartite graph](results/bipartite.csv) directly integrates the independent solution, and [924 connected graph with an odd cycle](results/odd.csv) uses the alternating target check for the lower bound. [320 random segment control once](results/network_checks.csv) checks the integral equation, with the maximum residual approximately equal to $5.69\times10^{-14}$. The value has not been verified as a general proof.

If the mobility is dependent on the particle spacing, there is an additional off-diagonal control, or if the noise is non-Gaussian or non-white, the conclusion must be re-evaluated. The three-point model requires the implementation of a specified migration rate; ordinary straight optical well does not naturally possess these two ideal networks. The lower bound applies to the instantaneous true total covariance. Continuous time measurements to finite frame rate and finite number of trials still require separate error accounting. The original Dago data does not contain three particles, and this corollary is yet to be tested.

**Revisiting the unification problem.** coupling, simultaneous information, two-time log and irreversibility can be calculated in the same mathematical object. Only certain constraints are shared. Both random thermodynamics has already produced the separation, and no additional high-dimensional consciousness is required to determine the record. Regarding whether this system experiences it, the model does not define it, and it cannot be addressed by these equations.

[Speed limit and minimum entropy production](minimum-dissipation.md) · [Publisher's equation verification](optical-trap-audit.md) · [Original figure recheck](figure-guide.md)
