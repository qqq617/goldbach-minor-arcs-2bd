# True prime-column sixth trace: left and joint rational conductor cancellation

The true original-prime sixth comparison is 064dfb78. Use only its original samples and common true right-prime modes, without the mixed integer enlargement. The right-only PSD refinement was proved in 00f5ca74 using f7e1698b. Here the independent left refinement is small, and a third bound gives **joint** deletion. On the already-selected distinct \(d,\ell,p\) residual, the rational phase can be required to have **all three left primes \(d_i\) and all three right primes \(p_i\)** in its reduced denominator. Its signed complement is \(\eta M_6+O_\eta(C^4 A^{-\delta})\), for arbitrary fixed \(\eta>0\) and some fixed \(\delta>0\). This does not control the all-six-survive term or its modular frequency strata.

## 1. Same true rows, now split on the left

At true level \(c=ur\), a sample row is \(X=A g_X\bar d_X\bmod c\), with actual \(u,d_X\asymp N\) prime, \(u-d_X=\ell_X g_X>0\), \(0<g_X\ll F\), and \(\ell_X\asymp P\). Right primes \(p,q,r\asymp S\) have disjoint range from the left primes. Keep all original units, especially \((A,urd_Xp q)=1\), and exclude \(p=r\) or \(q=r\) at their own columns. The true digit cap of a common mode is \(\psi_p(a/H)\), \(0<|a|\ll_{\log}H\). Discard only the usual arbitrary-power cap tail before performing any residue refinements. Thus \(|a|,|a-b|<\min(N,S)\) whenever two digits of this cap appear together.

Let \(K^L\) have rows \((X,s)\), \(s\in\mathbb F_{d_X}\), and columns \(p\), with the original atom for digit \(a\) included precisely when \(a\bar p\equiv s\bmod d_X\). The \(s=0\) row slots are empty. Write \(G^L=(K^L)^*K^L\) in the true right-prime space. The two-digit phase for fixed distinct \(p,q\) in an edge of this Gram is \(e_{ur}(A g_X(a/p-b/q)/d_X)\), or its conjugate according to orientation. Equality of the residue labels means precisely
\[
          a q-b p=d_X k .
\]
Here \(a q-b p\ne0\) for distinct primes \(p,q\), since \(0<|a|<p\). With \(n=g_X k\ne0\), the identical phase is \(e_{ur}(A n\overline{p q})\); the factor \(d_X\) has disappeared as a rational factor before evaluating the phase. The opposite orientation conjugates this identity and no following norm changes.

## 2. Pooled fixed-\((u,p,q)\) edge estimate

At fixed \(u,p,q\), pool all true rows and digits after the exact arithmetic reduction. Keep original row labels and admissibility; the right \(r\) is still restricted to be a true prime, distinct from the fixed columns. The resulting function of \(r\) is
\[
        G^L_{pq}(r)=\sum_{0<|n|\ll_{\log}T}b_n e_{ur}(A n\overline{p q}),
                   \qquad T=FHS/N .
\]
A possible r-dependent row exclusion that could remain from its own unit conditions is vacuous by disjoint scales and true \(r\); \(p\nmid c\) and \(q\nmid c\), and any fixed forbidden right primes are enforced at the outset. Cutoffs depending on the genuine \(p\) or \(q\) remain in its own supplied cap and do not affect this independence. For each digit pair the nonzero \(a q-b p\) gives divisor-many choices of \(d_X\), then \(g_X\) divides the nonzero \(u-d_X\) and determines \(\ell_X\). Therefore
\[
                  \sum_n|b_n|\ll A^\epsilon H^2.
 \tag{1}
\]
For a fixed nonzero \(n\) choose \(g_X\mid n\) (divisor-many), so \(k=n/g_X\) is fixed. Pairs \((a,d_X)\) lie in the centered rectangle of sides \(\ll_{\log}H,\ll N\) and the lattice
\[
                     q a-k d_X\equiv0\pmod p,
\]
of determinant \(p\), since \(q\) is a unit. The determinant and dimension are for this lattice in the **two integer coordinates** \(a,d_X\). The digit \(b\) is then uniquely recovered. In the rank-two case successive minima bound the points by \(O_{\log}(HN/p)\). If all points in the centered rectangle lie on a line, any allowed vector is \(j\) times the primitive lattice generator on that line. The true prime \(d_X\) is its second coordinate and the nonzero digit \(a\) gives \(0<|j|\ll_{\log}H<d_X\); hence \(|j|=1\). An affine translated line is never used for this prime argument. This gives uniformly (since \(HN/S\gg1\))
\[
           |b_n|\ll A^\epsilon HN/S,\qquad
           \sum_n |b_n|^2\ll A^\epsilon H^3N/S .
 \tag{2}
\]
Dropping conditions on \(d_X,g_X,\ell_X\) in this *count* does not change the signed coefficients \(b_n\).

