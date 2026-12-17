# #478 widened disjoint address energy: full projective matching with both neutral rows preserved

Use [the exact widened u norm](2026-12-17-478-native-holo-uncut-common-two-address-widen-u.md) and its already paid overlap profiles. This is a further strictly paid replacement **inside those signed disjoint expansions**. It gives the complete finite projective cross-correlation relevant to an orbit method; it does not estimate that orbit sum or the genuine remaining signed energy. Keep the original scope, all actual real Fourier modes, prime colors, nonzero signed address shift and two original neutral-prime tags. As in the widened norm, write \(w_u=W(u/S)\ge0\), \(\mathcal W=\sum_u w_u=S\widehat W(0)\); this W is the band-limited Schwartz weight, not the integer address form \(W(i)\).

## 1. Projective marginals are strictly small in the same actual energy

For a digit prime \(p_*\) and true address k let \(x_k=-b W(k)/(\delta J(k))\in\mathbb P^1(\mathbb F_{p_*})\), assigning infinity when \(p_*\mid J(k)\). The two integers cannot both vanish modulo a true prime, by \(h_2J(k)-\varkappa W(k)=A_b\). In the disjoint expansions retain the genuine support \(W(k),J(k)\ne0\) in integers (both original address arrays vanish on either exact zero, independent of u and digit labels). The exact former centre is
\[
 c_p(u,x)=1_{x\in\mathbb F_p^\times}(1_{x=u\bmod p}-1/p),\qquad
 a_p(u):=\sum_{x\in\mathbb P^1(\mathbb F_p)}c_p(u,x)=1/p-1_{p\mid u}.
\]
In this note subscripts \(p,q\) on \(c,D,a\) denote the **two distinct digit primes** of one widened energy term; call their two actual neutral primes \(t_1,t_2\). They are disjoint from the digit prime color in that specific energy. Define \(D(x,y)=\sum_u w_u c_p(u,x)c_q(u,y)\). Let \(P_q\) be averaging in the q-projective variable, and similarly \(P_p\). From exact single-prime band-limited uniformity,
\[
 P_q D(x,y)=-\frac1{q+1}\sum_{q\mid u}w_u c_p(u,x),\qquad
 P_pP_qD(x,y)=\frac{\sum_{pq\mid u}w_u-\mathcal W/(pq)}{(p+1)(q+1)} .
\]
The second has \(O((pq)^{-1})\) size, since \(p,q\asymp S\). Both sums retain the complete original w weight.

To see why these are paid with the true prime arrays still present, at any fixed exterior determinant/address pair first retain the two original nonzero neutral carriers. For \(P_q D\), write \(u=q n\). For \(|n|\ll A^\epsilon\) and the opposite address with neutral prime \(t_1\), \(V_u(i)=0\) is impossible: \(t_1\mid W(i)\), \(t_1\nmid\delta J(i)\), and \(t_1\nmid qn\) for \(0<|n|<t_1\); at n=0 use \(bW(i)\ne0\). For each fixed q,n the sum over the active p-primes reads p from this nonzero carrier; the passive p-primes sum with \(1/p\). Thus the positive absolute envelope is \(O_*(1)\) per address pair after the actual \(1/(q+1)\) and smooth \(\sum_n|w_{qn}|=O(1)\). Tails in n cost arbitrarily little by Schwartz decay and polynomial caps before using any divisor estimate. The \(P_pD\) estimate is symmetric. The doubly averaged expression has total digit-prime mass \(O(1)\) directly. These are not replacing the prime-divisor residue arrays by smooth densities.

In the full energy, fix its initial neutral prime and nonzero W multiple, then nonzero \(\varkappa\), recover \((h_2,J)\) by factoring nonzero \(A_b+\varkappa W\), and read the second neutral prime from its nonzero shifted W. The actual address shift kernel has \(\ell^1=O(1)\); both neutral carrier weights and real modes are unchanged. Thus any of these absolute corrections costs \(O_*(W_0B_\varkappa)\) on the left and \(O_*(P W_0B_\varkappa)\) on the right, gaining \(1/S\) versus the respective trivial widened-energy scales. Pairing with the other full trivial energy costs at most \(A^{.001492+o(1)}\sqrt{S^{-1}}\) in the native normalization, so is strictly small. Use exact subtraction on the signed disjoint expansion, \(D=(1-P_p)(1-P_q)D+P_pD+P_qD-P_pP_qD\), not positivity of the masked disjoint terms.

## 2. The literal full projective matching and its own correction

