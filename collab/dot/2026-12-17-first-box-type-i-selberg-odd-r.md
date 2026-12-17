# Type I: positive Selberg splitting and modular-u even scales at every odd right level

Status: a **new sufficient positive fourth comparison**, not a signed decomposition of the earlier raw-lambda or prime-R quartics. In the smooth-long \(U=Z\) Type I chart (eac18ca2), this pays the entire modular-\(u\)-even witness union in the nonzero short-\(\ell\) Fourier modes for all original **odd** \(R\), including prime powers. It separately pays the complete \(\ell\)-mode and gives an independent small fourth budget for the new right zero-shift surfaces. Generic \(u\)-scale configurations remain open. No frozen result.

### 1. What is enlarged, and what is not

Use the actual first positive Cauchy of 4c805874; \(u\sim N\) remains prime, \(R\sim V/\rho\), \((u,R)=1\), \(z=x_u=-A\overline{\ell\delta_0\rho}\) with actual \(u\nmid A\delta_0\rho\). \(R\) is odd from the true \(r\)-unit gate at even \(A\). As in eac18ca2 §2, smooth the original relative log endpoint before variance, separate common smooth modes, and fix the unitizing divisor \(b\mid A\rho\), \((b,uR)=1\), \(b<A^{.004}\); the remaining large \(b\)'s are independently paid there. The small-divisor \(\mu(a_0)\), original \(\mu(e_{\rm old})\), and all original samples are unchanged until positivity. \(S=V/b,\, \kappa=S/\sqrt{uR}\). Here and below a fixed common smooth mode may be complex; primes/u-scale dependence of real weights is taken in separated normalized smooth modes with bounded aggregate derivative costs. In particular one must not apply the argument to arbitrary level-dependent \(s\)-weights. The genuine Type I smooth \(s\)-mode and bounded smooth digit mode are precisely eac18ca2 §2's. The pointwise divisor cutoff is not needed for these columns, by that note's averaged factorial argument for #578 on the retained old zero shift.

Let \(T\) denote the resulting one-column sum. The original \(\mu=0\) is independently paid by 4c805874/that factorial argument. For \(\mu\ne0\), first use the positive upper bound
\[
 \sum_{\mu\ne0}|P_\mu|^2\le R^{-1}\sum_{x_R}|T(z,x_R)|^4
\]
and replace the physical \(\ell\) support by one nonnegative smooth majorant \(\omega(\ell/P)\) supported inside \(0<\ell<u\). This is done before any new signed expansion. Poisson in the smooth \(s_0=s/b\) on the \((s_0,uR)=1\) classes gives
\[
 \frac S{uR}\sum_{\nu\in\mathbb Z}\widehat W\!\left(\frac{\nu S}{uR}\right)
                  S_{uR}(\nu,xh\bar b),
\]
then sum \(0\ne h\ll H\) with its common smooth digit mode. Here \(S_c(a,b)\) is the unnormalized classical Kloosterman sum. Smooth derivatives give arbitrary power tails outside \(|\nu|\ll_* u b/\rho\); the notation in cap inequalities permits an arbitrarily small fixed power. Since \(H<u\), every retained h is a \(u\)-unit. At \(\nu=0\) the \(u\) factor is \(-1\); using the trivial \(R\)-factor costs \(O_*(SH/u)\) pointwise. At nonzero \(u\mid\nu\), \(K_u(0)=-1/\sqrt u\) and Weil at arbitrary \(R\) gives total cost
\[
 O_*\!\left(\frac{SH}{u\sqrt R}(1+b/\rho)\right);
\]
indeed \(\sum_{0<|k|\ll_*b/\rho}(k,R)^{1/2}\ll_*(1+b/\rho)\) by summing positive divisors of \(R\) and using the nonzero integer cap. Both are a fixed power below \(\sqrt{VH}\), uniformly even on nonunit right-coordinate rows, and are paid in the positive fourth comparison. They are not signed subtractions within the forthcoming norm.

