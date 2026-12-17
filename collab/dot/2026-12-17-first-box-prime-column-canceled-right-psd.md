# True prime-column sixth trace: PSD split removes any rational right-prime cancellation

Use the original true levels, rows and right columns of 064dfb78, and the exact distinct-\(d,\ell\) restriction of 1e6452c6. This note uses the **fully pooled** edge estimate, before restoring prime distinctness, from the proof of f7e1698b. No new estimate for the cycle with all three rational right factors surviving is asserted.

For arbitrary fixed small \(\eta>0\), the signed union of all actual cancellations of a right prime from the reduced rational phase is bounded by
\[
       \eta M_6+O_\eta(C^4 A^{-\delta})
 \tag{1}
\]
for a fixed \(\delta>0\), where \(M_6=\sum_c\operatorname{tr} B_c^3\), \(B_c=K_c K_c^*\) is the same original true-sample matrix, and \(C=NS\). Thus in the remaining genuine distinct-three cycle the three rational right primes can all be required to survive. This does not delete a local **modular** frequency at \(u\) or \(r\); those are different predicates.

## 1. Exact PSD refinement at every true level

For actual row \(X=A g_X\bar d_X\bmod c\) and true right prime \(p\nmid c\), split its original column into columns indexed by \((p,t)\), \(t\in\mathbb F_p\), with entry
\[
 K_c^{\mathrm{ref}}\bigl(X,(p,t)\bigr)
 =\sum_{\substack{a\ne0\\ a g_X\overline{d_X}\equiv t\ (p)}}
       \psi_p(a/H)e_c(aX\bar p).
\]
After the original rapid tail truncation, \(|a|\ll_{\log}H\ll p\) and there is at most one \(a\) in this residue class. This split uses the original caps and weights for each column; \(p\)-dependent scalar weights, if present, stay in those caps. Define \(L_c=K_c^{\mathrm{ref}}(K_c^{\mathrm{ref}})^*\), and write \(B_c^{(p)},L_c^{(p)}\) for the corresponding contributions of the prime \(p\). Both \(B_c\) and \(L_c\) are positive semidefinite. Opening the split edge gives the exact predicate \(p\mid W=g_Xd_Y a-g_Yd_X b\) on its two original digit terms. This is pointwise on the actual signed expansion. For distinct right primes and true left units, as in 0cd9eb01, this event is equivalent to the disappearance of that right prime from the reduced rational denominator. No rational interpretation of this event is needed when primes repeat.

At each actual row, \(L_c(X,X)\ll A^\epsilon SH\): equality of the two local residue labels at the same row is exactly equality of its two short digits. Therefore \(\sum_c\operatorname{tr}L_c\ll A^\epsilon C^2H\).

## 2. Close the full pooled Schatten-three mass of the refinement