Put \(D_{u,p}(x)=1_{x=u\bmod p}-1/(p+1)\) (u is a finite projective input) and \(A_p^{\rm ax}(x)=1_{x=0}+1_{x=\infty}-2/(p+1)\). Exact local projection gives
\[
 (1-P_p)c_p(u,x)=1_{p\nmid u}D_{u,p}(x)+p^{-1}A_p^{\rm ax}(x).
\]
Using the exact band-limited single-prime sums on the unit u residues gives
\[
 (1-P_p)(1-P_q)D(x,y)=
   \sum_{(u,pq)=1} w_u D_{u,p}(x)D_{u,q}(y)
   -\frac{\mathcal W}{pq}A_p^{\rm ax}(x)A_q^{\rm ax}(y).
\]
For example \(\sum_{p\nmid u}w_uD_{u,p}(x)=-(\mathcal W/p)A_p^{\rm ax}(x)\); the two mixed axis terms and the both-axis term give the displayed negative sign. At a fixed nonzero actual W and J, the axis \(x=0,\infty\) reads the true prime from W or J, respectively; all other terms have size \(2/(p+1)\). Thus each \(\sum_p |A_p^{\rm ax}|\ll_*\), and the axis correction is \(O_*(1/S)\) per actual address pair. To add back \(p\mid u\) and \(q\mid u\) in the remaining matching, use their absolute union. On \(u=p n\), the p factor is \(1_{x=0}-1/(p+1)\); read p from nonzero W or reimburse \(1/(p+1)\). For each fixed p,n the opposite true q factor is bounded by divisor recovery from nonzero opposite \(V_{pn}\), or its \(1/(q+1)\). The same disjoint neutral-prime zero argument of §1 applies, and the complete n tails are harmless. This costs \(O_*(1)\) per address pair; the q-multiple contribution is identical with roles exchanged. All these corrections have the same strict normalization as above.

Accordingly the remaining signed energy may use
\[
 \widetilde D_{p,q}(x,y)=\sum_{u\in\mathbb Z}w_uD_{u,p}(x)D_{u,q}(y),
 \qquad x\in\mathbb P^1(\mathbb F_p),\ y\in\mathbb P^1(\mathbb F_q),
\]
with both projective means exactly zero, all the actual neutral/arch weights unchanged and \(x,y\) still the true address roots. As a complete finite matrix it has ordinary \(\ell^2\)-operator norm \(O(1)\): before projecting both means, the nonnegative matrix \(\sum_{u\mapsto(x,y)}w_u\) has row and column sums \(O(1)\) by the single-prime sums. Its squared Frobenius norm is \(O(S)\): expand over u,v using the identity below at the identity permutation; the simultaneous residue equality contribution is \(O(S)\) from the full \(pq\) period and Schwartz weight, and the remaining constant term is \(O(1)\). These finite bounds alone do not control the arithmetic energy.

## 3. Exact finite cross-orbit correlation, with both neutral rows

If a relative row transformation \(T_\gamma\) acts on the projective coordinates at the four primes (with the corresponding fixed \(-b/\delta\) change of coordinate), the exact local contraction is
\[
 \sum_{x\in\mathbb P^1(\mathbb F_p)}
     D_{u,p}(x)D_{v,p}(T_\gamma x)
  =1_{T_\gamma(u)=v}-1/(p+1).
\]
At either neutral prime the true line is the same coordinate 0, since its W entry vanishes and its J entry is a unit. Therefore the complete comparison for the finite weight including both neutral tags is exactly
\[
 1_{T_{\gamma,t_1}(0)=0}\,1_{T_{\gamma,t_2}(0)=0}\!
 \sum_{u,v}w_u w_v
   \left(1_{T_{\gamma,p}(u)=v}-\frac1{p+1}\right)
   \left(1_{T_{\gamma,q}(u)=v}-\frac1{q+1}\right).
\]
This is a complete finite product including the paired prime characters, not an assertion that the actual determinant-orbit measures or geometric arch weights can be replaced by the uniformly completed ones.

For a useful exact baseline, in either single-prime factor the uncentered incidence sum is \(\mathcal W^2 p^{-1}(1-\epsilon_p/p)\), where \(\epsilon_p=1\) if \(T_{\gamma,p}\) has a finite pole and 0 otherwise. This is the exact complete single residue uniformity in u and v. Consequently the final factor is the genuine joint weighted Mobius incidence minus \(\mathcal W^2/((p+1)(q+1))\), up to a uniform \(O(S^{-1})\) correction from these explicit single-prime densities. No relative cancellation of that joint incidence or aggregation over real admissible transforms follows merely from the formulas.

[Exact finite matching and exponent checker](check_478_uncut_common_two_address_projective.py).