### 2. The exact Selberg chart

Apply the classical identity and its inverse (#028 first section) locally at \(R\):
\[
 S_R(a,b_0)=\sum_{D\mid(a,b_0,R)}D S_{R/D}(1,ab_0/D^2),\quad
 S_Q(1,ab_0)=\sum_{D'\mid(a,b_0,Q)}\mu(D')D' S_{Q/D'}(a/D',b_0/D').
\]
For each forward divisor \(D\mid R,\ D\mid\nu\) and digit, set \(e=(h,D)\). The remaining condition is \(D/e\mid x_R\); **it has no dependence on \(\ell\)-frequency or on a horizontal additive difference**. Write
\[
 \nu=D\nu_0,\quad h=e h_0,\quad x_R=(D/e)x_0,\quad
 R_0=R/D,\quad c_0=u R_0.
\]
The digit condition is \((h_0,D/e)=1\). The right coordinate \(x_0\) initially ranges modulo \(e R_0\) and every right residue modulo \(R_0\) occurs exactly \(e\) times. With \(K_q(t)=S_q(1,t)/\sqrt q\) and \(K_1=1\), the normalized factors are
\[
 K_u(D e\nu_0 h_0 z\bar b\bar R^2)\,
 K_{R_0}(\nu_0 h_0 x_0\bar b\bar u^2).
\]
Equivalently this is \(K_{c_0}(\nu_0 h_0 X)\) with \(X_u=(e/D)\bar b z\), \(X_{R_0}=\bar b x_0\), both CRT reductions exact. The table amplitude is \(\kappa\sqrt{D}=S/\sqrt{c_0}\). **Before any \(\ell\)-Poisson**, use
\[
 \left|\sum_{D,e}T_{D,e}\right|^4
 \le \tau(R)^{O(1)}\sum_{D,e}|T_{D,e}|^4.
\]
Thus each new positive cell, after the complete \(x_R\) average, has factor \(\kappa^4 D e\) times **normalized** \(R_0\)-average of a fourfold sum. There are only divisor-level many cells per \(R\); in sums over moving \(D\) below their decay is tracked explicitly rather than lost to an independent \(D\) count. The common-mode coefficients are independent of \(z,x_0,\ell\). Put \(J=NbH/\rho\), \(J_1=J/(D e)\), \(T_1=J_1/u\), always using a nonempty dyadic width. Collect \(m=\nu_0h_0\) with coefficients \(O_*(1)\) by divisor multiplicity. Its width is \(O_*(J_1)\), \(u\nmid m\), and \(J_1/(uR_0)=O_*(bH/(Ve))\ll1\), so the CRT record modulo \(uR_0\) is injective. The \(R_0\)-scale may be nonunit.

### 3. Nonzero short-left modes and integer u-even shifts

Use the exact \(\ell\)-Poisson from eac18ca2 §3 on each positive cell: weight \((P/u)\widehat\omega(jP/u)\), twist \(e_u(-Aj\overline{\delta_0\rho}/z)\). The absolute coefficient mass is \(O(1)\), nonzero multiples of \(u\) lie in the rapidly decaying tail. At a nonzero retained j, the nontrivial reciprocal twist supplies the \(O(\sqrt u)\) complete trace on even and odd patterns as in eac18ca2; the u-pair nonconstant operator \(K_u(mz)^2-1\) is \(\le\sqrt u\). Scales above only dilate these operators by units. To bound a witnessed u-even pairing, enforce the exact two integer relations \(m_2-m_1=u\Delta_1,\ m_4-m_3=u\Delta_2\). For each shift the CRT-padded pair coefficient vector has norm \(O_*(\sqrt{J_1})\). The odd-level operator of b4bca4ba applies inclusively to the right factors, with norm \(O_*(\sqrt{R_0(R_0,\Delta)})\), including \(\Delta=0\), since \(u\) is a right unit. In particular the full sum of shift factors is
\[
 \sum_{|\Delta|\ll_* T_1}\sqrt{(R_0,\Delta)}
 \ll_*(T_1+\sqrt{R_0}).
\]
The \(\sqrt{R_0}\) term includes exact zero (and safely also each nonzero high-divisibility spike). This follows for \(\Delta\ne0\) by divisor counting; no generic square-root trace claim for \(R_0\) is being used.

