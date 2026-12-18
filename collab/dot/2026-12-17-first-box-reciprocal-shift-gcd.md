# First-box reciprocal peaks: true short shift and high common right quotient

Scope: two absolute slices in the **same ordered actual** 6490794f/d0534eb7/6bafd2b2 unequal centered comparison. All exact first-position gates, nonnegative-stage enlargements, both true real caps and \((c_0,A)=1\) are kept. The \(k_s,k_t\) below are the two synthesized positive quotients \((c_0-p_Xs)/g,(c_0-p_Xt)/g\), not the signed spectral difference. This uses a different counting order from the coupled reciprocal-\(m\) aperture. It does not bound the top-\(G\), long-shift, small-gcd signed remainder or the original unbroadened variance by signed monotonicity.

## 1. An exact shift enumeration on one first-position record

Use the notation and actual first-position reconstruction of 6bafd2b2 §1:
\[
 c=D_2c_0,\qquad P_0=p_XD_1,\qquad
 b y_s-a y_t=P_0m,\qquad
 K_t=b s u_s-c m=a t u_t,\qquad
 y_t=(b y_s-P_0m)/a .
\]
The \(H^2\) bound on the product of the two true Poisson caps applies after the fixed-power Schwartz truncation; in particular \(|m|\ll_*R_0=P S/H\). Keep \(s\ne t\) (the same-prime reciprocal slice has only the previously paid \(m=0\) on these caps). Every actual input has \(c>0\), and \(c_0\) is a unit at \(A\). Each nonzero centered \(a\)-component has \(a\nmid c_0\): if \(a\mid c_0\), its principal coefficient vanishes and its true gate \(ag\mid c_0-p_Xs\) is impossible by the true primes \(p_X,s>a\). The prime \(D_2>a\); hence \((c,a)=1\). The true \((c,t)=1\) gate is retained, so \(c\) is a unit modulo \(a t\). The exact equations with \(c_0m'_t-bA=D_1k_tu_t\) give \(u_t\ne0\), because \(c_0\perp A\) and \(c_0>b\). Thus actual \(K_t\ne0\), although no divisor counting from that integer is needed in this order.

For each sign/gate profile fix the actual first record
\[
(a,c_0,m'_s,D_1,k_s,g,p_X,s,D_2,y_s,u_s).
\]
Use \(c_0,m'_s\) first, then divisors \(D_1,k_s\) of the nonzero \(c_0m'_s-aA\), then \(g\), the divisor pair \(p_X,s\) from the positive nonzero \(c_0-gk_s\), and \(D_2\) a divisor of the nonzero \(p_Xs\,m'_s-aA\). The latter does not vanish because \(p_X\nmid aA\). Then \(u_s,y_s\) are fixed. The first-record weighted count is \(O_*(A P G)\), with \(MN\asymp_* A\). Indeed in an active first slot \(a\mid m'_s\) and there are \(O_*(M)\) positions, while in the inactive case there are \(O_*(PM)\) positions with amplitude \(O(P^{-1})\); in each case count the actual \(O(P)\) choices of \(a\). Thus no opposite-amplifier count has been used yet.

Set \(r=(s-t)/g\), a genuine signed nonzero integer. Since \(p_X\nmid c_0\), \(p_X\nmid k_s\) by \(gk_s=c_0-p_Xs\); also
\[
        k_t-k_s=p_Xr,\qquad
        \gcd(k_s,k_t)=\gcd(k_s,|r|).
\]
If \(\gcd(k_s,k_t)\ge D_k\ge1\), enumerate divisors \(d\mid k_s\), \(d\ge D_k\), then nonzero signed multiples \(r\) of \(d\) in the genuine range. If additionally \(|r|\le T\), this costs at most
\[
       O_*\!\left(\frac{\min(T,S/G)}{D_k}\right).
\]
This has **no** \(1\) endpoint: if \(d\) exceeds the signed interval no nonzero multiple occurs, and otherwise the count is bounded by twice its length divided by \(d\). For a shift-only result set \(D_k=1\), and for a gcd-only result use \(T\asymp_*S/G\). Recover \(t=s-gr\) and \(k_t\) exactly. \(t\) need only be an overcount here, but we require the actual prime and unit gates before the next step.

For fixed \(t,b\), use the **full**
\[
          m\equiv b s u_s\bar c\pmod{a t}.
\]
Its modulus is \(\asymp PS\) and the whole signed \(m\)-interval has width \(O_*(PS/H)=o(PS)\), so it pins at most one integer \(m\), not one in each of multiple residue wraps. Then \(y_t\) and \(m'_t\) are fixed if the actual divisions and caps allow them; otherwise this record contributes nothing. In an active opposite slot \(b\mid k_t\) and there are only divisor-level choices. For its inactive/principal contribution \(\sum_{b\sim P}|{\bf1}_{b\nmid c_0}/(b-1)|\ll 1\). This is a weighted upper bound on exact signed components, not a replacement of their weights by an unweighted prime count.

There is a stricter bound when the **opposite** slot is inactive and \(b\nmid m\). The condition \(b\nmid m\) already excludes \(m=0\). If two different \(b,b'\) yielded such \((b,m),(b',\widetilde m)\) on this fixed first record and \(t\), then \(a t\mid b \widetilde m-b'm\). But \(|b \widetilde m-b'm|\ll_*P R_0\ll a t\) because \(P/H\) is a negative fixed power. Thus \(b \widetilde m=b'm\), which gives \(b\mid m\) by distinct primality, a contradiction. There is at most one \(b\), so its actual inactive amplitude gives \(O(P^{-1})\) instead of \(O(1)\). This argument does not use \(a\nmid m\). When the opposite inactive amplifier divides \(m\), one integral ray can carry several primes and the stricter count is not asserted.

## 2. Normalization and actual cuts

Write \(\beta=1\) for the general ordered profile, and \(\beta=0\) only for the just-described **opposite inactive, \(b\nmid m\)** profile. In relative \(W\)-units, with \(C^2\asymp_*AFH\), the estimate is
\[
 \frac{A P^\beta G H^2}{C D_*S^2/G}\,
      \frac{\min(T,S/G)}{D_k}
 \ \ll_*\
    \frac{P^\beta G^2H}{FS}\,
      \frac{\min(T,S/G)}{D_k}.
\]
For the actual Box-I frame of 6490794f, \(\alpha=.018\), \(f=x+y+d_{\log}-q\), \(h=2q+f-1\), and \(G\ll_*F/P\). Consequently:
* For short shift, \(T/D_k\ll A^{.056}(F/(PG))^2\) (\(\beta=1\)) or \(A^{.074}(F/(PG))^2\) (\(\beta=0\)) gives relative exponent at most \(-.001730+o(1)\). In particular these ranges hold with \(D_k=1\) and the indicated \(T\) at the true top \(G\).
* For large quotient gcd with no extra short shift, the ratio is at most \(P^{\beta-1}H/D_k\). Taking \(D_k=A^{.174}\) (\(\beta=1\)) or \(A^{.156}\) (\(\beta=0\)) gives at most \(-.001340+o(1)\).

Swapping the two actual input positions is legitimate only with the reversed gates and sign of \(m\); it exchanges which slot is opposite. The previous \(m\)-first strong profile had a different condition and is not inferred from this one. The estimates here majorize absolute contributions in the actual Poisson chart, so prior paid cuts may be taken in any fixed disjoint order or intersected without a positivity transfer. The ordinary signed long \(m\), long shift and small gcd at the true top \(G\) remain open.

[Finite shift, unit-congruence, primitive-ray and exact corner audits](check-first-box-reciprocal-shift-gcd.py).
