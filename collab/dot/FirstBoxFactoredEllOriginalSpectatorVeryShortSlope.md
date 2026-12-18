# Very short true lattice slope in the both-hit same q,R cross

This pays a complementary sector of the [actual shifted spectator variance](FirstBoxFactoredEllOriginalSpectatorShiftAnnex.md): same original \(q,R_s\), hence one true nonzero shift \(j\) joining the two addresses, both active local contrasts hit their stated true digit envelopes, and the actual index-q lattice
\[
 \Lambda=\{(v,v')\in\mathbb Z^2:r v+p v'\equiv0\bmod q\},
      \qquad R_s=p r
\]
has shortest nonzero Euclidean length \(\lambda_1\le A^{.0437}\). This is an outer predicate on the actual \(q,p,r\), not an assumed shorter observed digit contrast. The medium \(.0437<\log_A\lambda_1<.1065\) both-hit sector, unequal q or \(R_s\), and the generic covariance remain open.

## 1. Count the actual second prime at fixed q and first active prime

Work on a dyadic shortest-vector scale \(\lambda_1\asymp L\le A^{.0437}\) and choose a genuine vector \((v,v')\) realizing that shortest length. Its entries are both **nonzero**: if one entry is zero, actual coprimality of q to the other right prime implies that q divides the remaining entry, whose magnitude here is strictly smaller than q. This is a constraint on the shortest vector; a true observed individual shift contrast is still allowed to be zero.

Fix the genuine \(q\asymp Q=S/b\) and one true active prime p. For each \(0<|v|\ll L\) put \(d=(v,q)\). The equation \(r v+p v'\equiv0\bmod q\) requires \(d\mid v'\) because p is a true q-unit. Thus there are \(O(L/d)\) nonzero \(v'\) (none if d is above the envelope), and for each such choice r lies in one class modulo \(q/d\). Its true \(\asymp S\) interval has \(O(1+Sd/q)=O(bd)\) positions there. Therefore the number of candidate genuine r values at fixed q,p is \(O(bL^2)\), even after summing all such witness vectors. This is an upper bound of the union; no number of shortest-vector witnesses is later multiplied into a term. Composite q is allowed, as are imprimitive shortest vectors in \(\mathbb Z^2\).

By the affine planar count in the parent annex the actual both-hit j count at each such q,R is \(O_*(1+K/L+K^2/q)\ll_*K/L\). Indeed \(L\ll A^{.0437}\), \(K\ge\sqrt S\), and \(b K L/S=o(1)\) on the actual box. This uses the actual true h apertures from the two conjugate real caps, equivalently \(qj=r d_p+p d_r+\ell R_s\) with finite-effective \(\ell\) and both observed contrasts \(d_p,d_r\ll_* K\); an individual observed zero is harmless.

## 2. Distinct w and w′: sacrifice only the second active Fourier divisor

Use the genuine signed h-Poisson with the two actual shifted real caps and the exact arithmetic offsets from the parent annex. At fixed \(q,w,w',y,y',\Delta\), recover the spectator primes and the chosen first active p from the same nonzero Fourier prime carriers
\[
                           p\mid\Delta-qww' k_p
\]
and their divisor-weighted local Fourier sums \(O_*(1)\) (both-hit bounds, with the entire centered coefficient). For the other active slot r **only**, use the actual \(O(bL^2)\) options just proved, instead of its Fourier divisor sum. At a fixed actual r, its local \(k_r\) is determined modulo r by \(\Delta=qww' k_r\ (r)\), because the q and left-modulus units at right primes hold. Its Fourier factor is at most \(O_*(K/S)\). Do not sum an extra \(k_r\) or q. This replacement is valid after retaining the true nonzero carrier and exact Fourier recovery on the other three slots. In particular the small-vector selection was made at the fixed q and actual p and is independent of the subsequent Fourier weight bounds. The shifts contribute \(O_*(K/L)\) at each retained pair. Relative to the parent same-address distinct-left Fourier comparison, the extra variance factor on this dyad is thus at most
\[
                    (b L^2)(K/S)(K/L)=bK^2 L/S .
\]
No r count from another completion enters. As in the parent, effective Fourier and real tails can be made arbitrarily small powers with their genuine rapid envelopes. The resulting relative bound with the actual pooled-q Cauchy front is
\[
             \ll_* \frac{\sqrt L}{b e g F} .
\]
At \(\log_A L\le .0437\) the maximal exponent before the favorable b weight is \(-.027340+.021850=-.005490\).

## 3. Same w: actual prime-pair count and real completion

Use the parent same-w Weil n-sums and keep both spectator factors; at each fixed genuine q, tuple and j the h absolute weight is \(O_*(b K^3)\) from the genuine positive completion at \(P_s\) times one active prime (now ordinary hit \(\ell^1\ll K\), other active sup \(O(1)\)). The actual original two shifted real caps are majorized by their Schwartz envelope on the same h-scale. The spectator-pair count is \(O(S^2)\); for actual \(O(Q)\) q the first active prime has \(O(S)\) choices, the other actual active prime \(O(bL^2)\) at that fixed q,p, and actual shifts \(O_*(K/L)\). Thus the total h weight entering this same-w variance is at most
\[
                   \ll_* bS^4K^4 L .
\]
Multiply by the genuine \(P^2J_0^2/e^2\) left bound after w is summed and use the strict pooled-q front. The relative bound is
\[
                    \ll_* \frac{K\sqrt L}{\sqrt b\,N g}.
\]
Its maximal exponent is \(\sigma+q_*-1+.021850\le-.115465\), still strict after the full unweighted b-range. The distinct-w term has \(b^{-1}\) so only logarithmic b cost. In both cases short L dyads and all genuine \(g,e,G,J\) have the usual subpower price, below the narrower .000090 margin. This bound neither asserts a small mean for medium shortest direction nor changes the actual same q,R requirement.

[Finite AP counting, true shortest-vector unit and exponent checks](check_first_box_ell_original_spectator_very_short_slope.js).