Two nonconstant \(u\) factors: tensor the local operators, Cauchy in both output coordinates including the genuine u twist, and sum both shifts absolutely. The result per \((u,R)\) is at most \(\kappa^4 D e\,uJ_1(T_1^2+R_0)\), up to divisor powers. One nonconstant factor: sum \(z\) first using its \(O(\sqrt u)\) trace; grouping \(m\) mod \(R_0\) has multiplicity \(\ll1+J_1/R_0\), so the right operators and Cauchy give \(\kappa^4 D e \sqrt u\,J_1(1+J_1/R_0)(T_1^2+R_0)\). Both constants improve the latter by \(\sqrt u\) from the exact \(\sum_{z\ne0}e_u(a/z)=-1\). Nonzero/zero factors of the shift sum include a mixed term absorbed by \(2xy\le x^2+y^2\). Divide by \(P(VH)^2\), the desired right scale per \((u,R)\), and use \(1+J_1/R_0\ll J/R\). The two and one nonconstant ratios respectively are
\[
 \frac{H}{P b\rho}+\frac{V}{P H b^3 D},\qquad
 \frac{H^2\sqrt u}{P V\rho}+\frac{\sqrt u}{P b^2}.
\]
These bounds are for the **inclusive** u-even pairing; no R-generic or R-even cutoff is imposed on the b4bca4ba operator. For exact union of the three u pairings use sum of the three witnesses minus twice the all-u-equal intersection. That intersection has \(O_*(J_1(1+T_1)^3)\) records; normalized right Kl factors have \(O_*(1)\) peak bound by Weil at \(S(1,\cdot)\), and twisted u-trace costs \(O(\sqrt u)\). Its two ratio terms are at most \(H^2/(P\sqrt u\rho^2)\) and \(\rho/(P\sqrt u H)\). No subtraction is inferred from spectral positivity.

### 4. The complete ℓ-mode, including rare large inverse divisors

The inverse Selberg identity applies to each positive cell here rather than assuming the earlier complete-norm proof for the unsplit table. Restore full smooth \(\nu_0\) temporarily: the included artificial \(\nu_0=0\) costs \(O_*(SH/(u R_0 e))\) using \(K_{c_0}(0)=\mu(c_0)/\sqrt{c_0}\). The artificial nonzero \(u\mid\nu_0\) costs \(O_*(SH(1+b/(\rho D))/(u\sqrt{R_0}e))\), from the u Ramanujan factor and the normalized pointwise right bound. These restore the smooth transform with an error already far below \(\sqrt{VH}\) uniformly before fourth comparison, even at \(R_0=1\). Rapid \(\nu\) tails are included as well.

