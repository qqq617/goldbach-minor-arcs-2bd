# First-box 56: all repeated right primes in a native signed digit-band covariance

This is an independent comparison of the original **signed** nonzero \(m\)-Poisson contribution, not of the original sum of absolute values by physical row. It restarts from the exact original source (1) of [the pre-absolute comparison](2026-12-17-first-box-pre-abs-double-centered-determinant.md), after the original mean and mixed compensations. It handles all repeated right primes in a new positive digit-band second moment. The genuinely four-distinct covariance remains open. In particular this does not imply a dense signed bound, D8, or any transfer of older row-local masks.

## 1. Exact simultaneous residue and common digit weight

Retain true \(u,d\asymp N\), \(p,r\asymp S\), \(u\ne d,\ p\ne r\), original row and prime weights, \(\ell\asymp P\), \(u-d=g\ell\) in either exact orientation. We use \(F=N/P,\ C=NS,\ MN\asymp_{\log} A,\ H\asymp_{\log} P S^2/M\). True primes in each role are those allowed in [517 §2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md), coprime to \(A\), and \(P\ll N\ll S\). Put \(t=u\equiv d\pmod\ell\), represented in the unit classes of the actual \(\ell\). For each genuine term let \(m_0\) be its actual complete \(m\)-class, with
\[
     m_0\equiv A\bar t\pmod\ell,\qquad
     m_0\equiv A\bar u\pmod p,\qquad
     m_0\equiv A\bar d\pmod r .
 \tag{1}
\]
Thus the phase is exactly \(e(k m_0/(\ell p r))\). This includes the original real phase of 517, rather than dropping it or replacing it by a fresh center.

Extract \(M/(P S^2)\) as in the pre-absolute comparison. Restrict the original \(k\ne0\) to one real smooth band \(|k|\asymp K\), \(1\le K\le H A^{\epsilon_0}\), with either sign and with arbitrary-power tails in the original \(m\)-Poisson cap. At fixed band the remaining prefactor is smooth in \(u/N,\ell/P,p/S,r/S,k/K\), with uniform common derivative bounds up to the permitted small-power tail loss. Separate these real modes *before* Cauchy. For a single fixed mode write its common scalar digit weight as \(c_k\) and put the other coefficients into \(a_{\ell,u,d,p,r}\), independent of \(k\). Any original allowed nonsmooth gates on the rows remain exactly there. The estimate below is uniform for bounded-log coefficients of this form; it does not smooth any original prime coefficient.

For clarity the comparison here uses unmasked real \(k\)-bands. The smooth band partition can take both signs separately, with finitely many dyadic scales and a compact normalized real support away from zero in each mode. No row-dependent \((k,A(u-d))\) predicate is imposed inside it, and no exact prior low-\(|k|\) restriction is used to transfer this covariance result. One could compare such cuts only after a new compatible separation. In this comparison the original \(k=0\) is absent by the actual band support.

Write
\[
 F_{\ell,t}(k)=
 \sum_{\substack{u,d\equiv t\ (\ell),\ u\ne d\\p,r\ {\rm actual},\ p\ne r}}
       a_{\ell,u,d,p,r}\ e(k m_0/(\ell p r)).
\]
Choose one common nonnegative \(W(k/K)\), smooth compact, zero in a neighborhood of zero, and \(W\ge1\) on the support of \(c_k\). Cauchy on the actual \((\ell,t,k)\) set gives
\[
 \left|\sum_{\ell,t,k}c_k F_{\ell,t}(k)\right|^2
       \ll A^\epsilon P^2K\,\mathcal V_K,\qquad
 \mathcal V_K=\sum_{\ell,t,k}W(k/K)|F_{\ell,t}(k)|^2.
 \tag{2}
\]
There are at most \(O(P^2 K)\) scalar slots. Thus a strict power bound relative to \(N^4 S^4/(P^2K)\) in (2) suffices in this signed comparison. The actual \(\ell\) factor support can remain in \(a\); only the crude label bound \(O(P)\) is used for it.

## 2. Exactly one shared right prime

