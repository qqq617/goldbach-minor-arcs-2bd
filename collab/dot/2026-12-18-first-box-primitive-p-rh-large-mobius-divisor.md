# RH payment for large Möbius divisors in the primitive smooth-\(p\) comparison

This is a **signed expanded sector**, not a physical gcd restriction. It is a refinement in the primitive-\(p\) positive comparison of 2a5ecf31. Assume the Riemann hypothesis for \(\zeta\) (no other \(L\)-functions are needed for this note). The rest of the signed Ramanujan covariance is not estimated here.

Expand \(1_{(p,k)=1}\) exactly. The signed terms with positive Möbius divisor \(a\ge A^{.0842}\) contribute
\[
\ll_\epsilon A^\epsilon\,\frac{P^2F^3S^3}{K}
\left(A^{-.0001225}+A^{-.026680}\right)
\]
on the whole original \(K\lesssim H\) range; a nonempty dyad must have \(a\lesssim K\). The relative dyadic estimate at \(a\asymp A_0\) is
\[
\ll_\epsilon A^\epsilon\left(
 \frac{K^{3/2}}{\sqrt N\,A_0}+\frac{K^2}{N\sqrt{A_0}}\right).
\]
The exponent at a fixed shell is adaptive. In particular there is no asserted bound for the \(a=1\) signed term or the remaining small-\(a\) combination.

## 1. Sum the true sign first

At the initial positive enlargement of 2a5ecf31 write \(p=a q,\ k=a j\), where \(j\ne0\) is signed. The positive AP-packet square itself is independent of \(a\) at fixed \((q,j,\ell,t,u)\) in that comparison:
* The phase \(e(Ak/(u\ell p r))\) uses \(k/p=j/q\).
* The phases \(e_u(-Ak\overline{\ell p r})\) and \(e_r(Akg\overline{u d p})\) lose the \(a\) factor exactly in the numerator against the inverse of \(p\). Here \(a\lesssim K\ll u,r\), so it is a unit at these true primes. The true left \(d,u\) and both right primes and the AP coefficients are unchanged.
* The only moving support and arch from these variables is the common smooth \(W(aj/K)w_p(aq/S)\) of the positive comparison. The transverse \(r\)-arch shown above has already become exactly \(a\)-independent. The normal separation of any inherited smooth real modes puts their \(p/S,k/H\) factors in the common weights and their right-label factors in the fixed table. At fixed \(q,j\) on the dyad these common modes have bounded variation in \(a/A_0\), with the same integrable mode envelope. No arbitrary additional \(a\)-dependent prime, content, chirp or lift gate is introduced.

