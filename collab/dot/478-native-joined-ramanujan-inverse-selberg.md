# #478: the joined Ramanujan return and the exact inverse-Selberg obstruction

**Structural identity, not a signed estimate.** Start at the clean unraised same-sign holomorphic, primitive-z and incoming divisor-one double return of [the original rotated determinant](478-relative-primitive-double-return-rotated-determinant.md) and [its true original D-unit restoration](478-relative-rotated-full-D-unit-neutral-factors.md), taking the actual neutral denominator \(b=1\) and an unchanged smooth incoming C dyad. Keep \(Q=rp,\ T=t_1t_2,\ N=QT,\ R'=rt_1,\ P=pt_1\), with all four true primes distinct and prime to the fixed A and the original signed nonzero k. The literal h wave is \(K_Q(u)=\sum_h\omega_H(h)e_Q(-\epsilon h u)\) with its sole factor \(1/Q\) and \((u,Q)=1\). The real h and signed k weights, old/axis restorations and actual smooth real dyads are not reset here.

## 1. Actual phase assumptions from the n-fixed return

In the b=1 source \(C>0\), \(n=t_2x\), \(n_1=n+\epsilon k C\), \(D_0=(n\xi-A)/C\), and \(D_1=D_0+\epsilon k\xi\). The true conditions are \((n,C)=1,\ t_1\mid n_1,\ p\mid n+uD_0,\ r\mid n_1+uD_1\). They force \(n\ne0,\ p\nmid n,\ t_1\nmid n,\ r\nmid n_1\). In particular \(c=r|n|\) is prime to P; it may share extra r or \(t_2\) powers with N. Let \(s=\operatorname{sgn}(n)\) and \(\tau=n\overline{\epsilon k}_r\). The determinant and the r gate are together exactly
\[
 (C+\tau,c)=1,\qquad
 D_0\equiv-A\,\overline{C+\tau}-n\bar u_r\pmod c.
\]
Indeed modulo n this is the original determinant. At \(r^{v_r(n)+1}\), \(\epsilon k(C+\tau)\equiv n_1\), and
\((n+uD_0)n_1+\epsilon A u k=n(n_1+uD_1)\); the r gate is precisely vanishing of this integer before division by n. The t₁ and p constraints are respectively \(C\equiv-\epsilon n\bar k\bmod t_1\) and \(D_0\equiv-n\bar u\bmod p\). These formulas require no \((n,uk)=1\) or \((n,A)=1\) condition.

Keep m,v in their original positive real integrals. The literal phase from the two original negative Fourier arguments is
\[
 e\!\left(\frac{m n/N+A v/(Qn)}{C}+\frac{vD_0}{Q n}\right).
\]
The true C,D periods are \(ct_1,cp\). Full D Fourier inversion fixes the signed dual label \(\gamma=s v\) at positive integer \(v\), canceling the \(1/(cp)\) once; the C dual label is \(\beta\) with forward Fourier phase \(-\beta C/(ct_1)\). Using \(C+\tau\) as the c-root gives
\[
 S_c(\beta,-s A v\overline P),\qquad
 e_{R'}(-s\epsilon\beta\bar k),\qquad e_Q(-v\bar u)
\]
as the Kloosterman and the two literal exterior phases. For example \(\tau=n\overline{\epsilon k}_r\) and the external t₁ class supply the r and t₁ factors of the left phase; the \(n\bar u_r\) shift and the external p class supply the r and p factors of the right phase. The actual geodesic is \(c\sqrt P\), \(\infty,W_P\infty\) at level N. The two phases of the remaining C integral are exactly \(e((m n/N+A v/(Q n))/C-\beta C/(ct_1))\) with the original \(J_{\kappa-1}(4\pi\sqrt{A m v}/(Q C\sqrt T))\) and original compact incoming C cut. Its ordinary scaled frequency is O(1); no small-argument projection or Weber extension is used.

Only \(\operatorname{sgn}\beta=-s\) is same sign. Reflect both indices and rename the positive left label \(\beta\); then its exterior phase is \(e_{R'}(+\epsilon\beta\bar k)\), and the right phase is still \(e_Q(-v\bar u)\). These are the exact phases assumed below. The all-label derivation is independently checked in [the n-fixed finite test](check_478_native_n_fixed_all_label.js).

## 2. The Hecke joins are optional and exact only with all divisors

For all-new at the actual level N and actual \(N\)-unit indices, write the right exact-divisor eigenphase \(\varepsilon_f(\widetilde P)\), \(\widetilde P=pt_1\), outside the good Hecke product. The same algebra holds in a full orthonormal basis diagonalized at all good primes when both Fourier indices are N-units: at either actual cusp, \(\rho_f(j)=\rho_f(1)\lambda_f(j)\) in normalized coefficient conventions for \(j\) prime to N, with that cusp's actual base Fourier coefficient and no assignment of a newform Atkin–Lehner sign on old vectors. An all-new projection is not the full mixed Petersson formula, and nothing in this note replaces one by the other.

One exact order of the joins is
\[
 \lambda(A)\lambda(v)\lambda(\beta)
 =\sum_{a\mid (A,v)}\ \sum_{b\mid(\beta,(A/a)(v/a))}
  \lambda\!\left(\frac{A\beta v}{a^2b^2}\right).
\]
If \(b_0=(b,A/a)\), \(b_1=b/b_0\), then \(a b_1\mid v,\ b\mid\beta\) and the right joined index is \(A_{\rm eff}\beta' v'\) with \(A_{\rm eff}=A/(a b_0),\ \beta'=\beta/b,\ v'=v/(a b_1)\). All divisor/gcd choices must be kept along with their rescaled Fourier and phase weights. The local calculation next is for the leading \(a=b=1\) row; it does not pay the other Hecke divisor terms. In any later use apply the real Fourier kernel and Poisson periods to the actual modified arithmetic phase, not to the original lengths by analogy.

## 3. First coupled Poisson, including all common fixed-index powers

Fix true primes \(Q=rp,\ R'=rt_1,\ P=pt_1\) and signs \(\epsilon,k,u\), with true k,u units as in the chart. The raw c is a multiple of \(rt_2\) and prime to P, and the geodesic is \(c\sqrt P\). For a single test \(\Phi(\beta/B,v/V;c)\) (including the actual compact smooth profiles and Bessel, prior to this Poisson), the joined Kloosterman is \(S_c(1,A\beta v\overline P)\). Open its root \(w\bmod c\). The two actual periods in \(\beta,v\) are \(t_1 c,p c\). Use *positive residue-lock labels* \(a,b\) with full test \(\widehat\Phi(-aB/(t_1c),-bV/(pc);c)\); these signs match the forward Fourier convention. Put
\[
 a_0=a-\epsilon(c/r)\bar k_{R'},\qquad
 b_0=b+(c/r)\bar u_Q .
\]
The exact finite inner sum is
\[
 \sum_{w\bmod c}^{*} e_c(w)
 \sum_{\substack{v\bmod pc\\ t_1 A v\overline{P w}\equiv a_0\ (t_1c)}}
 e_{pc}(-b_0 v).
 \tag{1}
\]
The first complete \(\beta\) sum has already contributed \(t_1c\). For \(g=(A,c)\), write \(c_1=c/g\), \(A_1=A/g\). The v residue condition in (1) requires \(t_1g\mid a_0\), and then defines one class mod \(c_1\). There are \(pg\) lifts mod pc; their sum vanishes unless \(pg\mid b_0\) and otherwise contributes exactly \(pg\). Thus the physical amplitude before the remaining root sum, including both Poisson denominators but not the geodesic factor, is
\[
 \frac{BV}{(t_1c)(pc)}(t_1c)(pg)=\frac{g BV}{c}.
 \tag{2}
\]
There is neither a BV amplitude nor a second \(1/c\) factor here. Taking \(a_0=t_1g a_1,\ b_0=pg b_1\), the residual root sum is
\[
 c_c(1-gP a_1 b_1\overline{A_1}_{c_1}).
\]
The product by g makes any lift of \(\overline{A_1}\) equivalent. If some prime shared by A,c occurs to exponent at least two in c, the Ramanujan argument is a unit there, and this entire term vanishes; otherwise g is squarefree and unitary in c. In that latter case the root sum is precisely
\[
 \mu(g)c_{c_1}(A_1-gP a_1b_1)
 =\mu(g)c_{c_1}((A-a_0 b_0)/g).
\]
In particular on the genuine \((A,c)=1\) branch the amplitude is \(BV/c\) and the exact Ramanujan sign/argument is \(c_c(A-a_0b_0)\), with \(t_1\mid a_0,\ p\mid b_0\). The modulus can contain arbitrary repeated r,t₂ powers when A is a unit there; these formulas did not use \((x,rt_2)=1\).

## 4. The large-divisor obstruction is exact inverse Selberg

On the unit branch expand \(c_c(A-a_0b_0)=\sum_{d\mid c}\mu(c/d)d\,1_{a_0b_0\equiv A(d)}\), writing \(m=c/d\). For each divisor d, the two *second* Poissons on \(a_0,b_0\) have periods \(dt_1,dp\). Their local d-roots form the single hyperbola of determinant \(A\) with invertible coordinate; the exact factor is \(S_d(\ell,A j\overline P)\). The two Fourier arguments now invert the literal prior joint test into
\[
 \Phi(m\ell/B,m j/V;c).
\]
This follows by the two Fourier inversions of the original signed negative hats, not by independent hard apertures. The real shift phases are precisely \(e_{R'}(\epsilon m\ell \bar k)\), \(e_Q(-m j\bar u)\). The second prefactor \(c^2/(BV d^2)\) multiplied by \(BV/c\), the raw \(1/(c\sqrt P)\), and d from Ramanujan unfolding produces precisely \(1/(d\sqrt P)\), with its actual \(\mu(m)\). The Bessel argument at \(\beta=m\ell,\ v=m j\) is unchanged when passing from c to d. At m=1 the two exterior phases, joint real profile and original bilinear mixed Kloosterman \(S_c(\beta,A v\bar P)\) are **exactly reconstructed**, with no small factor. This holds on the original positive \(\beta,v\) dyads; \(\ell=0,j=0\) second inversion are identically absent by literal positive support, not a tail bound.

Equivalently, at each fixed c with A-unit, the identity is the inverse Selberg formula
\[
 S_c(1,A\beta v\overline P)
 =\sum_{m\mid(\beta,v,c)}\mu(m)m\,
 S_{c/m}(\beta/m,A(v/m)\overline P).
 \tag{3}
\]
When g is squarefree unitary, apply the same relation at \(c_1\) with second fixed multiplier \(A_1\overline{P g}\) and outer \(\mu(g)\); the second prefactor is \(1/(g d\sqrt P)\) for \(d\mid c_1\), with \(m=c_1/d\) and \(\beta=m\ell,v=m j\). When a shared A-prime is repeated in c, the whole joined coefficient is zero. These checks correspond also to the CRT factorization of the joined Kloosterman. The primitive/full-space distinction in §2 remains separate, as do all other join divisors.

Thus using the signs \(\mu(m)\) can be productive only with genuine cancellation coupling the largest d to a different term; bounding small d in isolation does not touch the exact m=1 original bilinear packet. The actual ordinary positive size of the initial Ramanujan rectangle, even using an average gcd/Ramanujan size of subpower, is critical: \(B\asymp G S^2,V\asymp S^3,c\asymp S^2X_0\), first dual apertures \(C_*,X_0\) with product \(A\), and actual t₁,p residues cost \(1/S^2\). Together with the native physical exterior the basic power is zero. This is an obstruction to the proposed direct Ramanujan saving, not a lower bound for the signed trace or an assertion about independent cross-correlation.

[The joined-return checker](check_478_native_joined_ramanujan.js) verifies 1,344 actual residue sums (432 unit-A passes, 192 unitary squarefree shared passes, 192 repeated shared zeros, and 264+264 first/second lift holes), 3,360 inverse-Selberg instances and 3,584 local two-Hecke identities. No old/new projection or absolute-only error is promoted into an original estimate.