Take the inverse divisor \(D'\mid R_0,\ D'\mid\nu_0\) (u cannot divide \(h_0 X\)). Set \(e'=(h_0,D')\), \(x_0=(D'/e')x_1\), \(\nu_0=D'\nu_1, h_0=e'h_1\),
\[
 D_1=DD',\quad e_1=ee',\quad R_1=R/D_1 .
\]
At this step take a literal integer representative of \(X\) satisfying CRT. It is divisible by \(D'/e'\), because \(X_{R_0}\equiv \bar b (D'/e')x_1\) and \(D'/e'\mid R_0\). Its quotient reduces to \(\bar b x_1\bmod R_1\) and to \((e_1/D_1)\bar b z\bmod u\). The inner Kloosterman term of the inversion is then \(S_{uR_1}(\nu_1,h_1 X_1)\) with these quotients. There is no requirement that the quotient be a unit on the right. The ratio \(\nu S/(uR)=\nu_1 S/(uR_1)\) is exact and the inverse amplitude is \(S/(uR_1)\), so reverse the smooth ordinary Poisson to the new direct table (long scale \(S\), short \(H/e_1\)). Its unit condition is \((s_0,uR_1)=1\); it is the exact inverse of this component, not an arbitrary removal of the old \((s_0,uR)=1\) gate. The two normalized densities combine to \(e_1/D_1\). Feasible \(e'\) has \((e',D/e)=1\), since \((h_0,D/e)=1\); the exact residual digit gate is \((h_1,D_1/e_1)=1\). Remove it by finite Möbius at \(f\mid D_1/e_1\); each term is a genuine smooth table with short length \(H_2=H/(e_1 f)\) and phase indexed by \(f X_1\). Empty nonzero h cells are omitted. All divisors in an exact fixed-D₁ term cost divisor level, including the choices \(D,D',e,e',f\). Triangles and divisor-normalized power inequalities are applied to the positive sums before norm estimates.

For \(j=0\) the left factor is \(O(P/u)\). Set \(C_1=N V/(\rho D_1)\). At fixed arithmetic divisors apply #585 (1) of 585-mixed-moments-off-the-zero-class.md to the full nonzero c-coordinate after dilation \(X_1\mapsto fX_1\) with multiplicity \(\le f\). The left coordinate remains a unit since \(f\mid R\) and \((u,R)=1\), so the prohibited all-zero residue never occurs. Unit denominator and arbitrary right nonunit residue gates are exactly within #585's scope. Factoring \(uR_1\) costs divisor level, and for fixed \(D_1\), \(R\) is recovered from \(R_1\). Multiply its fourth bound by \(P/N\), \(e_1/(D_1R_1)\), and \(f\). Relative to the total target \(NP(V/\rho)(VH)^2\), this gives
\[
 \ll_*\frac{1}{b^2D_1^2e_1f}
       +\frac{V\rho/N}{b^4 D_1 e_1 f}.
\]
The first series converges and the second is harmonic. The #585 use is genuine regardless of the size of the inverse divisor or of the artificial small modulus \(R_1\). It requires no displacement of any caps or initial unit conditions.

### 5. Separate new zero additive shift: small and large inverse divisors

This is a positive estimate for \(F_{0,D,e}^2\), where \(F_{0,D,e}\) denotes the normalized \(x_0\) average of \(|T_{D,e}|^2\) including the initial gate density \(e/D\). This statement is not used to infer a signed removal in §3: that proof directly includes the whole right \(x_0\) coordinate. Before squaring \(F_0\), use the positive inverse-cell comparison of §4, so the corresponding density is **squared**, \((e_1/D_1)^2\). To treat the possible nonunit \(f\) at \(R_1\), fix \(g=(f,R_1)\mid f\), \(E=D_1 g\), \(R_2=R/E\). The map \(x_1\mapsto(f/g)x_1\bmod R_2\) sends normalized right counting measure to the normalized uniform measure; the new left u-coordinate is a unit dilation of \(z\). The denominator requirement is \((s_0,uR_2)=1\) and \((s_0,g)=1\), the latter a fixed common exclusion. \((u,R_2)=1\) is unchanged. Fix the profile \(g\) before using estimates with moving right level; it adds at most divisor level per \(D_1\).

If \(D_1\ge B=A^{.025}\), apply Jensen on the complete right coordinate and enlarge the short left strip by injectivity only in the resulting positive sum. #585 applies with scale \(C_2=NR_2\) as above. Dividing by the same total target gives
\[
 \ll_*\frac{N/P}{b^2D_1^2 E f^2}
       +\frac{V\rho/P}{b^4D_1^2 f^2}.
\]
As \(E\ge D_1\), summing gives \((N/P)B^{-2}+(V\rho/P)B^{-1}\), with no treatment of \(D_1\) as a fixed sparse divisor conditioned on R.

