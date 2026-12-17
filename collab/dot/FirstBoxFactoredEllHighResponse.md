# A strict high g-response part of the factored ell-dual

Use the genuinely factored parent and exact shifted ell dual of 89999ff9 (inherited from 4c12e45d), with any of its retained actual \(\delta\le A^{.10}\). This is an **independent linear spectral selector per common real mode**. It does not inherit or impose the \(h+h_g\) masks of the weighted quadratic energy. For actual \(v=\nu+s j/\delta\), define
\[
             H_p(v)=\sum_{\substack{g\ \text{in its signed dyad}\\(g,p)=1}}
                       a_g e_p(-v\bar g),\qquad |a_g|\ll_\epsilon A^\epsilon .
\]
We pay the entire true part \(|H_p(v)|\ge A^{.002}\sqrt G\) in these modes, including the regular both-active restriction. The flat part is not estimated here.

## 1. Exact inverse tenth moment at composite p

By complete additive orthogonality modulo the actual integer \(p\), its 10th moment is bounded in absolute value by \(p A^\epsilon\) times the number of ten signed unit samples \(g_i\) in the dyadic range satisfying
\[
               \sum_{i=1}^5\bar g_i-\sum_{i=6}^{10}\bar g_i
                                   \equiv0\pmod p .
\]
All \(g_i\) are units at \(p\), so clearing their signed product gives a numerator of integer size \(O(G^9)\). Uniformly in the box, \(9\log_A G\le9(.027835)+o(1)=.250515+o(1)\), while \(p\asymp S\) has exponent at least .29989. Thus the congruence is an exact rational equality of the corresponding signed inverse sums. In the actual mode separation the \(g\)-cap is compact on its nonzero signed dyad; any common relative \(A^\eta\) effective truncation allowed by a Schwartz envelope can take \(\eta\) small enough that \(9(.027835+\eta)<.29989\). The Fourier and Schwartz modes do not add further g-denominators or affect the exact unit gate. All coefficients may be arbitrary bounded signed or complex numbers at this stage.

Let \(D\) be the least common multiple of \(|g_1|,\ldots,|g_{10}|\). For any prime \(\lambda\) dividing a denominator, its maximum valuation must occur in at least two slots. Otherwise, after multiplying the rational equality by \(D\), exactly one summand is a unit modulo \(\lambda\), a contradiction. Thus
\[
                   D^2\mid \prod_i|g_i|,\qquad D\ll G^5.
\]
For each \(D\) each signed \(g_i\) is a signed divisor of \(D\), giving at most \(O_\epsilon(A^\epsilon)\) choices for the whole fixed-length tuple at that \(D\). Summing \(D\) yields \(O_\epsilon(A^\epsilon G^5)\) tuples. We have proved the genuine complete bound
\[
                   \sum_{v\bmod p}|H_p(v)|^{10}
                        \ll_\epsilon A^\epsilon p G^5 .
\]
There is no prime assumption on \(p\).

## 2. Shifted-window normalization

For a fixed \(j=dp\), true tag \(\delta\mid p\) and shift \(s\bmod\delta\), the \(\nu\)-window has length \(O(FS A^\eta)\) by the true ell arch, and \(v=\nu+s j/\delta\). Complete period counting and the 10th moment give
\[
 \sum_{\substack{\nu\ {\rm in\ the\ window}\\
                  |H_p(v)|\ge A^{.002}\sqrt G}} |H_p(v)|^2
       \ll_\epsilon
        A^\epsilon (FS)G\, A^{-.016}.
\]
Indeed use the 10th moment divided by the eighth power of the threshold, with \(O(F A^\eta)\) repetitions of a complete p-period. This holds uniformly for a shifted interval, even across the actual p residue boundary. Effective-window truncation and the arbitrary power ell-Schwartz tail are as in 89999ff9.

Retain the exact both-active masks, which are invariant under the true shift \(v=\nu+s j/\delta\) and independent of \(g\). Any extra high-response selector is simply a restriction in the **first** Cauchy factor. For each tag, the true \(p\)-multiplicity \(O(S/\delta)\) and its \(\delta\) shifts, followed by the same disjoint translated-window bound on the second Kloosterman factor (89999ff9), give
\[
 |\mathscr T^{\rm high}_\delta|
       \ll_\epsilon A^\epsilon A^{-.008}\,
                  \frac{\sqrt{NG/F}}{\delta}\,{\cal M}_\delta^{1/2}.
\]
Here \({\cal M}_\delta\) is the full energy of the **same** distinct right-pair weighted table on the moduli with \(\delta\mid p\). The published Parseval/#516 estimate and repeated \(j,\delta\) divisor multiplicities give \(\sum_\delta {\cal M}_\delta\ll_\epsilon A^\epsilon N^2S^6K^2\). Summing these actual signed tags with Cauchy in \(\delta\), using \(\sum_{\delta\ge1}\delta^{-2}=O(1)\), proves normalized ratio
\[
              \ll_\epsilon A^\epsilon A^{-.008}
                                    \frac K{\sqrt N}\sqrt{G/F}
                          \quad\text{against }N^2S^3 .
\]
The worst enclosing exponent is \(.007710-.008=-.000290\). In particular no power premise on the small-tag short weighted energy is needed for the high-response portion. The complementary true flat \(H_p\) remains open, and the nonlinear frequency split is not applied in the separate shifted-energy representation.

[Exact signed inverse and denominator energy checker](check_first_box_ell_high_response.py).
