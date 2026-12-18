# One active hit and the non-short planar two-hit shift

This is a strict extension of the [same actual q, active product shifted comparison](FirstBoxFactoredEllOriginalSpectatorDisjointShift.md). The spectator \(P_s,s\), original q, and active \(R_s=p r\) are the same in the two copies, while \(t\ne t'\). It pays (i) one hit and one disjoint active shift, and (ii) both hits when the genuine planar shortest vector satisfies \(\lambda_1\ge A^{.1065}\). It covers both \(w=w'\) and \(w\ne w'\) in these stated sectors. Both-hit small-\(\lambda_1\) including low-rank affine correlations, any unequal q or R, and other original comparisons remain open. The \(j=0\) same address is the separately paid scope and is not counted here.

Use the exact notation of the parent: \(h'=h+P_s j,\ t'=t+qj\), true \(q\asymp Q=S/b\) and \(R_s\asymp S^2\). From both real caps
\[
        |h|,|h+P_s j|\ll_* m/q\quad\Rightarrow\quad
        0<|j|\ll_* R_s/q\ll_* bS.
\]
Both caps remain in every shifted sum, as \(F_\tau(qh/m)=
\widehat{\mathcal W}(qh/m)\overline{\widehat{\mathcal W}(qh/m+\tau)}\),
\(\tau=qj/R_s\). The genuine rapidly decaying envelopes allow the small-power effective bounds. For \(p\mid R_s\), set \(\delta_p=qj\overline{R_s/p}\bmod p\). A numerical **hit** means centered \(|\delta_p|_p\le 2C_0 K\) for a common upper envelope \(|u|\le C_0 K\) of original digits; its complement certifies disjoint support. If using an effective enlarged digit envelope, use that full envelope in this selector and absorb its arbitrarily small subpower losses. Zero contrast at either prime counts as a hit.

The local shifted table is \(H_{p,j}(v)=D_p(v)\overline{D_p(v+\delta_p)}\) using the original exact projected digit \(D_p\) with its unit harmonic mean. On a disjoint slot the [parent bounds](FirstBoxFactoredEllOriginalSpectatorDisjointShift.md) give sup \(O(K/S)\), \(\ell^1\ll K^2/S\), and Fourier factor \((K/S)\min(K/S,(1+|k_p|)^{-1})\). At a hit slot, Cauchy and the finite mean-removal contraction give \(\|H_{p,j}\|_1\le\|D_p\|_2^2\ll K\), sup \(O(1)\), and cyclic TV \(O(1)\) by the product variation inequality and the bounded TV of each shifted \(D_p\). Consequently
\[
      |\widehat H_{p,j}(k_p)|\ll_*\min(K/S,(1+|k_p|)^{-1})
\]
uniformly in the actual q,j,p and its true partner r. These bounds cover spike/harmonic and zero-orbit jumps, not just the spike product.

## 1. One hit, one disjoint, both w regimes

For distinct left moduli, apply the actual h-Poisson and m-independent residue carrier of the parent, with the extra left phase \(e_{w'}(-P_s j\lambda')\) retained until absolute estimation. Its divisor condition \(p\mid \Delta-qww'k_p\), with the carrier genuinely nonzero, is independent of the shift j. In the positive upper bound, fix actual \(q,w,w',y,y',\Delta\), Fourier frequencies and their genuine divisor-prime tuple **before summing j**. Now the choice of hit slot is fixed (two orientations of the final estimate); because q and the other active prime are true units modulo this p, the count of j in its full allowed aperture with that hit is \(O_*(bK)\), including any j that gives zero contrast. The disjoint slot gives a factor \(K/S\) from its Fourier envelope; the hit slot and both spectator slots use the ordinary Fourier divisor sums. Thus the total multiplier on the distinct-w same-address bound is \(O_*(bK^2/S)\), **exactly the same bound** as for both disjoint. This is signed h-Poisson before absolute values; it does not average a j-dependent prime support independently of the true Fourier carrier. With the actual pooled-q front the relative bound is \(O_*(1/(b e g F))\le A^{-.027340+o(1)}/b\).

For same w, do not use the distinct-moduli carrier. Bound the two n sums by the ordinary complete product as in the parent, giving \(P^2J_0^2/(e^2W)\) per w and \(P^2J_0^2/e^2\) after summing w. At each true \(q,m,j\), majorize the **actual two shifted Schwartz caps** on their h-scale \(T\asymp m/q\asymp bS^3\). Complete h at \(P_s\) times the **disjoint** active prime; the other hit stays pointwise \(O(1)\). Both spectator factors are retained. Exact CRT and the actual q-unit gates give
\[
       O_*\!\left(T\,\frac{K^2}{P_s}\frac{K^2}{S^2}\right)
                                  \ll_* bK^4/S .
\]
After \(O(Q)\) actual q and \(O_*(bK)\) hit shifts this is \(O_*(bK^5)\) per genuine prime tuple, the same as in the both-disjoint case. The resulting relative bound is \(K^{3/2}/(\sqrt b\,N g)\), with worst exponent \(-.0609475\) before summing b.

## 2. Both hits and actual planar rank

For fixed q,R and each actual both-hit shift, take its centered contrasts \(v\) at p and \(v'\) at r, both \(\ll_* K\), with either individual contrast allowed to be zero. By true CRT
\[
       qj\equiv r v+p v'\pmod{p r},\qquad
       qj=r v+p v'+\ell R_s,\qquad |\ell|\ll_*1.
\]
The final effective bound is from the actual h aperture above. Both contrasts zero would give \(R_s\mid j\) and hence \(j=0\) on the effective aperture for sufficiently large q, excluded here; the counting lemma below allows them even so. For fixed \(\ell,v,v'\) this integer equation determines j uniquely. The contrasts belong to an affine coset of
\[
 \Lambda=\{(v,v')\in\mathbb Z^2:r v+p v'\equiv0\pmod q\}.
\]
Its index is **q**, including composite q: r and p are units on the actual q support, so the map onto \(\mathbb Z/q\) is surjective. Define \(\lambda_1\) as the Euclidean shortest nonzero vector length of this true lattice. Any translate has at most
\[
                    O\!\left(1+K/\lambda_1+K^2/q\right)
\]
points in the contrast box. Take a shortest vector, primitive in \(\Lambda\); its parallel lattice rows are spaced by \(q/\lambda_1\) and each has spacing \(\lambda_1\). Multiplying the two interval counts gives the claimed terms and \(K\lambda_1/q\). Minkowski, or the two-coordinate pigeonhole bound \(\lambda_1\ll \sqrt q\), absorbs this last term by \(1+K^2/q\). The argument works on each actual affine offset, including when one contrast is exactly zero. Thus if \(\lambda_1\ge A^{.1065}\), the true both-hit j count is
\[
                   J_{\rm hit}\ll_* bK^2/S+K A^{-.1065}.
\]

For distinct w the same h-Poisson carrier-divisor argument now uses the ordinary two active Fourier bounds. As in §1 the prime-carrier selection is fixed before using the shift count on the actual \(q,R_s\). Multiply the same-address variance bound by \(J_{\rm hit}\). The normalized comparison split into its two terms is
\[
 \ll_* \frac1{b e g F}
             \left(1+\sqrt{\frac{S}{b K A^{.1065}}}\right).
\]
Using \(K\ge\sqrt S\), the second monomial has worst correlated exponent \(-z-\tfrac34\sigma+q_*-.05325\le-.0056175\); the first is at most \(-.027340\). Both b powers remain summable logarithmically or better.

For same w keep the actual shifted h cap and complete at \(P_s\) times **one** active prime, now with its ordinary average \(O(K/S)\) and the other active sup \(O(1)\). The per-\((q,j,m)\) h-weight bound is \(O_*(T(K^2/P_s)(K/S))\ll_* bK^3\). Summing \(O(Q)\) true q and \(J_{\rm hit}\) shifts yields \(O_*(S K^3J_{\rm hit})\) per true tuple. With the genuine same-w Weil product and n sums, the relative estimate is
\[
        \ll_* \frac{K}{b N g}\sqrt{bK+S A^{-.1065}} .
\]
Its two worst powers are \(-.0609475\) and \(-.0404725\); even the unweighted b allowance is harmless. The same-w clause is a positive completion and does not apply the nonzero distinct-moduli carrier at equal w.

There is no exception for an individual zero contrast, for composite q, or for same w **within these exact sectors**. Small actual \(\lambda_1\) on both-hit terms, unequal q and unequal \(R_s\) are all excluded. No conclusion for the full signed sampled remainder is asserted.

[Finite CRT, affine index, shifted-digit checks and exact corners](check_first_box_ell_original_spectator_shift_annex.js).
