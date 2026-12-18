# #478 the actual central-neutral p-old error at the same middle cusp

Keep the exact original p-unit left and right Fourier indices of the [unified compatible p²-new middle cusp](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-all-p2-middle.md) (or the [supercuspidal middle cusp](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-supercuspidal-middle.md) in isolation). Here \(p=s\), \(N=p^2 R_0 M,\ R_0=r t_2 I,\ M=t_1 a\), and every prime, a, actual original k, sign and separated detector/test mode remains fixed in the transfer. This estimate concerns only the **artificial central-neutral old contribution** when extending a genuine p²-new discrete comparison to the full trivial-central space at N. It is not an estimate of the original nonprincipal p-old comparison, of artificial continuous spectrum, or of the complete re-Petersson signed geometry.

## 1. The exact old bases and inverse matrices

For \(e=0,1\) fix a lower representation of exact local p exponent e in the actual trivial-central level \(N_e=p^e R_0 M\). Here and below fix the entire outside-p old span with its original local tensor norms. In the p direction take the usual classical normalized old dilates \(F_j=F|a(p^j)\), \(0\le j\le2-e\), where the real determinant is normalized by \(p^{j/2}\) in the slash. The finite action on the p factor is \(\pi_p(a(p^{-j}))\) by rational left invariance, and at a fixed p-unit signed index the normalized Fourier coefficient \(R(\nu)=\sqrt{|\nu|}\rho(\nu)\) is obtained by this exact Whittaker evaluation. Thus there is no *separate* dilation power outside the local Whittaker evaluation in the p-unit comparison (the usual \(p^{j/2}\) on p-divisible indices is not being discarded). The finite dilates away p are right \(K_0(N_\ell)\)-unit matrices with trivial character, hence they do not act nontrivially on any original direction. Use the same Haar measure on the quotients. Every \(F_j\) has upper squared norm \(J_e\|F\|_{N_e}^2\), where
\[
       J_0=p(p+1),\qquad J_1=p .
\]
Indeed \(a(p^j)\Gamma_0(N)a(p^{-j})\subset\Gamma_0(N_e)\), with the same covolume as the upper group and the displayed index by the level index formula. Thus both classical widths and all dilation powers are already handled by this volume ratio and the determinant-normalized slash. No separate level-index power can be attached after taking a Gram inverse.

