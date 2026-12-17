# True prime-column sixth trace: joint removal of common \(d\) and common \(\ell\) sample labels

Work in the original-prime sixth comparison [from the direct R comparison](2026-12-17-first-box-prime-column-sixth.md); do not widen the outer integer column, change the true sample, or add angular D8 projections. At true level \(c=ur\) an actual row \(X=A g\bar d\bmod c\) recovers its true labels \(d,g,\ell\), with \(u-d=\ell g\), \(g\ll F\), \(\ell\asymp P\), \(d\) a true prime, and all original caps and powers as before. In the schematic discussion, positions \(X,Y,Z\) refer to these actual row labels on the same level.

In the genuine signed distinct-three prime cycle it is sufficient to keep **three pairwise distinct \(d\) labels and three pairwise distinct \(\ell\) labels**, both requirements simultaneously. The two families are actual row coincidences, not closeness of modular residues or lifts. The conclusion does not assert that the three \(g\)'s or digit values differ, or that any three right-coordinate residues differ. It leaves the full signed wide cycle with the stated actual left labels distinct, not a three-way average of absolute values.

## 1. Exact row pinching before prime distinctness

Let \(K\) be the actual prime-column matrix, \(B_c=K K^*\) on sample rows, \(G_c=K^*K\) on true right primes; \(M=\sum_c\operatorname{Tr} B_c^3=\sum_c\operatorname{Tr}G_c^3\). In the unfiltered row expansion, the \(X,Y,Z\) term is \(B_c(X,Y)B_c(Y,Z)B_c(Z,X)\). On each of its three edges there are two possible predicates: equality of the \(d\) label and equality of the \(\ell\) label. Take exact finite inclusion–exclusion on these six predicates, including all intersections.

In a specified intersection the matrix at each constrained edge is the pinching of \(B_c\) to the block partition of equal \(d\), equal \(\ell\), or simultaneous equality at that edge. Unconstrained edges keep \(B_c\). This is a pointwise indicator equality on the raw row matrix, not a projection imposing any condition on a prime label. Each pinched matrix remains positive semidefinite and has trace \(\operatorname{Tr}B_c\). Since a nonzero \(u-d\) has divisor-many actual \(g\)'s, a \(d\)-block has \(A^\epsilon\) rows; an \(\ell\)-block has \(O(F)\) rows; both labels fix the row. Thus all are of size \(O(A^\epsilon F)\). The original pointwise row envelope \(\sum_p|T_p(c,X)|^2\ll A^\epsilon SH\) gives for any nontrivial pinching \(J_c\)
\[
 \|J_c\|_{\rm op}\ll A^\epsilon F S H,\qquad
 \sum_c\operatorname{Tr}J_c^3
 \ll A^\epsilon F^2S^2H^2\sum_c\operatorname{Tr}B_c
 \ll A^\epsilon C^4\,F^2H^3/N^2 .
\]
In every nonempty intersection the whole signed level sum is a trace product of the three edge matrices, at least one pinched. For the other two factors, even if also pinched, use Schatten-three contraction (a pinching is an average of conjugations by block signs). Hölder on each trace and over levels bounds its absolute value by
\[
 A^\epsilon (C^4 F^2H^3/N^2)^{1/3} M^{2/3}.
\]
Young pays the intersection with any chosen small coefficient on the same unknown \(M\). The exact worst exponent in the paid mass \(F^2H^3/N^2\) is \(-.066425\). This is valid whether several opposite-type labels appear on different edges or both appear on one edge.

## 2. Intersections with prime repeats

To infer the row deletion in the *distinct-prime* cycle, it is not enough to subtract a signed union of row masks from an unfiltered trace. For each nonempty row intersection separately, we also bound its same-prime contributions; for these absolute upper bounds one can keep just one selected row relation. No other signed conditions are dropped.

If all right prime labels equal, the terms are products of nonnegative \(|T_p|^2\), and the existing paid column diagonal applies with the row masks simply restricting the count. If exactly two of the right primes equal \(p\) and the other is \(s\ne p\), cyclically name the rows so the absolute product is
\[
        A_p(X)W_{ps}(Y)W_{ps}(Z),\qquad
        A_p(X)=|T_p(c,X)|^2,\quad W_{ps}(Y)=|T_p(c,Y)T_s(c,Y)|.
\]
Use \(\max_{c,p}G_c(p,p)\ll A^\epsilon N F H\) and \(\sum_c\operatorname{Tr}G_c\ll A^\epsilon C^2H\) from the original diagonal proof.

* If the selected row predicate joins \(Y,Z\), it is equality within a row partition of max size \(O(A^\epsilon F)\). At fixed \(p,s\), block Cauchy bounds the two \(W\) factors summed over each common block by \(O(A^\epsilon F)\sum_Y W_{ps}(Y)^2\). The unbound \(X\) sum is \(G_c(p,p)\). Sum in \(s\) using \(\sum_s|T_s(c,Y)|^2\ll A^\epsilon SH\), and then in \(p\). The result on each level is \(\ll A^\epsilon F S H\sum_pG_c(p,p)^2\).
* If the selected predicate joins \(X,Y\) (the \(X,Z\) case is its mirror), first bound \(\sum_Z W_{ps}(Z)\le\sqrt{G_c(p,p)G_c(s,s)}\le G_{\max}\). For a fixed row \(X\), there are at most \(A^\epsilon F\) compatible \(Y\)'s. For each such \(Y\) the remaining sum over \(s\) satisfies \(\sum_s W_{ps}(Y)\le |T_p(c,Y)|\sum_s |T_s(c,Y)|\ll A^\epsilon H S\). This gives \(\ll A^\epsilon F S H G_{\max}\sum_{X,p}A_p(X)=A^\epsilon F S H G_{\max}\operatorname{Tr}G_c\). It is precisely a mixed \(X\)-to-\(Y\) count; a column average on \(Y\) is not assumed.

In the first case also bound \(\sum_pG_c(p,p)^2\le G_{\max}\operatorname{Tr}G_c\). Both cases, summed over levels and divided by \(C^4\), cost \(\ll A^\epsilon F^2H^3/(NS)\), with worst exact exponent \(-.076560\). Arbitrarily many other row predicates in the same intersection can only shrink these nonnegative bounds. Since every repeated-prime intersection is now paid, subtract it from the corresponding whole-prime signed intersection of §1 to control the exact distinct-prime intersection. Finite inclusion–exclusion over the six actual row predicates, followed by Young, yields the claimed joint deletion. There is no all-distinct-prime covariance estimate in this argument.

[Exact edge/prime intersections and power audit](check-first-box-prime-column-row-label-overlaps.py).