Use reciprocity at modulus \(D=p q\). The frequencies are \(-A\bar u\bar r/D\bmod1\), plus the real phase \(e(A n/(urD))\). The latter can be separated by smooth Fourier modes in \(r/S\) uniformly on \(n/T\): \(AT/(u S D)\ll_{\log}1\) by \(A F H\asymp_{\log}N^2S^2\); the coefficients have integrable suprema after taking the same bounded real derivatives as in f7e1698b, and retain the \(\ell^2\) norm (2).

Exactly as in f7e1698b, each arc \(1/T\) has at most \(A^\epsilon(1+S/\sqrt T)\) true frequencies: for the unit \(\lambda=-A\bar u\bmod D\) the congruence is \(r y=\lambda\bmod D\), \(r\asymp S\), \(y\) in an interval of length \(O(D/T)\). Dirichlet at parameter \(\sqrt{T}\) on its second center, followed by nonzero divisor factorization, gives this occupancy. The first coordinate itself is \(O(S)\), not a large translate; \(1\ll T\ll D\), and the approximating multiplier is nonzero \(<D\), so the integer factorization cannot be zero. Additive large sieve and (2) imply
\[
       \sum_{r\ {\rm true}}|G^L_{pq}(r)|^2
           \ll A^\epsilon S\sqrt T\,(H^3 N/S)
           = A^\epsilon S H^4\sqrt{\frac{F N}{H S}} .
 \tag{3}
\]
True \(r\)'s omitting either fixed right column, as well as any further true \(r\) subinterval, may be kept in this mean square. No Mellin assumption on original prime coefficients is used.

At fixed \(u\) and a triple of distinct right primes, use (1) on one edge and two copies of (3) by Cauchy in the same \(r\). There are \(O(N S^3)\) outer \(u\) and ordered right-triple labels. This gives the fully pooled distinct-right part of \(\sum_c\operatorname{tr}(G^L)^3\), divided by \(C^4\), at most
\[
        A^\epsilon \frac{H^6}{N^3}\sqrt{\frac{F N}{H S}}
             \ \le A^{-.0213075+\epsilon}.
 \tag{4}
\]
No equality restriction on the three sample rows was used. For repeated right labels the diagonal of \(G^L\) is \(\ll A^\epsilon NH\) because at each \((X,p,s)\) at most one original digit occurs. The global diagonal cube mass is at most \(A^\epsilon C S(NH)^3\), relative \(H^3/S^2\) (worst \(-.142165\)). The usual exact repeated-prime trace \(3\operatorname{tr}(D_L(G^L)^2)-2\operatorname{tr}D_L^3\), with \(D_L=\operatorname{diag}G^L\), is paid by Schatten Hölder and Young in the same unknown mass. We therefore obtain
\[
          \sum_c\|K_c^L\|_{S_6}^6
               =\sum_c\operatorname{tr}(G^L_c)^3
               \ll A^\epsilon C^4 A^{-.0213075}.
 \tag{5}
\]
This already makes a left-only sufficient deletion, independent of the right refinement; the next section proves their simultaneous form.

## 3. Double split and exact mixed selectors