The remaining unit predicates are \((q,u)=1\) and \(r\nmid q\) in each summand; \(a\) itself cannot be divisible by \(u\) or \(r\). The genuine \(d=u\) omission remains inside the AP packet. The large-\(a\) sector is
\[
 \sum_{q,j,\ell,t,u}\left(\sum_{a\asymp A_0}
     \mu(a)W(aj/K)w_p(aq/S)\right)
 \left|R_{\ell,t,u}(q,j)\right|^2
\]
for the true packet \(R\) after the exact rescaling, with the fixed remaining mode factors understood. The inner \(a\)-sum is taken **before** any absolute value. A shell interrupted by the boundary \(a\ge A^{.0842}\) has at most one additional sharp endpoint and the same variation bound. By RH, \(M(x)=\sum_{a\le x}\mu(a)=O_\epsilon(x^{1/2+\epsilon})\), e.g. [Titchmarsh, Theorem 14.25(C)](https://sites.math.rutgers.edu/~zeilberg/EM18/TitchmarshZeta.pdf#page=190). Partial summation now gives \(O_\epsilon(A_0^{1/2+\epsilon})\) uniformly in \(q,j\). The true signed block is bounded by that factor times a positive square norm with \(q\asymp T=S/A_0,\ 0<|j|\asymp J=K/A_0\). If \(J\) is within a fixed factor of 1, the actual nonzero integer count is \(O(J)\) on a nonempty shell. The length of the \(q\) column always tends to infinity since \(A_0\lesssim K\ll S\).

## 2. Rescaled singleton bound

Cauchy in the original \(d\)-packet costs \(F\). The exact reciprocity from bbc8f9a9 now has \(q,j\) in place of \(p,k\), and hence angle
\(-Agj\,\overline u\) modulo \(d q\); the reciprocal real phase is still a bounded-variation multiplier in \(r\) on the true right support, since \(J/T=K/S\). For \(b=(q,A)\mid A\), reduce to \(c_b=d(q/b)\) and angle
\[
x=-(A/b) jg\,\overline u\pmod{c_b}.
\]
The right prime table permanently omits \(r\mid b\) at fixed \(b\), and its native remaining gate is \(r\nmid c_b\). The \(A/b\) coefficient is a unit at \(c_b\) since \(d\) is an original \(A\)-unit. The coordinate \(x\) is nonzero since \(d\nmid jg\), although it need not be primitive.

The joint sample count for this fixed \(b\) is \(O(JN^2T/b)\). The multiplicity proof of bbc8f9a9 applies with primitive \((u,jg)\), in a box \(O(N)\) by \(O(JF)\) for an index-\(c_b\) lattice. This gives \(O_\epsilon(A^\epsilon(1+JFb/T))\) after divisor recovery of the nonzero split \(jg\); the recovery of \(\ell,t\) is unchanged. On \(b\) below a fixed constant multiple of \(NT/S\) chosen to guarantee the lower seam \(c_b\ge S\), apply pinned #516 with its frequency length exactly 1 (a smooth singleton cap supporting \(h=1\)) and \(C_b=NT/b\). The true \(r\)-weights, reciprocal real arch, and interval maximum are as in the previous singleton proof. Its squared-sample Cauchy bound, still **before** the RH coefficient \(A_0^{1/2+\epsilon}\), is
\[
\ll_\epsilon A^\epsilon
  F \sqrt{J N^2T/b}\, (NT/b) S\,
  \sqrt{1+S^2b/(NT)}\,\sqrt{1+JFb/T}.
\]
Here \(S^2b/(NT)\gg1\) even at the smallest shell; \(T\ll S\) and \(N<S\) by a power. Substitute \(J=K/A_0,\ T=S/A_0\), multiply by the RH coefficient, and divide by the original \(P^2F^3S^3/K\). This gives
\[
\ll_\epsilon A^\epsilon
 \frac{K^{3/2}}{\sqrt N\,A_0 b}\sqrt{1+KF b/S}.
\]
The \(b\)-factor is decreasing for positive \(b\), and \(KF/S\ll1\); sum over the divisor-many \(b\mid A\).

At and beyond the lower modulus seam \(b\gtrsim NT/S=N/A_0\), use \(O_\epsilon(A^\epsilon S/N)\) for the possible \(q\) in \([cT,CT]\), by counting multiples of \(b\mid A\), with \(1+T/b\ll T/b\) on every nonempty sector. Use the original positive pointwise packet bound \(S^2F^2 A^\epsilon\) before opening it, with \(O(P^2F)\) left rows and \(O(J)\) frequencies. After the RH coefficient and normalization the bound is \(O_\epsilon(A^\epsilon K^2/(N\sqrt{A_0}))\). This covers the actual dyadic seam without using #516 below its valid range.

Finally, writing \(h_H=z+\sigma+q_*-1\) and \(q_*=\log_A(PS)\), the extreme exponents of the two ratios on the fixed cutoff are \(1.5h_H-z/2-.0842=-.0001225\) and \(2h_H-z-.0842/2=-.026680\), evaluated at the maximizing box vertices. A small number of subpower losses and the \(O(\log A)\) dyads fit strictly inside these margins.

Keeping the full Ramanujan representation of 2a5ecf31 is always legitimate. If instead one removes the signed large-\(a\) part first, the remaining coefficient is the corresponding **truncated** \(a\)-sum, not the same \(c_{|k|}(m)/|k|\). The full-period Ramanujan mean-zero assertion does not transfer. The elementary pointwise divisor majorant and the printed principal/axis estimates do transfer if used on that explicitly truncated coefficient: take absolute values in \(\sum_{a\mid k,\ |k|/a\mid m}1/a\), then sum \(k\) using \(\sum_{s\mid(m,k)}s/|k|\); for \(m=0\) use the harmonic divisor sum averaged over the \(k\)-band. Those bounds do not estimate the remaining all-three-active sign.

[Exact arithmetic checker](check_first_box_primitive_p_rh_large_mobius_divisor.py).
