# Both active digit shifts disjoint, same q and active product

This pays a genuine unequal-right-address sector of the [q-pooled spectator variance](FirstBoxFactoredEllOriginalSpectatorQPool.md): the two copies have the **same actual q and active product \(R_s\)** at the same spectator \(P_s,s\), but distinct t addresses, and both active local digit translates are disjoint. All actual \(w,w',n_0,n'_0\) are covered, with same and distinct left moduli checked separately. This is a distinct signed variance slice, not a transfer to an arbitrary entrywise projection. We do not treat any overlapping active digit windows, unequal q, unequal \(R_s\), or the remaining sampled comparison.

## 1. True shift and uniform centered local bounds

Use the established x-Poisson, fixed real modes and true q pooled labels. Write \(m=P_s R_s\), \(Q=S/b\), \(M=be\) (w-unit), \(W=N/g\), and \(D_p=d_p-\mu_p 1_{U_p}\), where
\(d_p(v)=\sum_{u\equiv v(p),\,u\ne0}\psi_{i,p}(u/K)\) and
\(\mu_p=(p-1)^{-1}\sum_u\psi_{i,p}(u/K)\).
The active digit is zero at a zero residue; the true harmonic part on nonzero residues is kept.

At the same actual q and active \(R_s\), equality of the spectator s implies \(h'=h+P_s j\) and \(t'=t+qj\) with a true nonzero integer \(j\). This follows from \(qh=R_s s+P_s t\), \(qh'=R_s s+P_s t'\), and the units at \(P_s\) (or from equal \(\eta=s\bar q\bmod P_s\)). The actual early q-A and right m-unit gates are in force. At the active \(p\mid R_s\), put
\[
 \delta_p=q j\,\overline{R_s/p}\bmod p,\qquad
 H_{p,j}(v)=D_p(v)\overline{D_p(v+\delta_p)}.
\]
The required selector is the **exact disjointness**
\(\operatorname{supp}d_p\cap(\operatorname{supp}d_p-\delta_p)=\varnothing\) at both true primes p. For an explicit sufficient sector, take each centered residue \(|\delta_p|_p>2C_0K\) if the actual digit envelopes are \(|u|\le C_0K\). The parent caps are compact smooth; real Fourier inversion leaves the original u-support unchanged. If using an effective \(A^\eta\)-enlarged digit envelope instead, require disjointness at that full envelope after the usual arbitrary-power tail is removed; the final powers allow the corresponding arbitrarily small losses. No overlap suppressed only by an unrecorded tail is being discarded.

On the stated sector \(d_p(v)\overline{d_p(v+\delta_p)}\) is identically zero. Expanding the **actual** centered product leaves the two spike/harmonic terms and the harmonic/harmonic term. Uniformly in true \(q,j,p,R_s\),
\[
 \|H_{p,j}\|_\infty\ll_* K/S,\quad
 \|H_{p,j}\|_1\ll_* K^2/S,\quad
 \mathrm{TV}_{\rm cyclic}(H_{p,j})\ll_* K/S .
\]
Indeed \(|\mu_p|\ll K/S\), the uncentered sampled compact digit has sup \(O(1)\), counting \(\ell^1\) norm \(O(K)\) and cyclic variation \(O(1)\), and adding the zero-orbit indicator at either translate only adds a bounded jump before multiplication by its harmonic factor. Discrete Fourier summation by parts and the \(\ell^1\) bound give
\[
 |\widehat H_{p,j}(k_p)|\ll_*
       (K/S)\min\{K/S,(1+|k_p|)^{-1}\}
               \qquad (|k_p|\le p/2).
\]
This uses normalized additive Fourier on p, not a uniform estimate on a shifted prime tuple. The spectator factors are the original \(|D_p|\); their true unshifted local means, \(\ell^1\) norms and Fourier bounds are unchanged. All four prime caps and real modes remain the originally assigned roles.

## 2. Distinct left moduli by the same true prime-carrier aggregation