Let \(M_L=\sum_c\operatorname{tr}L_c^3\). First restrict the row expansion to three distinct \(d\)'s. At fixed \(u,X,Y,Z\), f7e1698b before the distinct-prime restoration bounded the **pooled** product of the three \(L\) edges using two actual \(r\) mean squares and one pointwise \(H^2\) envelope. This bound requires distinct true \(d\)'s at each edge to ensure \(W\ne0\) and to use their squarefree product in the reciprocal phase. It did not require distinct \(\ell\)'s: the bound on row labels per fixed \(u\) only uses divisors of \(u-d\); the lattice, local inverse, right coefficient, and \(r\)-arc estimates use \(g,d\) and \(u\), without comparing two \(\ell\)'s. Thus the pooled, distinct-\(d\) expansion (with or without distinct \(\ell\)'s) contributes at most \(C^4 A^{-.055445+\epsilon}\).

For the remaining terms take finite inclusion–exclusion on the three actual \(d\)-edge equalities. If one also partitions on \(\ell\)-edge equalities, every nonempty joint intersection works identically. Equality predicates on an edge pinch \(L_c\) to blocks of equal specified labels. Each pinching \(J_c\) remains PSD, with the same trace. A \(d\)-block has divisor-level size; an \(\ell\)-block has \(O(F)\) rows; simultaneous equality only reduces block size. Hence
\[
    \|J_c\|_{\mathrm{op}}\ll A^\epsilon FSH,\qquad
    \sum_c\operatorname{tr}J_c^3
       \ll A^\epsilon C^4 F^2H^3/N^2.
\]
Every nonempty intersection is an exact signed trace of three edge matrices, at least one of them pinched. Use Schatten-three contraction for the other pinches, Hölder over the three factors and over \(c\), then Young. The contribution of each intersection is bounded by a chosen small coefficient of \(M_L\) plus the same displayed paid mass. Taking all fixed coefficients small enough proves
\[
              M_L\ll C^4 A^{-.055445+\epsilon},
 \tag{2}
\]
since the corner for \(F^2H^3/N^2\) is \(-.066425\). No subtraction or estimate of repeated right labels is required in obtaining this pooled bound.

## 3. Add the exact row restrictions and signed canceled-edge predicates

For a fixed nonempty set of selected canceled right edges, first allow all right-prime triples. The resulting mixed product has precisely \(L_c\) in each selected edge and \(B_c\) in each other edge. To enforce the original pairwise distinct \(d\)'s and \(\ell\)'s, apply finite inclusion–exclusion to the six edge equality predicates. In any member of this equality expansion, each actual edge matrix is its own appropriate pinching, with no new prime mask. Global Schatten Hölder and pinching contraction bound the absolute signed level sum by
\[
             M_L^{j/3} M_6^{1-j/3},\qquad
             j=\#\{\text{selected canceled right edges}\}\ge1 .
\]
Use (2) and Young (or (2) directly for \(j=3\)). The finite union constants are fixed. It remains to restore distinct **right** labels in each such fixed cancellation subset. Do this only after the row inclusion–exclusion has been recombined into its exact distinct-\(d,\ell\) event; no individual row-equality intersection needs a distinct-\(d\) bound.

## 4. All repeated-right intersections on the recombined distinct rows

For each actual \(c\) the known \(B\) column/row envelopes are
\[
 \sum_X |T_p(X)|\ll A^\epsilon NF,\quad
 \sum_X |T_p(X)|^2\ll A^\epsilon NFH,\quad
 \sum_p |T_p(X)|\ll A^\epsilon S,\quad
 \sum_p |T_p(X)|^2\ll A^\epsilon SH .
\]
On two rows of distinct true \(d\)'s we have
\[
 |L_c^{(p)}(X,Y)|\ll A^\epsilon H,\qquad
 \sum_p |L_c^{(p)}(X,Y)|\ll A^\epsilon H^2,\qquad
 \sum_{X:\,d_X\ne d_Y}|L_c^{(p)}(X,Y)|\ll A^\epsilon FH^2 .
 \tag{3}
\]
For the first bound fix \(a\) and recover the unique allowed \(b\bmod p\), using \(p\nmid g_Yd_X\). For the second, freeze a digit pair: \(W\ne0\) precisely because the two \(d\)'s are distinct and \(0<|a|<d_X\); count its prime divisors. For the row sum, freeze \(g_X,a,b\); \(p\mid W\) fixes \(d_X\bmod p\) since \(p\nmid g_Y b\). There are \(O(1+N/S)=O(1)\) representatives in the true \(d_X\) interval per such choice and \(\ell_X\) is then fixed. This row sum bound itself does not need a nonzero \(W\), but we apply it on the recombined distinct rows. Both orientations obey (3). For an unrestricted third prime edge, the summed absolute value is at most \(SH A^\epsilon\), whether it is \(B\) (row Cauchy) or \(L\) (since \(H^2\le SH\) in (3)).

In the following bounds sum over the true levels, divide by \(C^4\), and suppress \(A^\epsilon\). All absolute estimates keep the recombined distinct-row requirements and allow dropping other positive count restrictions, not signed masks.

* If all three primes coincide and exactly one edge is \(L\), use its per-\(p\) bound \(H\), the two \(T_p\) column \(\ell^1\) norms at its endpoints, and the squared column norm on the remaining row. Result: \(F^3H^2/S^2\).
* If all coincide and two edges are \(L\), use their bounds \(H^2\), sum the shared row at cost \(N\), and use two column \(\ell^1\) norms for the \(B\) endpoints. Result: \(F^2H^2/S^2\). If all three are \(L\) use \(H^3\) and the row count \(O(N^3)\) per level; result: \(H^3/S^2\).
* If the two same-\(p\) edges are both \(B\), the lone \(q\) edge must be selected \(L\). Sum \(q\) using \(H^2\) from (3). The shared row of the two \(B_p\)'s gives a squared column norm, and the remaining two rows their \(\ell^1\) column norms. Result: \(F^3H^3/S^2\).
* If precisely one of the two same-\(p\) edges is \(L\), call the common endpoint \(Y\), say the product is \(L_p(X,Y)B_p(Y,Z)\) times the \(q\) edge \(Z,X\). Sum \(q\) using \(SH\), then at fixed \(Y,p\) the \(X\) sum is \(FH^2\) and the \(Z\) sum is \(NF\). The remaining \(\sum_{Y,p}|T_p(Y)|\) is \(O(NS)\). Result: \(F^2H^3/(NS)\), whether the \(q\) edge was \(B\) or \(L\).
* If **both** same-\(p\) edges are \(L\), sum \(q\) at \(SH\) even if the third edge is ordinary \(B\). At fixed \(Y,p\) use both \(FH^2\) row sums. There are \(O(NS)\) choices of \(Y,p\) per level. Result: \(F^2H^5/(N^2S)\).

The worst exponents in this order (counting the all-\(L\) option separately) are \(-.211595,-.239430,-.142165,-.058960,-.076560,-.061140\). Thus all actual repeated-right restorations are negligible. Finally perform finite inclusion–exclusion over the three canceled-edge predicates to remove their signed union, with Young coefficients chosen before this fixed finite sum. Equations (1)–(2) establish the claimed reduction. The remaining phase has all three true \(p_i\) in its rational reduced denominator; no estimate for this bulk is implied.

[Exact mixed products and corner audit](check-first-box-prime-column-canceled-right-psd.py).