When opening (2), if the two right pairs share exactly one prime, rename that prime \(p\) in both copies; the other primes are \(r,r'\) and are distinct from one another and from \(p\). If the shared prime occurs in the other ordered position in either copy, exchange that copy's two pairs \((u,p),(d,r)\), or \((u',p),(d',r')\). This is just bijective renaming inside (1), and reverses the copy's orientation and relabels any coefficients without changing the class \(m_0\). It does not require the weights to be symmetric. Thus we may use \(u,u'\) for the actual left labels attached to the shared \(p\). All \(u,d,u',d'\) remain genuine primes in the common \(t\) class.

The exact product phase in (2) is
\[
   e(k w_0/L),\qquad L=\ell p r r',\qquad
   w_0\equiv m_0r'-m_0'r\pmod L .
\]
Its four simultaneous residue equations are
\[
 \begin{array}{rlrl}
 t w_0&\equiv A(r'-r)& &(\ell),\\
 d w_0&\equiv A r'&& (r),\\
 d' w_0&\equiv -A r&& (r'),\\
 u u' w_0&\equiv A(r'u'-r u)&& (p).
 \end{array}                                                     \tag{3}
\]
Indeed at \(p\), \(w_0\equiv A(r'/u-r/u')\), and the opposite-copy conjugation has already been used. The first three equations use only labels other than the shared \(p\), and each left factor there is a unit in its own modulus.

Smooth Poisson on the original integer \(k\) gives exactly
\[
 \sum_{k\in\mathbb Z}W(k/K)e(k w_0/L)
      =K\sum_{\substack{w\in\mathbb Z\\w\equiv w_0\ (L)}}
                  \widehat W(-K w/L).
 \tag{4}
\]
There is no missing scalar to add: \(W(0)=0\) in the original band, so writing the full integer sum preserves the omitted original zero. The Fourier tails are uniform on actual \(L\asymp P S^3\). Fix the other labels \((\ell,t,u,d,u',d',r,r')\) before summing in \(p\). The first three congruences give one progression for \(w\) modulo \(\ell r r'\asymp P S^2\) by the CRT on its three coprime factors. On \(|w|\ll 2^j PS^3/K\) for each \(j\ge0\) it has \(O(1+2^j S/K)=O(2^j S/K)\) representatives, both signs. The resulting constant is independent of \(p\). For each representative, the condition (3) needs
\[
                     p\mid w u u'-A(r'u'-r u).
\]
If \(u\ne u'\), this is a nonzero integer: zero would imply \(u\mid A r'u'\), impossible for the actual distinct true primes and \(u\nmid A\), \(r'>u\). Thus there are only divisor-level many eligible true shared \(p\), for polynomial-size \(w\). At arbitrary far tails use the rapid decay of \(\widehat W\) and the polynomial count of uncompleted labels, so no divisor bound for super-polynomial representatives is required. Also \(w=0\) is impossible under the \(r\)-congruence with \(r\ne r'\), though the upper bound could include it. Multiplying the progression count by \(K\) and summing its weighted tails gives \(\ll A^\epsilon S\) uniformly in the retained other labels. This is after actual \(k\)-averaging, not a raw pointwise bound at a fixed digit. There is no second sum over \(p\) after its divisor recovery.

There are \(\ll P^2 F^4 S^2\) choices of these remaining labels. Therefore this exactly-one-shared part with \(u\ne u'\) contributes at most
\[
               A^\epsilon P^2 F^4 S^3 .
\]
For \(u=u'\), use the raw bound: there are only \(O(F^3)\) choices of the left labels at a fixed \(\ell,t\). Taking the \(p,r,r',k\) counts gives \(\ll A^\epsilon P^2 F^3 S^3 K\) for that subcase. This covers every orientation of the shared right prime without a need to estimate any zero divisor in (4).

## 3. Two shared primes and the precise remaining comparison

If both right primes are shared, their unordered pair fixes the two right labels of the second copy up to its two assignments. The raw bound is \(\ll A^\epsilon P^2 F^4 S^2 K\). These and the exactly-one-shared classes above form a disjoint union. The positive total \(\mathcal V_K\) is their signed sum plus the genuinely four-distinct right-label contribution. The absolute magnitudes of the shared-right parts, divided by the second-moment target \(N^4 S^4/(P^2K)\), are bounded by
\[
             A^\epsilon\left(\frac K S+
                      \frac{K^2}{FS}+\frac{K^2}{S^2}\right)
               \qquad (N=PF).
 \tag{5}
\]
At the actual enclosing [first-box corners](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/534-the-unique-short-direction-in-the-first-box.md), \(K\le H A^{o(1)}\), the three maxima in that order are
\[
 h-\sigma=z+q-1\le-.14745,\qquad
 2h-f-\sigma=z+3q-2\le-.02245,\qquad
 2(h-\sigma)\le-.29490.
\]
Thus all shared-right terms have strict power savings. This statement is in the **squared normalization of (2)**. It does not show that the four-distinct contribution is small or positive by itself, and it does not give a saving for the original row-absolute norm. In that remaining four-distinct case the other CRT residues contain the other prime products: the fixed progression independent of the shared prime used in §2 no longer exists. No bound for those terms is inferred from this proof.

[Exact finite shared-right phase, divisor and exponent audit](check-first-box-shared-right-digit-band.py).