In an orthonormal outside-p basis and after dividing the upper columns by \(\sqrt{J_e}\), the Gram is its identity tensor the p-local matrix \(\langle\pi(a(p^{i-j}))v,v\rangle\), with \(v\) the unit local newvector. This follows by factorizable adelic inner products on each representation, or polarizing the unnormalized quotient comparison; away p the vectors are fixed by the rational p-unit dilation. For e=0 set
\[
 \rho=\frac{\sqrt p\,\lambda(p)}{p+1},\qquad
 \tau=\frac{\lambda(p)^2}{p+1}-\frac1p=(1+p^{-1})\rho^2-p^{-1}.
\]
The spherical double coset has p+1 neighbors, giving \(\lambda(p)=(p+1)\rho/\sqrt p\), and its radial recurrence at distance one is \(\lambda(p)\rho=(1+p\tau)/\sqrt p\). Both follow by counting the one backtracking and p outward edges of the p-adic tree. The local coefficients are real by trivial central character. Hence
\[
 G_0=\begin{pmatrix}1&\rho&\tau\\\rho&1&\rho\\\tau&\rho&1\end{pmatrix},\quad
 \det G_0=(1-\tau)(1+\tau-2\rho^2),\quad
 G_0^{-1}=\frac{1}{\det G_0}
 \begin{pmatrix}
    1-\rho^2&-\rho(1-\tau)&\rho^2-\tau\\
    -\rho(1-\tau)&1-\tau^2&-\rho(1-\tau)\\
    \rho^2-\tau&-\rho(1-\tau)&1-\rho^2
 \end{pmatrix}.
\tag{1}
\]
For e=1 with trivial central character the local representation is an unramified Steinberg twist. The local normalized \(U_p\) eigenvalue is \(\lambda(p)=\pm p^{-1/2}\). The \(K_0(p)\) Hecke double coset of \(a(p)\) has p cosets \(n(j)a(p)\); since \(n(j)\) fixes the newvector for integral j, its matrix element gives \(\rho=\lambda(p)/\sqrt p\). The local epsilon is \(\epsilon_p=-\sqrt p\,\lambda(p)\) ([Schmidt, Proposition 3.1.2 and §3.2](https://sites.cos.unt.edu/~schmidt/papers/gl2.pdf#page=25), the conductor-zero additive convention). Thus
\[
                 G_1=\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix},
          \qquad G_1^{-1}=\frac1{1-\rho^2}
                                      \begin{pmatrix}1&-\rho\\-\rho&1\end{pmatrix},
                \qquad \rho\epsilon_p=-1/p .
\tag{2}
\]
Equations (1)–(2) are in the same harmonic normalization as the desired trace. The spherical bounds \(\rho=O(p^{-1/2+\theta})\), \(\tau=O(p^{-1+2\theta})\) use \(\theta=7/64<1/2\); the matrices and the inverses are uniformly bounded. In particular the result is not a pointwise unitarity bound on an unnormalized old basis.

## 2. Every old Fourier lift at the actual middle cusp

At infinity the p-unit left coefficient has row \((1,0,0)\) or \((1,0)\) times the normalized lower coefficient: the higher j simply evaluate the local newvector at negative valuation, where its diagonal value is zero. On the right, keep \(n=\operatorname{sgn}(\xi)\nu\), \(T=\nu\overline{k t_2 I}\bmod p\), the exact finite sign \(\Psi_p(x/p)=e_p(\eta x)\), and \(c_k=\eta\operatorname{sgn}(\xi) k t_2 I\). In the right cusp inverse choose precisely the lift of the middle-cusp note, so locally it is \(L=L(c_k)=a(p^{-1})w n(c_k)a(p)\) modulo a right \(K_0(p^2)\) element on **every** \(F_j\)'s old vector. Indeed \(L_{\mathrm{CRT}}^{-1}L(c_k)\in K_0(p^2)\) as checked there, and \(({\cal R}^{(0)})_p^{-1}\in K_0(p^2)\). This way the right clearings need not commute either element past the genuinely old dilation.

For \(j=0\), take
\[
 a(n)L(c_k)=\begin{pmatrix}0&n/p\\-p&-c_k\end{pmatrix},\qquad
 K=\begin{pmatrix}-c_k&0\\p&-1/c_k\end{pmatrix}\in K_0(p).
\]
Right multiplication by K gives \(\left(\begin{smallmatrix}n&-n/(pc_k)\\0&1\end{smallmatrix}\right)\), so the p factor is \(\Psi_p(-n/(pc_k))=e_p(-T)\) for spherical and Steinberg alike. For j=1 spherical, right-multiply \(a(n)L(c_k)a(p^{-1})\) by \(\left(\begin{smallmatrix}-c_k&-1\\1&0\end{smallmatrix}\right)\in K_0(1)\). It gives \(a(n/p)\), so the coefficient vanishes. For j=2 spherical, multiply the matrix by the central p (trivial central character); then right-multiply \(\left(\begin{smallmatrix}-p c_k&-1\\1&0\end{smallmatrix}\right)\in K_0(1)\). It gives \(a(n)\) and coefficient 1 with no phase. For j=1 at e=1, instead one has exactly \(z(n)g_{-1,0,c_k/n}a(n^{-1})\); thus the normalized local coefficient is \(\epsilon_p\) by [Assing--Corbett Lemma 5.2](https://arxiv.org/pdf/1904.02025#page=17) at the **actual** exponent 1. Both signed n use the same algebra, so no choice of parity or positive-frequency replacement is made.

Away p the right rational gauge is still the actual \(W_{R_0}\) at level \(N_e\). In fact for the canonical \(W_{R_0}\) at the lower level replace \(p^2 M\) by \(p^e M\) in the Bézout matrix; the ratio of its finite representative and the upper \({\cal R}^{(0)}\) lies in \(K_0((N_e)_\ell)\) at every \(\ell\ne p\). Both have determinant \(R_0\) and the product with the inverse has integral entries and lower-left divisible by \(N_e\); this follows immediately from the two Bézout equations. At p the lower exact-divisor gauge is in \(K_0(p^e)\), so its p-unit factor is 1. Its normalization is the same determinant-normalized slash and its arch Whittaker index is the same signed n. The lower \(W_{R_0}\) is a unitary exact-divisor normalizer on the full outside-p old span; all p-unit finite dilation factors at other primes are right invariances, not new cusp phases.

Thus the actual upper old right vectors are precisely \((e_p(-T),0,1)\) or \((e_p(-T),\epsilon_p)\) times the same genuine lower right Fourier coefficient, in each case with upper normalization \(J_e^{-1/2}\). The conjugate-first projector uses \(J_e^{-1}\) times the first row of (1) or (2) against this vector. In particular \(\rho^2-\tau=p^{-1}(1-\rho^2)\) in (1), and \(\rho\epsilon_p=-1/p\) in (2), so its exact p-scalar is
\[
 \begin{cases}
   J_0^{-1}(1-\rho^2)(\det G_0)^{-1}\,[\,e_p(-T)+1/p\,], & e=0,\\[2pt]
   J_1^{-1}(1-\rho^2)^{-1}\,[\,e_p(-T)+1/p\,], & e=1 .
 \end{cases}
\tag{3}
\]
In particular the constant correction is real with the displayed sign, not a borrowed independent diagonal. The matrices are real so (3) is for the required conjugated left coefficient; the same calculation with both columns conjugated gives the conjugate of (3). Any local bounded factors depending on \(\lambda(p)\) remain scalar spectral weights after (3).

## 3. Strict absolute old restoration on the full natural aperture

Compare (3) to the true two exact-divisor columns at \(N_e\) and use no k pooling. The norm transfer of the two columns is \(O(p^{-(2-e)})\), and the bracket is uniformly bounded; all actual phases \(e_p(-T)\) can be retained in the true right sequence. Both exact-divisor same-cusp length floors and the trivial central character impose \(K/N_e,V/N_e\ll_*1\). At \(e=0,\ I=1\) the first length may saturate harmlessly. The fixed unramified \(A/a_0\) uses \(A^\theta\) once even on Maaß; Holomorphic Deligne is stronger. The same test from the original central-neutral comparison is used, not a transform at geometric level \(N_e\). The lower positive exceptional radii \(N_e/K,N_e/V\) are legitimate at these exact cusps and jointly absorb the required \(A^{\Delta/2}\) at \(x=0\) because \(((5+i)\sigma+g)/2-(3+i+e)\sigma<0\). The single original \(X\) then absorbs any remaining exceptional \(X^{-2|t|}\), and the original real-height tail is summable. It follows that even with the complete per-k \(O_*(G)\) count the original scalar exponent is bounded by
\[
             D+\theta-(2-e)\sigma,\quad D=(7\sigma-1)/2 .
\]
The worst for e=1 is \(-.0214875\), and e=0 is strictly better. This pays the **whole artificial p-old discrete** correction on the same natural middle-cusp comparison for both signs and all actual \(a\), without assumptions on the other old places. In the holomorphic component it now permits restoring the full trivial-central spectral Petersson sum; its true geometric top still needs an estimate. Artificial continuous restoration and any generic signed top are outside this proof.

[Exact signed \(p\)-lift, inverse Gram and power checker](check_478_uncut_common_two_address_whole_e_same_cusp_joint_u_second_middle_p_old.py).
