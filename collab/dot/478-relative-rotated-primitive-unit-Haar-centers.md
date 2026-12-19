# #478 primitive rotated double return: exact unit-Haar centers at r,p

Use precisely the [primitive divisor-one holomorphic rotated chart](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5d9699c3), on its ordinary regenerated \(C\asymp C_*\) dyad with the same true \(W,V_D,N_1,M,B\) scales and either original sign. Both complete real hats are retained, with their original negative arguments. The two passing neutral flags \(t_2\mid n,\ t_1\mid n+\epsilon kC\) stay fixed; **neither** of their means is removed here.

In that chart the two r,p flags can be replaced by their exact conditional primitive-unit centers, with a strict linear error \(O_*(A^{-.1439825})\) relative to the original comparator. This claim does not apply after a pre-Poisson \(m,v\) gcd mask: the now centered chart uses the original whole \(m,v\) dyads and both full real hats. It is also not the one-sided original-D-unit chart and does not center its t flags by translation. The double-centered rotated remainder is not estimated.

## 1. Genuine unit-Haar means at fixed rotated base

Write \(e_q(z)=e^{2\pi i z/q}\), \(Q=rp,\ T=t_1t_2,\ c=QC,\ n=t_2 b\), and keep the full base
\[
 (C,T)=1,\qquad (n,C)=1,\qquad C\mid n\xi-A,\qquad
 t_1\mid n_1:=n+\epsilon kC.
\]
Here \(b,\xi,k\) are the literal signed labels and \(k\ne0\); the primes are all distinct and units at \(Ak\). Define
\[
 D_0=(n\xi-A)/C,\quad D_1=D_0+\epsilon k\xi,\quad
 F_p(u)=D_0u+n,\quad F_r(u)=D_1u+n_1.
\]
The exact active locks of the parent are \(p\mid F_p(u),\,r\mid F_r(u)\) on \(u\in(\mathbb Z/Q\mathbb Z)^\times\). In this full active graph the reconstructed Kloosterman root is automatically a unit at Q by the equation with A. Thus the ambient base displayed above needs no other u-gates even when C shares a true Q prime; do not impose the original reconstructed root unit artificially at an omitted prime after expanding the flags.

For \(q=p,r\) let \(I_p=1_{p\nmid D_0n}\) and \(I_r=1_{r\nmid D_1n_1}\). The identity \(\xi n-CD_0=\xi n_1-CD_1=A\) shows that the affine coefficient and constant cannot simultaneously vanish modulo the corresponding prime. Consequently there is exactly one root among the units when \(I_q=1\), namely
\[
 u_p=-n\overline{D_0}\pmod p,\qquad
 u_r=-n_1\overline{D_1}\pmod r;
\]
otherwise there is no root among the units. This includes the case of an invertible slope and its only root equal to zero. Put \(M_q=I_q/(q-1)\) and \(C_q(u)=1_{q\mid F_q(u)}-M_q\). Then \(C_q\) has literal zero counting sum on \((\mathbb Z/q\mathbb Z)^\times\). The original two flags expand as
\[
              C_rC_p+ M_rC_p+M_pC_r+M_rM_p .
\]
This is a finite identity on the unchanged full \(Q^{-1}\sum_{u\bmod Q}^* K_Q(u)\) measure. Its first term has the equivalent finite contraction
\[
 \frac1Q\sum_h\omega_H(h)\,I_rI_p
 \left(e_r(-\epsilon h u_r\overline p)+\frac1{r-1}\right)
 \left(e_p(-\epsilon h u_p\overline r)+\frac1{p-1}\right).
\]
When a corresponding \(I_q=0\), its factor is taken to be zero without defining an inverse root. In deriving the contraction one uses that every actual \(h\) is nonzero and a unit at both primes, so the complete sum of its nontrivial additive character over units is \(-1\), not 0. There is no h=0 addition, no full residue Haar center \(1/q\), and no truncation of the finite u sum.

## 2. Exact freed-prime norm

For the \(M_p C_r\) arm, the p-unit additive summation is \(-1\) for every literal h. The active part at r is therefore a scalar of size at most \(1/(Q(p-1))\) times
\[
 \left|\sum_h\omega_{H;r,p}(h)e_r(-\epsilon h u_r\overline p)\right|.
\]
The part from the small \(1/(r-1)\) inside the centered r factor is bounded by the independent double-mean estimate below. At fixed \(t_2,b,\xi,C,k,t_1,r\), the passing \(u_r\) is fixed independently of the freed prime p; only the unit CRT multiplier \(\overline p\) moves. All real factors may vary with p but are exterior to the h-sum and uniformly bounded in their own true Fourier apertures below. There is no assertion that those factors are identical across primes.

