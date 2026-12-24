# Q5 · Allowing transient correlations

**Yes.**: For a class of two-body processes that do not touch the stiffness boundaries, even if only two wells can be independently adjusted and the exact endpoint is required to be the same, the optimal path throughout the process can still be strictly improved. The proof requires simultaneously addressing a dynamical problem. Not all drawn covariance curves can be realized using two traps.

## 1: Setup and Conclusion

Using [Q3 's model](hidden-motion.md), $M=\left(\begin{smallmatrix}1&r\\r&1\end{smallmatrix}\right),\ 0<|r|<1$, initial $C=I$, and endpoint $C=\mathrm{diag}(1-Q,1+Q)$, $0<Q<1$, and duration $T$. Set

$$
C=\begin{pmatrix}1+p-q&r g\\r g&1+p+q\end{pmatrix},\quad
 a=(1-r^2)(k_1+k_2),\quad
 q_0(t)=\sin(\omega t),\quad
 \omega=\arcsin(Q)/T .
$$

Assume that the driving in the reference path $p=g=0,\ q=q_0$ is strictly within the given stiffness bounds. Allow endpoint switching. According to [Q4](minimum-dissipation.md), all processes are independent and have $\Sigma\ge\omega^2T/2$. It is proven that there exists a smooth internal motion with lower entropy production, where the covariance can be arbitrarily small but is not identically zero.

## 2 What small transformations are feasible?

Subtracting $r$ times the mean of the off-diagonal equations from the mean of the diagonal equations eliminates the common term.

$$
\dot g=\dot p-a g .
$$

Give $q=q_0$ and a small smooth $g(t)$, remember $V=1+p,\ W=V-r^2g,\ D=V^2-q^2-r^4g^2,\ m=1-r^2$. Solving the two diagonal equations and the above equation yields.

$$
\dot p=\frac{D\dot g+m g(2W+q\dot q)}{D+m gW},\qquad
 \begin{pmatrix}k_1\\k_2\end{pmatrix}
 =\frac1D\begin{pmatrix}V+q&-r^2g\\-r^2g&V-q\end{pmatrix}
 \begin{pmatrix}1-(\dot p-\dot q)/2\\1-(\dot p+\dot q)/2\end{pmatrix}.
$$

$D$ is the determinant for the control coefficient, and $\det C=V^2-q^2-r^2g^2$ must be separated. The solutions are valid only when both denominators are strictly positive, and the solutions and control are smooth with respect to the parameters under small deformations.

Take $s=t/T,\ b(s)=\sin^2(\pi s)$, set $g=u b(s)(2s-1+z)$. initial value $p(0)=0$. If

$$
a_0=m(2\sec^2(\omega t)+\omega\tan(\omega t)),
$$

Then, $p(T)/u$ has a smooth extension in $u=0$ with value $\int_0^T a_0 b(s)(2s-1+z)\,dt$. The only $z_0$ that is zero is strictly positive in the derivative of $z$ with respect to $(-1,1)$. By the implicit function theorem, there exists an $z(u)$ such that all sufficiently small $u$ achieve **Precision** and $p(T)=0$. $g=0$ is guaranteed by the construction. The structure can be calculated with the complete stiffness function first, without requiring the actual particle positions.

## 3 How to determine the dissipation improved symbol?

command $L=C^{-1}-K,\ L_0=C_0^{-1}-K_0$, with the subscript 0 for the reference path. By $\dot C=MLC+CLM$ and $\dot\Sigma=\mathrm{tr}(LMLC)$, the square is determined.

$$
\dot\Sigma=\mathrm{tr}(L_0\dot C)-\mathrm{tr}(L_0 M L_0 C)
             +\mathrm{tr}[(L-L_0)M(L-L_0)C].
$$

The first term is divided into integral terms according to time. Reference solution $L_0=\mathrm{diag}[-\dot q_0/(2(1-q_0)),\dot q_0/(2(1+q_0))]$. Direct differentiation and using $\dot q_0^2=\omega^2(1-q_0^2)$ to determine $\dot L_0+L_0ML_0=-\omega^2 M/4$. The boundary is zero, even if the end point off-diagonal element is different, because the end point diagonal element is the same. **Exact remainder formula**

$$
\Sigma-\Sigma_0=\frac{\omega^2}{2}\int_0^T(p+r^2 g)\,dt+
 \int_0^T\mathrm{tr}[(L-L_0)M(L-L_0)C]\,dt.
$$

It also applies to other $q$ paths. The last term is non-negative and equals $O(u^2)$ under the smooth deformation in the previous section.

Write $f=b(2s-1+z_0)$. First-order $g/u\to f,\ p/u\to f+\int_0^t a_0 f$, therefore

$$
\left.\frac{d\Sigma}{du}\right|_{0}=
 \frac{\omega^2}{2}\int_0^T a_0 b(s)(2s-1+z_0)
 \left(\frac{1+r^2}{a_0}+T-t\right)dt <0.
$$

The negative sign is strictly derived when the weight is assigned to $a_0 b$, and the mean of the increasing function $2s-1+z_0$ is zero, while the other factor is strictly decreasing. The covariance is strictly negative between the two, and the average of the product of the function differences from independent time moments can be directly proven. Take any sufficiently small positive $u$ to obtain the conclusion. Negative $u$ will increase dissipation, therefore the occurrence of the related phenomenon neither guarantees efficiency nor guarantees higher dissipation.

## 4 Numerical verification and scale

$Q=2/7,T=1/4.19,r=0.49$ allows for stiffness $[0,2.5]$. The upper limit of reference control can be checked by $k_1\le (1+\omega/2)/(1-Q)<2.5$, and the second trap by $k_2\ge(1-\omega/2)/(1+Q)>0$. First-order slope is −0.00403606.

|Transform $u$|The sampling value of the maximum absolute covariance at the midpoint.|entropy production|Less Reference dissipation|
|---:|---:|---:|---:|
| 0 | 0 | 0.175887922 | 0 |
| −0.00001 | 0.00000133 | 0.175887962 | −0.000000041 |
| 0.00050 | 0.00006668 | 0.175886656 | +0.000001266 |
| 0.00200 | 0.00026661 | 0.175891886 | −0.000003965 |

[Computational program](detour.py) uses parameter solutions to generate control, and then integrates forward according to the original three equations. Additionally, the Gaussian entropy change is recalculated by transferring the heat to the thermal bath. For [210 parameters](results/detour.csv), the sum of the three pathways and their endpoint errors is approximately $7.22\times10^{-13}$. [30 bilateral derivative recovery](results/first_variation.csv) is approximately equal to $1.35\times10^{-10}$ in absolute deviation. $r=0$ is only used for continuous extension of numerical comparison, and the control of this point is no longer subject to the physical constraints of $\dot g=\dot p-a g$. [A complete computational path](results/detour_run.csv) is also available. Practical application requires further investigation of the control range; the maximum values in the table are not global extrema.

**Why is it important.** The additional energy savings are negligible. A stronger conclusion is that, prior to the appearance of the quadratic cost, there is a first-order improvement from the optimal path that is time-invariant and independent to one that allows for intermediate correlations. The information structure that is allowed modifies the optimal motion. This phenomenon can be explained by the existing Gaussian covariance dynamics and cannot be used to conclude that information serves as a new physical force. The relationship with previous optimal transport and optical well studies is described in [Q4 Last](minimum-dissipation.md). The priority of this strictly variational approach remains to be verified in the literature.
