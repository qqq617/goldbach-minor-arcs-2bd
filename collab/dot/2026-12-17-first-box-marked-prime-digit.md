# First-box 56: all original digits divisible by the true marked prime of \(e\)

This is a direct use of the original first-square nonzero digital phase, independently of the [pooled short-digit comparison](2026-12-17-first-box-pooled-original-digit.md). It pays **all** \(P_0\mid k\) for the genuine marked prime \(P_0\mid e\) of the original common modulus \(\ell=D_5e\). In particular it supersedes the old partial \(e\mid k\) estimate, including on the top original right-product boundary. It does not bound the unit digit bulk, any later artificial digit, E2, D8, or the frozen pointwise theorem.

## 1. The two marked prime factors are original labels

Use [446 §1, equation (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/446-six-remaining-right-factorizations-in-two-boxes.md) and [531 §1, equation (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/531-only-one-right-pair-in-the-first-box.md). On the actual remaining type \(56\), \(\ell=D_5e\), the type-5 factor \(D_5\) is true prime of exponent in \([.199815,.20006]\), and
\[
 e=j_0P_0,\qquad P_0>A^{.034}\ {\rm true\ prime},\qquad
 a=\log_A j_0<.00262,\qquad \eta=\log_A e\in[.06245,.0625].
\]
Both marked primes are uniquely determined by \(\ell\) on this support: two possible \(D_5\)'s would have product larger than \(\ell\), and two true primes larger than \(A^{.034}\) would have product larger than \(e\). In particular \(P_0\ge A^{.05983-o(1)}\); \(P_0,D_5\) are distinct and both exceed \(j_0\). The genuine support may retain this strengthened \(\ell\)-predicate at the original positive enlargement. The proof in [the original factor-retention note](2026-12-17-first-box-original-ell-factor-retention.md) remains valid with it: the complete unit-class variance is nonnegative at each \(\ell\), its allowed outer factor can be majorized by the same one, and all mixed-period error estimates there are uniform in \(\ell\). We do not assert a new signed truncation at that earlier variance stage.

Let \(P,N,S,M,C=NS\) be the original scales, \(MN\asymp_{\log}A\), \(H\asymp_{\log}PS^2/M\), with \(u,d\asymp N,\ p,r\asymp S\) the actual primes, \(p\ne r,\ u>d,\ u-d=g\ell\). All primes are the original ones not dividing \(A\), with \(P\ll N\ll S\). The primitive digit \(k\ne0\) is the original nonzero \(m\)-Poisson term in [517 §2, equation (3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) after all the same mean compensations in [(1) of the pre-absolute determinant note](2026-12-17-first-box-pre-abs-double-centered-determinant.md). The conjugate orientation swaps copies. The literal \(k=0\) term does not reappear at any step.

## 2. Exact quotient before the projective fourth moment

More generally fix one distinguished row divisor \(b\mid\ell\) and one dyadic range \(b\asymp B\). Select exactly \(b\mid k\), with no new dependence on the active \(p\). Write
\[
 v=\ell/b,\qquad j=k/b\ne0,\qquad g'=gb,\qquad
 v\asymp R=P/B,\quad g'\ll N/R,\quad u-d=v g'.
\]
In the actual marked-prime application \(b=P_0\) and \(v=D_5 j_0\). We may split both product scales into logarithmically many intervals. The exact original factor from (1), before its original weights, is
\[
 \frac{M w(\ell/P)}{b v p r}\;
 \widehat\psi\!\left(\frac{jM}{v p r}\right)
 e\!\left(\frac{A j}{u v p r}\right)
 e_{ur}(A g' j\,\overline{dp}).
 \tag{1}
\]
In particular the new real arch and digit shape depend on \(v\), not on the lifted \(b\) separately. Extract \(M/(P S^2)\), since \(b v=\ell\asymp P\); the leftover \(P w(\ell/P)/(b v)\) remains in the true outer row. Under the same tail and common smooth mode extraction as 517 §2, the digit scale is
\[
                     H_1\asymp_{\log}R S^2/M\asymp_{\log} H/B.
\]
The original real phase has dimensionless derivative scale \(A H_1/(N R S^2)\asymp_{\log}1\). Separating the \(u/N,v/R,p/S,r/S,j/H_1\) variables on the unchanged compact boxes leaves only common smooth digit caps and the actual bounded \(p\)-coefficients, uniformly across rows, as required in 515. Equivalently one can first retain a true effective compact digit cap using the original rapid tail and pay the arbitrarily small power derivative overhead there. Factors enforcing \(b\), \(v\), \(u,d,r\), and the physical weights never enter the table as independently varying digit profiles.

For a fixed lifted \((u,d,v,g',r)\), \(b\mid g'\), so there are divisor-level many original lifts \(g=g'/b,\ell=bv\). This accounting is valid with arbitrary bounded original row signs independent of the active \(p,k\), so it also bounds the sum of absolute values taken on the original selected inner sums row by row. There is no extra \(B\) multiplier, and no \(1/b\) gain after common normalization. The entire sample of lifted positions has at most \(A^\epsilon N^2S\) positions because \(v\mid u-d\ne0\), and the omitted repetitions are exactly those already paid in the original center accounting.

To invoke the projective moment, send each lift to
\[
     c=ur,\qquad x\equiv A g'\bar d\bmod c,\quad 0<x<c.
\]
No nonunit inverse is used: \(d\) is a true prime distinct from \(u\), smaller than \(r\), \(c\) is coprime to \(A\), and \(0<g'\ll N/R\ll u,r\). Thus \(x\ne0\bmod c\). Given \(c,x\), choose \(r\) (divisor-level), hence \(u\). If two pairs \((g'_1,d_1),(g'_2,d_2)\) occur then \(c\mid g'_1d_2-g'_2d_1\); this integer is \(O(N^2/R)<c\). Both fractions \(g'_i/d_i\) are primitive since \(g'_i<d_i\) and \(d_i\) is prime. The two pairs therefore agree. In each image \(g',u,d\) fix \(v=(u-d)/g'\), and \(b\) is again divisor-level by the previous paragraph. The excluded right prime in the table \(p\nmid c\) is exactly \(p\ne r\), since \(p>u\).

The table now has the form of [516 equation (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/516-simultaneous-multiples-in-the-fourth-moment.md), with a full right size parameter \(S\), level \(C=NS\), and digit \(H_1\). We use the projective moment and the normalized argument of 517 §§3–4, **not** a reapplication of the whole input proposition 517 §1 at \(v\) in place of the original \(\ell\). Its former \(q\)-range for the earlier first-square theorem is irrelevant here since the original variance and mean terms have already been treated at \(\ell\). Hölder and the exact sample multiplicity give
\[
 \begin{aligned}
 \mathcal R_b^4
 &\ll_\epsilon A^\epsilon (N^2S)^3 C^2
       (S H_1)^2(1+S^2/C),\\
 \left(\frac{\mathcal R_b}{N^2S^2}\right)^4
 &\ll_\epsilon A^\epsilon
          (H_1^2/S+H_1^2/N).
 \end{aligned}                                                      \tag{2}
\]
This is an upper bound for the selected original digit row norm, after \(M/(P S^2)\) is taken outside. Multiplying back gives the original target \(MN^2/P\) with the fixed power saving below. Nothing relies on cancellation between different physical rows or on the pure diagonal of a substitute comparison.

## 3. Actual range and exact remaining digit gate

Use [534 equation (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/534-the-unique-short-direction-in-the-first-box.md), the independent enclosing corner \(z\le.29005,\ \sigma\le.300185,\ \pi\le .5\), and the original \(a<.00262\) of 531. For \(b=P_0\), \(\log_A R=d_5+a\), and
\[
 h_1=\log_A H_1=z+\sigma+\pi+a-1\le .092855.
\]
In particular \(1\ll H_1<S^{1-\epsilon_0}\), \(SH_1<C<S^3\) with fixed power margins, and \(N/R\ll A^{.090235+o(1)}\) lies below both actual true prime intervals. The lower bound \(h_1\ge .08979+o(1)\) is enough for the ordinary \(H_1\ge1\) requirement. Substituting the simultaneous expressions for \(h_1\) gives the two fourth-exponent maxima
\[
        2h_1-\sigma\le -.114475,\qquad
        2h_1-z\le -.104340.
\]
Thus the original **linear normalized row norm** in (2) costs at most \(A^{-.026085+\epsilon}\). For \(b=e\) one may put \(a=0\) in these scale expressions; its linear max is \(-.027395\). It is already included in \(P_0\mid k\).

The type-5 prime does not divide any retained nonzero \(k\) because its minimum exponent \(.199815\) strictly exceeds the original maximum \(h=.152735\); cap tails are arbitrary-power small in the original comparison as usual. The complementary pure source can therefore impose \((k,D_5P_0)=1\), or equivalently \((k,\ell)=(k,j_0)\) on the original rows. This cut is compatible as a disjoint union with the literal low-\(k\) cut \(0<|k|\le A^{.0271}\) of the pooled note, since \(P_0\ge A^{.05983-o(1)}\). The logarithmically larger general-GCD projections of that other note are not used to claim a bound for the remaining true units.

[Exact finite quotient, image and corner tests](check-first-box-marked-prime-digit.py).
