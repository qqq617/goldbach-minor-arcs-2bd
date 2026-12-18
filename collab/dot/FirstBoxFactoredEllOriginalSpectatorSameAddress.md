# All same-right-address terms of the q-pooled spectator variance

This pays the **entire actual same-right-address sector** \((R_s,q,t)=(R_s',q',t')\) of the [original q-pooled spectator variance](FirstBoxFactoredEllOriginalSpectatorQPool.md) at its fixed outside \(P_s,s\). It includes all same/different \(n_0,n_0'\) and all same/different \(w,w'\), with no coprimality requirement on the two left moduli. Nothing is claimed about distinct right addresses, an isolated spectral newspace, or the entire first-box argument. The original right projected local means and periodization have already been handled at the complete q-lift, as in the parent comparison. Freeze real cap modes and color assignment for this norm.

## 1. Exact same-address h-weight

Write \(m=P_sR_s\), \(Q=S/b\), and \(M=be\) (a w-unit on all actual rows). The true notation \(P_*\) is left, not \(P_s\). At fixed \(P_s,R_s,q\), using the exact original integer mapping \(\ell=qh=R_s s+P_s t\), the spectator position is recovered by \(s\equiv qh\overline{R_s}\pmod{P_s}\) in its original representative range; then t is forced. This is a bijection, and at \(h\) nonunit mod \(m\) the original active weight is exactly zero. The identical two copies of the original right address therefore give this h-weight:
\[
 B_{m,q}(h)=
 \prod_{p\mid P_s} |D_p(qh\,\overline{m/p})|
 \prod_{p\mid R_s} |D_p(qh\,\overline{m/p})|^2 .
\]
This is literal, including each harmonic principal compensation in the \(D_p\) of the parent. The q scalar \(q/Q\) and original q cap occur twice in the squared coefficient and are bounded on the same actual \(q\asymp Q\) scale; keep \((q,A m)=1\). The real h-test is \(F(qh/m)\) with \(F=|\widehat{\mathcal W}|^2\), a genuine Schwartz function from the fixed arch modes, **the same on both copies**. The n,d arch is still on its original left rows; no dependence on h has been taken out of it. This is the variance with q pooled, not the old comparison with a q in the first Cauchy factor.

For \(f_p(v)=|D_p(v)|\) or \(|D_p(v)|^2\), let \(\widehat f_p(k_p)\) denote normalized additive Fourier on \(\mathbb F_p\). We have the two genuine uniform bounds
\[
           |\widehat f_p(k_p)|\ll_*
                    \min\!\left(\frac K S,\frac{1}{1+|k_p|}\right)
                 \qquad (|k_p|\le p/2).
\]
Both \(\ell^1\) norms on the finite field are \(O_*(K)\). Also the cyclic total variations are \(O_*(1)\): the original sampled digit cap is smooth at scale K and compact, the omitted zero digit adds at most a bounded jump, and the compensating constant on nonzero residues with zero at the origin has bounded variation. Passing to absolute value, or absolute square of a bounded function, preserves a bounded variation estimate. Discrete summation by parts gives the second Fourier bound. This treats all spike/mean patterns without assuming sparse support or smooth absolute value at its zeros.

## 2. Actual distinct-left-moduli cross: prime aggregate after h-Poisson

At any original left w, expand the genuine left sum as
\[
 \sum_{n_0}\xi_w(n_0) S_w(n_0,A'h\overline{M m})
   =\sum_{y\bmod w}^{*} U_w(y)\,e_w(\lambda h),\qquad
 \lambda\equiv A'\overline{M m y}\pmod w,\qquad
 U_w(y)=\sum_{n_0}\xi_w(n_0)e_w(n_0 y).
\]
Here \(A'=A/g\) is a true w-unit, and so are \(M,m,y\). Crucially \(\sum_{y\bmod w}^{*}|U_w(y)|\ll_*w\). This is the actual smooth nonzero n-dyad of length \(J_0=J/G\): Poisson in n gives \(J_0\) times nonzero integer dual representatives of the y-class with uniform Schwartz weights. The estimate \(\sum_{j\ne0}(1+J_0|j|/w)^{-B}\ll_B w/J_0\) is valid even if its ratio is small; no dual zero is inserted, since \(w>1\) and y is a w-unit. A dyad with no genuine integer n contributes nothing.

CRT now gives
\[
 B_{m,q}(h)=\sum_{k\bmod m}
       \left(\prod_{p\mid m}\widehat f_p(k\bmod p)\right)e_m(q k h).
\]
This precise normalization uses the physical multiplier \(\overline{m/p}\) in each right prime output. For each cross \(w\ne w'\) its h-sum can be Poisson-summed with \(F(qh/m)\). With \(\lambda'\equiv A'\overline{M m y'}\bmod w'\), the true integer carrier in that transform is
\[
 \Delta=q k w w'+m(\lambda w'-\lambda' w)-\nu m w w',
 \qquad \nu\in\mathbb Z .
\]
The factor is \(m/q\) times \(\widehat F(-\Delta/(q w w'))\). At fixed \(w,w',y,y',q\), any contributing \(\Delta\) is in the **same** two classes independent of m:
\[
 \Delta\equiv A'w'\overline{M y}\pmod w,\qquad
 \Delta\equiv -A'w\,\overline{M y'}\pmod {w'}.
\]
If compatible these give one AP of step \([w,w']\); hence on the effective \(|\Delta|\ll_*q w w'\) they give \(O_*(q(w,w'))\) candidates, with Schwartz tails handled by dyadic enlargement. No use of \((q,w)=1\) or \((q,w')=1\) is made.

At **each true** p dividing m, let \(k_p\) denote the centered residue of k. Then
\[
                  p\mid\Delta-q w w' k_p .
\]
This integer is **never zero** on the distinct-left-moduli cross: if \(w\ne w'\), at least one of w,w′ does not divide the other. In that modulus the corresponding displayed left residue of \(\Delta\) is nonzero, since \(A',M,y\) or \(y'\) are genuine units. In contrast \(q w w'k_p\) is zero there. Thus for each fixed \(k_p\) the true p is recoverable divisor-wise. The constraint \((qww',m)=1\) holds on the true witnesses (the actual right q-units and right primes greater than both left moduli), so the residues give at most one global k mod m and, for fixed \(\Delta,k,\lambda,\lambda'\), at most one \(\nu\). Sum the true primes **here**, before bounding the tuple count. In each slot the weighted divisor bound is
\[
 \sum_{|k_p|\ll S}
  \min\!\left(K/S,\frac1{1+|k_p|}\right)
       \tau(|\Delta-q w w' k_p|)\ll_*1 .
\]
This is a logarithmic Fourier sum, not one factor for each prime or tuple. All integer magnitudes are polynomial on the effective shells; inverse Schwartz tails allow harmless further dyadic expansion. Dropping additional true prime-color exclusions after this positive bound only enlarges it. The generic (different prime product) variance would not have this one common m and these explicit periodic Fourier coefficients, so the argument is not used there.

Thus for this whole signed distinct-w same-address sector, after taking the absolute bound at the stated stage, the variance contribution is at most
\[
 \begin{aligned}
 &\ll_* \left(\frac{P}{eW}\right)^2
     \sum_{w,w'\asymp W,\ w\ne w'} ww'
      \sum_{q\asymp Q} q(w,w')\frac{S^4}{Q}\\
 &\ll_* P^2 W^2 Q S^4/e^2,
 \end{aligned}
\]
using \(\sum_{w,w'\asymp W}(w,w')\ll_* W^2\) by the usual divisor sum. The two factors w,w′ are precisely the left \(\ell^1\) bounds above, not an extra n cardinality. The actual count combines both coprime and noncoprime left pairs with no new split.

Applying the genuine q-pooled Cauchy front \(Q S K\), relative to \(C^2(SK)^2\) this gives
\[
                   \ll_* \frac{\sqrt S}{b^{3/2}e g F K}.
\]
Since \(K\ge\sqrt S\) and \(\log_A F\ge.027340\), it is strictly within budget, even summed unweighted over the actual b. This proof has used **linear, true m-normalized Poisson** before per-frequency absolute values, not fixed-tuple square-root estimates plus an unproved tuple sum.

## 3. The same-left-modulus piece of the same address

When \(w=w'\), use the same genuine \((q,h)\) product compression as the [spectator fully equal calculation](FirstBoxFactoredEllOriginalSpectatorVariance.md): on \(0<|qh|\ll_*m\), the sum of the right weights over q,h for fixed \(P_s,R_s\) is \(\ll_*K^4\), by divisor multiplicity and exact CRT in the actual centered coefficients. At each true w, the Weil bound and the two n sums now allow **all** \(n_0,n_0'\), costing \(P^2 J_0^2/(e^2W)\) for that w. After summing w and the two actual prime products the variance is at most \(S^4K^4 P^2J_0^2/e^2\). The q-pooled comparison gives relative \(\ll_* K/(bNg)\), at most \(A^{-.137315+\varepsilon}/b\). The unweighted b sum is logarithmic, and the actual harmonic b-linear one is stricter.

Together the two disjoint parts remove the entire same-right-address sector, not only its fully equal left diagonal. The remaining problem still contains every unequal right-address covariance, including distinct active products and a genuine mixed q/w interaction. Old separately paid modular-coincidence sectors can be made disjoint by first removing the same address once; no implication for cross terms with one changed right label is asserted.

[Exact local Fourier phase, m-free residue targets, nonzero carrier and power checks](check_first_box_ell_original_spectator_same_address.js).