Specifically, the [actual pre-return h weight, §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/d1dc5c97) is the original \(\widehat{\mathcal W}(hS/Q)\) times the smooth \(h/H\) dyad, on both signed pieces, with normalized derivatives \(O_*(H^{-i})\). No added h mode, arithmetic selector in h, or separated p-dependent Fourier phase is required here. On the literal signed h support its bounded sup and total variation give, by summation by parts,
\[
 \left|\sum_h\omega_{H;r,p}(h)e_r(h j)\right|
 \ll_* \min(H,\ r/\|j\|_r)
 \quad(j\ne0\bmod r),
\]
where \(\|j\|_r\) is the least positive distance to a multiple of r. This uniform estimate would also tolerate the exact signed interval endpoints. As p traverses a genuine list of size \(S\), each nonzero residue \(-\epsilon u_r\overline p\bmod r\) occurs \(O_*(1)\) times, since \(r\asymp S\) and inversion and multiplication by \(u_r\) are reversible. Thus the absolute h-kernel mass over p is \(O_*(r\log(2r))\), even for the actual p-dependent profiles. The extra condition \(I_p=1\), the true prime/color requirements and exclusions of collisions can only decrease this now positive count. Summing also over the \(O_*(S)\) choices of r, the scalar \(1/(Q(p-1))\ll_*S^{-3}\) gives an \(O_*(S^{-1})\) packet, with the harmless harmonic factor absorbed in the explicit slack. The arm \(M_r C_p\) uses the independent fixed \(u_p\) and freely varying r in exactly the same order. For \(M_rM_p\) the two finite unit sums give \((-1)^2\), and its bound after summing both prime lists is \(O_*(H/S^2)\ll_* S^{-1}\). Neither proof replaces an absent flag by a surviving unit root or assumes \(b,\xi\) have an unproved density.

## 3. Base readback, real normalization, and endpoint

Take the full smooth hats before using these inequalities. At each actual tuple their normalized Fourier arguments are \(-Wb/(t_1 Q C)\) and \(-V_D\xi/(QC)\), and their uniform real apertures have upper envelopes
\[
 B_*=S^3 C_*/W,\qquad X_*=S^2 C_*/V_D .
\]
The genuine two Voronoi Bessel radii and the ordinary regenerated one give \(A^{.000500}\) per normalized derivative, by the same compact integral and Bessel angular differentiation as in the opposed-factor comparison. This gives independent arbitrary-order Schwartz decay in these two displayed arguments above \(A^{.000650}\). The harmonic \(\kappa\) allowance \(A^{.001000}\) remains the parent's. This is a direct absolute Fourier bound, not a mode separation in r or p. Counting the envelopes with their Schwartz tails costs at most \(A^{.001300} B_* X_*\) in the two labels, including endpoints (both apertures are positive powers here). No u tail is paid or clipped in the passive identities.

At fixed genuine \(t_2,b,\xi\), recover C as a divisor of the nonzero integer \(n\xi-A\). It is nonzero because \(t_2\mid n\) and \(t_2\nmid A\), even at \(\xi=0\). Then recover \(t_1\) as a divisor of \(n_1=n+\epsilon kC\ne0\), since \(t_2\nmid kC\). This does not use r or p, or a density of their residue classes. The condition \(C\mid A\) at \(\xi=0\) follows directly; no inverse of \(\xi\) or A modulo C is used. If \(n=0\) the fixed \((n,C)=1\) would force \(C=1\); in addition \(I_p=0\) and all expansion terms vanish. There is no divisor-of-zero exception. Keep the original signed k list and pay it once, cancelling its original \(1/G\) normalization as in the parent.

The remaining \(t_2,b,\xi\) measure is therefore \(O_*(S B_* X_*)\) times the two Fourier enlargements. The original frame has precisely this same base mass times \(HU/Q\asymp1\) in its raw comparison. The new passive mean bound instead supplies \(S^{-1}\) already **including** the original \(1/Q\). All remaining physical factors are literally the same: \(W V_D/(c\sqrt T)\), the two Voronoi scalars, the original \(S/(J_B S^4G)\), and the single harmonic measure. In particular \(W V_D\) was never split into partial-period gains. The normalized parent scalar is
\[
 B\sqrt{(N_1/V)(W N_1/S^6)(V_D M/(Q^2T))}
 \ll_* A^{.0003625}.
\]
With Fourier .001300, harmonic .001000, and at most .001000 aggregate slack for the fixed divisor/prime-weight/logarithmic factors, the exponent is at most
\[
 .0003625+.001300+.001000+.001000-.147645=-.1439825 .
\]

For use on the remaining double center, the two actual affine carriers have an exact common difference after multiplication:
\[
 D_1 F_p(u)-D_0F_r(u)=\epsilon k A .
\]
This is integral and valid without inversions; its proof uses \(D_1n-D_0n_1=\epsilon k(n\xi-CD_0)=\epsilon kA\). It is not an extra independent modulus or a claimed estimate. The genuine two-centered contraction, with its two different roots and the same t flags and real hats, remains open on the ordinary dyad.

[Finite signed root, conditional mean, shared-prime, endpoint and fixed-shift checks](check_478_relative_rotated_primitive_unit_Haar_centers.js).