# Q1 · Rechecking the optical-trap supplement

**Can't.** In an open fast-balanced study, if the second entry in the appendix to the paper were directly implemented optical trap the control formula, the target particle end difference would only deviate from the target range 0.31% and the other particle end difference would deviate from the range 12.60%, leaving a non-zero correlation. Only after rederiving the formula from the evolutionary equations presented in the paper's introduction can the two be considered to be independent. The numerical curves embedded within publication figure 5 support the subsequent solution.

This is an internal consistency review of **Equations, diagrams, and simulations**. No evidence has been presented that the researchers executed the formula in its printed form on the experimental apparatus. Figure 5 instead supports the control used in the rederivation. The following differences do not refute the primary mechanism of rapid equilibrium in suppressing rebound.

## 1: Agreement and Version

Based on Dago, [SciPost Physics 9, 064 (2020)](https://doi.org/10.21468/SciPostPhys.9.5.064), particularly equations (11)–(13) and (39)–(45), and figures 5 and 6. [Reprint edition](data/Dago_2020.pdf) · [Preprint](https://arxiv.org/abs/2005.04939) · [Author's data](https://doi.org/10.5281/zenodo.4242922)

For the linear, subcritical damping model with constant migration rate, time $s=t/t_f$. Remember $k_i=K_i/K_{1,i}$, initial second harden $\ell=k_2(0)$. Dimensionless covariance $V_{ij}=K_{1,i}\langle x_i x_j\rangle/(k_B T)$, that is, $2\sigma_{ij}$ in the paper. $a=V_{11}, b=V_{22}, c=V_{12}$, $\Gamma=\gamma/(K_{1,i}t_f)>0$, $r$ for hydrodynamic coupling constants, $|r|<1$. Offset is zero for the balance centre and initial state for balance Gaussian. Evolution Equation As

$$
\Gamma a'=2-2k_1 a-2r k_2c,\qquad
 \Gamma b'=2-2k_2 b-2r k_1c,\qquad
 \Gamma c'=r(2-k_1a-k_2b)-(k_1+k_2)c .
$$

The particles must remain independent at every moment, i.e., $c=0$. Given $r\ne0$, there is $k_1a+k_2b=2$, therefore $a'+b'=0$. Use initial value $a(0)=1,\ b(0)=1/\ell$, get

$$
b=1+1/\ell-a,\quad
 \sigma_{22}=\tfrac12+\tfrac1{2\ell}-\sigma_{11},\quad
 k_2=\frac{2\ell(1-k_1\sigma_{11})}{\ell-2\ell\sigma_{11}+1}.
$$

$r=0$ is still a viable design, but it is no longer a necessary condition for independence.

**The simplest test is to substitute the initial conditions.** [Publication page 16](data/Dago_2020.pdf) (42) end item printed as $1/\ell$ and (43) end item as 2. According to these two literal results, the initial second particle variance is twice the required value, and the control stiffness is equal to $\ell/2$. It is not sufficient to change the unit of $\sigma$ to eliminate it, since the expressions (39)–(41) and the initial value of the first particle are fixed on the same page.

## 2 clearly defines the function and resolves the ambiguity in the parentheses.

Command $A(s)=1+(k_f-1)(3-2s)s^2$, $u(s)=\Gamma A'(s)/(2A(s))$. Let $a=1/A$ be obtained.

$$
k_1=A+u,\qquad
 k_2=(A-u)\frac{\ell}{1+(1+\ell)(A-1)},\qquad
 b=1+1/\ell-1/A.
$$

Therefore, the endpoint $k_{2f}=\ell k_f/[\ell k_f+k_f-\ell]$. Expression (45) is missing the parentheses to enclose the first two terms. Only the last fraction is multiplied into the second term according to the standard order of operations, resulting in $A-u\ell/[1+(1+\ell)(A-1)]$; at the end, $k_f$ is provided, which contradicts the final value reported in Figure 5. Add parentheses around the entire difference to restore consistency. Figure 5 The left-hand legend is identical to the end of the curve and the description of the right and left colours in the graph is also interchangeable and should be identified by the endpoint and the number on the axis.

Take the $k_f=1.4,\ell=1,\Gamma=4.19$ of figure 5, then take the coupling 0.49 of figure 6, and integrate the three ordinary differential equations directly from the same real equilibrium initial condition. The following is the complete precision output with rounding.

|Second control reading method|initial value|End value [u]| $a(1)$ | $b(1)$ | $c(1)$ |
|---|---:|---:|---:|---:|---:|
|Meet both the front three and initial value.| 1 | 0.77778 | 0.71429 | 1.28571 |Rough 0|
|Direct substitution of (43) into the value| 0.5 | 0.43750 | 0.71398 | 1.36687 | +0.01671 |
|(45) multiplies only the last term.| 1 | 1.40000 | 0.71647 | 1.12375 | −0.03330 |
|Two wells with the same stiffness.| 1 | 1.40000 | 0.73402 | 0.73402 | −0.08881 |

The last line of the target is different, and the second particle must be compressed to $1/1.4$. Cannot be directly evaluated using the second target particle from the previous line. Other parameter combinations are given in [Numerical comparison](results/dynamics.csv), and the entire process is described in [Sequence](results/series.csv).

## 3 uses another piece of evidence to distinguish among three readings.

Original drawing path from the published version PDF, page 9, using the actual horizontal and vertical scales within the frame, preserving 742 non-platform points. First, the stiffness and two variances have independent graphical coordinates. No control curve is fitted with the coordinate proportions derived from the theoretical derivation. The horizontal axis is marked with primary scales from 0 to 1, and the vertical axis uses primary scales from 0, 1, 0.3, and 0.5. The following results are presented.

|Verification of quantity|Points|The mean root deviation of the re-programming equation|Maximum absolute difference|
|---|---:|---:|---:|
|First stiffness| 221 | 0.000250 | 0.000343 |
|Second stiffness| 215 | 0.000219 | 0.000310 |
|First particle $\sigma_{11}$| 152 | 0.0000083 | 0.000018 |
|Second particle's $\sigma_{22}$| 154 | 0.0000111 | 0.000023 |

Expression (43) has a root mean square deviation from the second graph 0.19746, and expression (45) is multiplied by the last term 0.28819. The data itself has limited path precision and cannot be treated as 742 independent physical measurements. The function of the figure is to determine which mathematical expression can reproduce the public design. [Point-by-point results](results/figure5_points.csv) · [Error table](results/figure5.csv) · [Analysis and verification procedure](protocol.py)

## 4 Why is parameter annotation also important?

If the second stiffness remains positive, the cubic interpolation requires $A-u>0$. For compression of $k_f>1$

$$
\Gamma<\min_{0<s<1}\frac{2 A(s)^2}{A'(s)} .
$$

$k_f=1.4$ is approximately 4.51148 on the right, $\Gamma=4.19$ remains feasible, and the second mouth has a minimum stiffness of approximately 0.06385. But change $k_f$ to 1.5 and leave the rest unchanged, so that the end decreases to approximately 3.81166. Only from the file name, one should not re-enter the data into Figure 5 without verifying the actual stiffness, friction, and impulse time. Different interpolation schemes are bounded, and the lower limit of the free scheme in [Interpolation comparison](results/speed.csv) is seen in [Multi-particle derivation](hidden-motion.md).

**Impact on the overall problem.** If the first particle is the sole observer, the basic variance is met, and there remains a correlation and coexistence of relaxation. Any judgment regarding "reality having been determined" or "the process having completed" should first clarify the observable quantity, the scale at which it is made, and the hidden degrees of freedom that are considered part of the environment. The conclusion here is a limitation on state inference, and the emergence of subjective experience is still far off.