If \(D_1<B\), set \(\widetilde\rho=S/R_2=\rho E/b\). The reduced table has effective lengths \(S,H_2,R_2\), with \(H_2\widetilde\rho\le H\rho E\ll N\) since \(E\le D_1^2\). The proof of (8) in 4c805874 requires this inequality, not \(\widetilde\rho\ge1\). In detail its off-diagonal nonzero \(R_2\mid\Delta\) forces \(v\ll H_2\widetilde\rho/(\alpha\beta)<u\), so the remaining u-gate is still precisely \((u,Q)=1\). The new fixed \(g\)-denominator exclusion and actual right units stay in the coefficient tables at each \(R_2\); nonzero \(\Delta\) still recovers moving \(R_2\) at divisor level. The old untruncated column averaged factorial device in eac18ca2 §2 still applies. The exact rational diagonal ratio is at most \((b^2D_1^2 E f^2)^{-1}\), and the off-diagonal ratio is
\[
 \ll_* \frac{\rho}{NP V b^2D_1^2 f^2}
  \left(N^2+\frac{V^2 H\rho E}{b^3 e_1 f}\right)
  \left(1+\frac{H^2\rho E}{V(e_1 f)^2}\right).
\]
Here the second parenthesis was enlarged by dropping \(1/b\), harmless since \(b\ge1\). Use \(E/(e_1 f)\le D_1\), \(E/(e_1 f)^2\le D_1\). The series is at most
\[
 \frac{N\rho}{PV}+
 \frac{NH^2\rho^2}{PV^2}+
 \frac{VH\rho^2}{NP}+
 \frac{B H^3\rho^3}{NP}
\]
up to divisor/log losses; only the last term pays the full count up to B. This is independent of any previous right differences, including original \(\mu=0\).

### 6. Budgets and exact limitation

At the right target a ratio enters original \(W_\rho\) after its square root times \(H/(\sqrt{V F}\rho^2)\). The exact enclosing frame is \(q\in[.5624,.5625], n\in[.28995,.29005], p\in[.262265,.26306]\) with \(\sigma=q-p, f_{\rm scale}=n-p,h=2q+n-p-1\), and \(0\le\log_A\rho\le f_{\rm scale}\). Worst \(W_\rho\) exponents (before arbitrarily small logarithmic or fixed-power losses) are:

| Right component | Worst normalized \(W_\rho\) exponents |
|---|---|
| Complete \(\ell\)-mode | \(-.011225,-.0061325\) |
| New zero shift, \(D_1\ge B\) | \(-.0223325,-.00474\) |
| New zero shift, \(D_1<B\) | diagonal \(-.011225\); off-diagonal \(-.14745,-.1447825,-.0608725,-.045705\) |
| u-even two adjoints | \(-.065965,-.0686325\) |
| u-even one adjoint | \(-.0671775,-.069845\) |
| all-u-equal witness correction | \(-.062085,-.2912375\) |

The previous sampled \(W_\rho\) Cauchy and its final harmonic \(\rho\) sum are unchanged. For **each new positive odd-level cell** the remaining signed part consists of the nonzero \(\ell\) modes at u-scales which do **not** admit any even pairing. Its Kloosterman coefficients are the actual smooth short divisor convolution; the odd local operator does not alone estimate this multi-shift u/R covariance. There is no asserted transfer of the old primal determinant/denominator masks into these cells.

Finite checker `python -B collab/dot/check_first_box_type_i_selberg_odd_r.py`: 7,438 exact cyclotomic Selberg/inverse checks, 556 exact mask fibers, 17,648 forward and 32,272 inverse CRT lift records, then 16 rational endpoint evaluations. Finite tests certify identities and corner arithmetic, not analytic norms.