The right refinement \(K^R\) (00f5ca74) has columns \((p,t)\), \(t\in\mathbb F_p\), and rows \(X\); its atom has \(t=a g_X\bar d_X\bmod p\). This note uses its established global \(\sum_c\|K_c^R\|_{S_6}^6\ll C^4 A^{-.055445+\epsilon}\). Define \(K^{LR}\) with both kinds of refined coordinates by keeping the digit atom exactly when both of those same congruences hold. Thus a cell has at most one original digit, never a newly summed weight. The four precise shapes are:
\[
 \begin{array}{c|c|c}
 \text{matrix}&\text{row labels}&\text{column labels}\\\hline
 K & X & p\\
 K^L &(X,s),\ s\bmod d_X&p\\
 K^R &X&(p,t),\ t\bmod p\\
 K^{LR} &(X,s),\ s\bmod d_X&(p,t),\ t\bmod p .
 \end{array}
\]
Their row and column dimensions are the cardinalities or indicated sums of local moduli over the **actual** sample and actual right columns; empty zero slots can be included or removed without altering norms.

At fixed \((X,s)\) with \(s\ne0\), each short nonzero digit \(a\) gives \(p\equiv a\bar s\bmod d_X\), hence \(O(1+S/N)\) right primes. This bounds the row \(\ell^1\) norm of \(K^{LR}\) by \(A^\epsilon HS/N\). At fixed \((p,t)\), \(t\ne0\), each \(g_X,a\) gives \(d_X\equiv a g_X\bar t\bmod p\), with \(O(1+N/S)=O(1)\) true possibilities; so the column \(\ell^1\) norm is \(\ll A^\epsilon FH\). No zero labels occur. Schur gives \(\|K^{LR}\|_{\mathrm{op}}^2\ll A^\epsilon FH^2S/N\). Its squared Frobenius norm is the exact atom-square sum, \(\ll A^\epsilon NSH\) per level. Consequently
\[
 \sum_c\|K_c^{LR}\|_{S_6}^6
  \ \le\sum_c\|K_c^{LR}\|_{\mathrm{op}}^4\|K_c^{LR}\|_F^2
  \ \ll A^\epsilon C^4 F^2H^5/N^4
  \ \le C^4 A^{-.341055+\epsilon}.
 \tag{6}
\]

Fix any nonempty subset of the six **vertex** cancellation predicates (three row vertices \(d_i\), three column vertices \(p_i\)). Use the refined corresponding row or column space at each selected vertex and the original space at unselected vertices. The six adjacent factors of the alternating cycle are then exactly the indicated \(K,K^L,K^R,K^{LR}\) or their adjoints. For example, in the cyclic order \(X_1,p_1,X_2,p_2,X_3,p_3,X_1\), the trace is the product of six rectangular factors of dimensions selected by the spaces on their two endpoints, with adjoints on edges traversed from a column to a row. Matrix summation imposes equality of the actual row or column identifier at each vertex, and equality of its local residue label **only** at selected vertices. Thus this is the exact masked expansion. On the distinct-\(d,p\) sample these local equalities are precisely the requested rational cancellations: reduction at a true \(d_i\) or \(p_i\) sees just its two incident atoms since all other rational denominator primes are different. No rational interpretation is needed in an auxiliary completed trace.

To retain the exact original three distinctness predicates, choose independent uniform three-color functions on the original label sets \(d,\ell,p\), separately for those three types. Keep label color \(i\) at its corresponding role \(i\) in each type; this is a diagonal orthogonal projection on its row or column space, forgetting local residue labels when testing the color. If the actual three labels in each type are pairwise distinct, acceptance probability is exactly \(3^{-9}\), by independence; otherwise it is zero. Thus multiplying the expectation by \(3^9\) imposes exactly the simultaneous original distinctness event. This is not a heuristic or a claim about random prime weights. Each realized projector is simply contractive on the corresponding two adjacent rectangular factors, so their individual full Schatten-six bounds are unchanged.

For any such realized mixed product, apply Schatten Hölder to the six factors and Hölder over the true levels. At least one factor uses a nontrivial refinement with one of the small masses (5), (6), or 00f5ca74, and all non-refined factors have mass \(M_6\). This handles every nonempty subset of predicates, including left/right intersections, at price \(\eta' M_6+O_{\eta'}(C^4 A^{-\delta})\) by Young with a uniform fixed \(\delta>0\). Take the expectation, then exact finite inclusion–exclusion over selected left/right vertices, choosing all \(\eta'\) small enough for the stated total \(\eta\). This proves the joint deletion on the true original norm, without assuming commuting signed mask removals. Only the all-six-survive rational class remains under this reduction.

[Exact heterogeneous matrices, role counts and corner audit](check-first-box-prime-column-joint-rational-conductor.py).