At fixed \(P_s,R_s,q,j\), changing the common \((s,t)\) to h is the true bijection of the pooled variance: \(s\equiv qh\overline{R_s}\pmod{P_s}\), \(t\) forced, and \(t'=t+qj\). Therefore the h weight on this sector is a periodic product modulo m with the *two* spectator \(|D_p|\) factors and the active \(H_{p,j}\) factors, times the real cap
\[
        \widehat{\mathcal W}(qh/m)\,
                     \overline{\widehat{\mathcal W}(q(h+P_sj)/m)}.
\]
In fixed Fourier modes it has the form \(F_\tau(qh/m)\), with \(\tau=qj/R_s\). It is the true shifted test: all Schwartz seminorms can be bounded by rapid decay in \(\tau\) after taking more original derivatives. For example the product uses simultaneously \(v\) and \(v+\tau\), so \(|v|+|v+\tau|\ge|\tau|\); the original real mode envelopes cover the fixed shift of both arguments. Thus the same h-Poisson at length \(m/q\) has uniformly integrable tails, with \(|j|\ll_* R_s/q\ll_* bS\) after a harmless small-power enlargement. No signed h mask depending on \(w,w'\) is inserted.

Expand the left n factors exactly as in the [same-address proof](FirstBoxFactoredEllOriginalSpectatorSameAddress.md): for each w and genuine unit y the multiplier is \(U_w(y)\), with \(\sum_y^{*}|U_w(y)|\ll_* w\). The second left factor's shift adds only \(e_{w'}(-\lambda' P_sj)\), constant in h. The Fourier carrier after Poisson is still
\[
 \Delta=q k w w'+m(\lambda w'-\lambda' w)-\nu m w w',
\]
with \(O_*(q(w,w'))\) candidates at fixed \(q,w,w',y,y'\), in residues independent of m. At any actual prime \(p\mid m\) the divisor is \(p\mid\Delta-qww' k_p\); this integer is nonzero for \(w\ne w'\) by the same true-modulus argument. The extra factor \(K/S\) in the active Fourier bound is uniform before their prime sum, so each of the two active divisor-weighted sums saves it; the spectator divisor sums still cost \(A^{o(1)}\) each. The restriction of disjointness can be discarded **after** using that uniform improvement, not on the original signed expression.

Consequently the distinct-w variance bound of the same-address proof is multiplied by at most
\[
                 (b S)(K/S)^2=b K^2/S .
\]
With the same genuine pooled-q Cauchy front \(Q S K\) and the same normalization \(C^2(SK)^2\), the relative bound is \(\ll_* 1/(b e g F)\), whose worst exponent is \(-.027340\) before the favorable \(b^{-1}\). This includes every actual distinct left modulus pair with arbitrary common divisor, through the unchanged \(\sum_{w,w'}(w,w')\ll_*W^2\).

## 3. Same left modulus, with both spectator factors retained

For \(w=w'\) take the ordinary Weil product and the full two actual n sums, yielding at most \(P^2J_0^2/(e^2W)\) per w; summing w gives \(P^2J_0^2/e^2\). For every actual \(q,j,m\), bound the product of the two real shifted caps by its decaying envelope on h-windows of scale \(T=m/q\asymp bS^3\). Retain \(|E_{P_s}(qh/R_s)|\) with **both** exact spectator prime factors. Complete h only at its true period \(P_s\) times **one** chosen active prime \(p\). This is a legitimate positive bound because \(T/(P_s p)\asymp b\ge c\) and q is a unit at all these true primes; dyadic arch tails cost arbitrarily small power. Exact CRT on this complete period gives the spectator average \(O(K^2/P_s)\), and the one completed shifted active average \(O(K^2/S^2)\) by its genuine \(\ell^1\) bound. The other active uses its \(O(K/S)\) sup. Thus the h-weighted absolute cost at each actual \(q,j,m\) is
\[
                 \ll_* T(K^2/P_s)(K^2/S^2)(K/S)
                         \ll_* bK^5/S^2 .
\]
The h caps are not replaced by formal constant weights beyond their actual effective support. Sum \(O(Q)\) original q and \(O_*(bS)\) shifts to get \(O_*(bK^5)\) per genuine right prime tuple. Summing \(O(S^4)\) tuples, applying the actual q-pooled front and dividing by the same target gives
\[
                       \ll_* \frac{K^{3/2}}{\sqrt b\,N g}.
\]
Its worst exponent is \(\tfrac12 z+\tfrac32\sigma+\tfrac32 q_*-1.5\le-.0609475\); even an unweighted b sum leaves strict slack. The genuine same-w term is handled by this positive estimate, not by extending the distinct-w nonzero Fourier-carrier argument to w=w′.

All separation and tail losses may be chosen much smaller than the displayed margins. This precisely handles both-disjoint active digit translates for the same q and same active product, including nonzero/nonmatching modular slopes on either left level. The case of any actual digit-support overlap, or a different q or active product, is not paid here.

[Finite support, shift, Fourier-weight checks and exact corners](check_first_box_ell_original_spectator_disjoint_shift.js).
