# True XY comparison: a short unit completion-frequency slice

This is a scoped estimate on the other branch's same enlarged positive square, formulas (219′)–(220′) of [075bb8a7](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/075bb8a7c5e6c98899e6d36315abfe7df70d53cd). It is not a transfer to the direct \(E\) chart, the older true-\(c\) comparison, or distinct-eight \(D_8\). All unit and right-prime conditions of (218′) are retained. In the unit part of (219′), the signed portion
\[
 0<|j|\le A^{.299},\qquad (Wj,ust)=1
\]
has relative size \(O(A^{-.0005})\) in the original squared budget \(N^2R^3\) at the stated first-box scales, up to an arbitrarily small predetermined loss from the dyadic partitions and archimedean cutoffs. Using \(A^{.295}\) gives more slack, with exponent \(<-.0041\) before those losses. The range above this slice remains open.

Let \(Q=st,\ q_*=ust,\ m=\ell q_*,\ W=ht-h's,\ J_*=R^3/F,\ K_*=RH\), with the original active g-block of size \(G\lesssim F=N/B\). Use exactly the common hats and primes in (219′). No arbitrary \(j\)-mask depending on \(\ell\) or \(W\) is asserted.

## 1. A two-\(\ell^2\) version of the unit-level #295 input

In [295(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/295-two-cusp-product.md), suppose \((mn,rs)=1\) throughout the two frequency columns and keep \((a,rs)=1\). Then \(\sqrt M\,\|\beta\|_2\) can be replaced by \(\|\alpha\|_2\|\beta\|_2\); the other factors are identical.

Indeed in the two Selberg transformations of that proof, its \(d_a=(a,d)\), \(d_0=d/d_a\), \(v\mid a/d_a\) and integer \(vj=(m/d)(n/d_0)\) have the same support. The unit condition gives its \(\kappa=(s,dv)=1\), so the resulting level is still \(rs\). For fixed \(d_a,d_0,v\), divisor-level multiplicity of \(vj\) gives
\[
 \|c\|_2^2\ll A^\epsilon
      \left(\sum_{d_a d_0\mid m}|\alpha_m|^2\right)
      \left(\sum_{d_0\mid n}|\beta_n|^2\right).
\]
Apply the same two-cusp spectral estimate to this product column and the fixed index, retaining their spectral weights and geometric test. The loss in the two divisor sums after Cauchy in \(d_0\) is at most \(A^\epsilon\) times the product of the two original norms, since each individual \(m\) or \(n\) permits only divisor-many \(d_0\)'s. Finally \(d_a,v\) are divisors of the fixed \(a\). Neither \(d_0\) nor \(m,n\) need be coprime to \(a\). This strengthens only the true unit sector, not arbitrary frequencies.

## 2. Preserve the completed g-average as a coefficient

Fix \(u,s,t\) first and define
\[
 \gamma_j=G^{-1}\sum_{g\in\mathbb Z} w_3(g/G)e_u(gj\bar Q).
\]
This is exactly (219′), after extracting the factor \(G\). It is independent of \(W,\ell\), bounded uniformly, and \(u\)-periodic. Since \(G\ll u\), the \(g\)'s on the fixed smooth compact dyadic window represent distinct residues for sufficiently large \(A\). Complete Parseval gives
\[
 \sum_{j\bmod u}|\gamma_j|^2=\frac u{G^2}\sum_g|w_3(g/G)|^2\ll u/G.
\]
On any one signed interval \(|j|\asymp J\) this means
\(\|\gamma\|_2\ll (J/G)^{1/2}\) for \(J\ge R\), and \(\|\gamma\|_2\ll \sqrt J\) suffices for \(J<R\). This proof can be made before (220′), so there is no deletion or relabeling of individual lifts \(a,b\). The gate \((j,q_*)=1\) only reduces the coefficient norm.

For fixed \(s,t\), the map from \((h,h')\) to \(W=ht-h's\) is injective on the actual short digit windows, by the two prime residue classes and \(\max(|h|,|h'|)=o(R)\). On one signed dyadic \(W\)-block \(|W|\asymp \tau K_*\), \(0<\tau\lesssim1\), there are at most \(O(A^\epsilon H(1+\tau H))\) eligible pairs, by fixing \(h\) and bounding the interval for \(h'\). A digit boundedness loss is absorbed in \(A^\epsilon\). With \(\lambda=7/64\), the norm of the \(W\)-coefficient times \(\tau^{-\lambda}\) is \(\ll A^\epsilon H\): if \(\tau H\ge1\) this is \(H\tau^{1/2-\lambda}\), and otherwise use \(\tau\gg 1/(RH)\), giving \(\sqrt H(RH)^\lambda\ll H\). In the actual range this last inequality follows from \(h>0.169\) and \(R\le A^{.200060+o(1)}\). Changes by fixed powers of logarithms are harmless.

## 3. Native spectral application

In (219′) use the geometric sum as a fixed-weight sum over \(\ell\) on one sign pair \((j,W)\), with \(j\) and \(W\) in the above dyadic blocks. The common real weight \(\mathcal W\) is smooth as a function of the three normalized coordinates \(\ell/B,j/J,W/(\tau K_*)\). Indeed \(|AW|/(N Bq_*)\ll 1\) and \(|j|N/(Bq_*)\ll1\); the input \(w_1\) is compact in a positive interval. After putting \(Z\asymp_{\log}\sqrt{(J/J_*)\tau}\) and the geometric argument \(4\pi\sqrt{A|jW|}/(\ell q_*)\), the normalized coordinate change has fixed uniform derivatives on each product box. Separate the latter weight by Fourier in \(j/J,W/(\tau K_*)\), leaving a smooth compact geometric weight with summable derivative envelopes; any low-\(j\) clipping depends only on \(j\). Keep \(w_2\) in that common weight. This is the same separation as in the nonunit proof of (222′), here with the true \(q_*\) and no peeled prime. Treat \((u,\ell)=1\) by the complete sum minus \(u\mid\ell\): these use \(r=1\) and \(s=q_*, u q_*\), respectively, in #295. The true \((jW,q_*)=1\) gives its unit condition for both choices. The second level only improves its two factors and leaves the geometric argument at the same physical scale. Also \(1+\sqrt A/q_*\ll1\).

Combine the version of #295 from §1, the \(W\) norm with its \(\tau^{-\lambda}\) loss, and the factor \(N G\) in (219′). Sum over at most \(O(R^3)\) ordered true positions \(u,s,t\) and normalize by \(N^2 R^3\). For \(J\ge R\) the relative bound is
\[
 A^\epsilon\,\frac{\sqrt G\,H}{N}\sqrt J\,
       (1+JH/R^2)^{1/2}(J_*/J)^\lambda . \tag{1}
\]
For \(J<R\) the same bound with \(\sqrt G\) replaced by \(G\) is valid. There is only a logarithmic number of \(W,J,G\) blocks, \(J\lesssim J_*\), and all estimates are uniform in the original fixed hat modes. Zero \(j\) is not included; nonunits use the independent calculation (222′).

## 4. Exact exponents

Write \(n=\log_A N,\ \sigma=\log_A R,\ h=\log_A H,\ f=\log_A F\), with \(f=2n+2\sigma-1-h+o(1)\) from \(H\asymp_{\log} BN R^2/A\). Use \(n\in[.40990,.41010]\), \(.199815\le\sigma\le.200060\), \(h\le.172660\) from the true XY box. At \(J\ge R\) the exponent of (1) increases with \(j_0=\log_A J\) (its derivative is at least \(1/2-\lambda\)). At \(j_0=.299\), the additional mixed spectral factor is in its positive branch, since \(j_0+h-2\sigma>0\) in this box. Substituting \(G\le F\) reduces (1) to the exponent
\[
 h+j_0-1/2+\lambda(\sigma-2n+1+h-j_0).
\]
Its maximum is attained using \(\sigma=.200060,\ n=.40990,\ h=.172660\) and equals \(-.0005675\) at .299, and \(-.00413\) at .295. For \(J<R\) use the looser norm \(\sqrt J\) of §2 and bound at \(j_0=\sigma\) by monotonicity; there \(j_0+h-2\sigma<0\). The exponent is at most \(n+(5/2)\sigma-1+\lambda(1+h-2n)<-.0511\). Use arbitrarily small preliminary losses such that the \(-.0005\) strict margin at .299 is preserved. This is a short unit-\(j\) slice only; neither an independent \(a\)-window in (220′) nor a change of the relation \(j=st a+u b\).

[Exact short-window exponents](check_peer_xy_short_unit_j.py).
