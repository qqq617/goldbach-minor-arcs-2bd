# True-level repeated star in the one-axis comparison

In the exact positive full-grid one-axis \(u\)-projection
comparison, before any shared \(X\) transform, take actual
\(u\asymp N,\ R\asymp S,\ (u,R)=1\) (integer \(R\) allowed).
Consider the full trace of the four true \(d\ne0\) angular
tables. In each corner the two right primes are distinct and
are units at \(uR\). Suppose a single designated prime \(p\)
appears in **all four corners**. The four other slots may be
all different or may repeat in any prescribed pattern.
Then the signed contribution of this family is
\[
                 \ll A^\epsilon (N/H^2+N/S)\mathcal V_4,
                 \qquad \mathcal V_4=N^2S^7H^4 .
\]
In particular this includes the five-prime multiplicity
\((4,1,1,1,1)\). It does not bound configurations with
maximum multiplicity less than four. These are the true
coprime levels of the positive broadened norm; there is no
artificial post-\(X\) nonunit \(R\) in this proof.

## 1. Actual physical angular table and band

Use one exact common role-color partition, assigning one color
to the shared \(p\) and different colors to the classes of
other equal primes. This preserves every equality and required
inequality with its fixed probability. Same-role primes are
summed once and shared in their indicated slots. At fixed
\((u,R,p)\), a singleton color can first be summed in its own
corner matrix. For a fixed other \(q\) its matrix is
\(T_p T_q-B_{0,pq}\) in physical \(X\bmod c\), \(c=uR\);
for a singleton color it is the sum of this expression
over its allowed \(q\)'s. Conjugations and actual right caps
are transported with the slots. Here \(T\) denotes the
actual one-prime cap and \(B_0\) the genuine complete
same-lift angular table, not a Fourier truncation invented
for this proof. Since \(p,q\) are actual units at \(c\),
at physical \(X=0\) both Poisson representatives are zero
on the true short ranges, so the **nonzero-angle** table
itself is negligible there. Thus use the off-zero physical
restriction in both summands, and add back only the
negligible actual \(X=0\) value. This is exact up to stated
Schwartz tails, and not omission of a Fourier zero class.

For fixed \(p\), the two additive coordinates
\(\theta_x=x\bar p/u\bmod1\), \(\theta_y=y\bar p/R\bmod1\)
stand for the corresponding exact CRT grids (absorbing
the fixed unit multipliers). They are independent
permutations of the uniform \(u,R\) grids even for composite
\(R\), since \(p\) is a true unit. Their sum is
\(\theta_p=X\bar p/c\bmod1\). At mode scale \(L=H\) or \(H_0\)
the ordinary smooth p cap \(G_{p,L}\) is
\(O_A(L(1+L\|\theta_p\|)^{-A})\). The harmless constant
digit subtraction, if an ordinary cap is written separately,
is handled as a separate product of a scalar and one
single-prime sum below. At physical \(X\ne0\), the usual
Poisson-divisor estimate, valid on nonunits too, gives
\[
 \sum_p (1+L\|\theta_p\|)^B |G_{p,L}(c,X)|^2
                          \ll A^\epsilon S L,
 \qquad
 \left|\sum_q T_q(c,X)\right|\ll A^\epsilon S .
\]
Indeed a short p band gives \(p\mid X+c k\) in
\(O(S/L)\) possible short k's (and dyadic tails);
\(X+c k\ne0\). The displayed square bound follows by
one more factor \(L\); the absolute q sum is the same
pointwise divisor bound. Cylindrical coordinates from
\(\theta_x,-\theta_y\) divide into \(m=\lceil L\rceil\)
uniform boxes. A fixed difference of those boxes
is a direct sum of row/column-disjoint blocks, each
of area \(O(c/L^2)\). Tails in the difference are
Schwartz, as before. The \(X\ne0\) mask affects at most
one physical position and removes it inside its same
block, respecting the direct sums. Projection on the
full \(u\)-axis is taken **after** the block estimate
and is a contraction; there is no assumption it
preserves each block.

The same-lift term has the **same genuine p band**.
For a mixed pair \(L_p,L_q\in\{H,H_0\}\), put
\(L=\max(L_p,L_q)\); physical representatives obey
\(p q n=X+c k\), with \(|n|\) of scale \(N/L\), and
amplitude \(L_pL_q\), uniformly Schwartz.
Then \(\|\theta_p\|\le |q n|/c\) and
\(|k|\ll(1+|n|L/N)S/L\). For fixed \(p,X\ne0\),
\(p\mid X+c k\) gives one k class mod p, and each
nonzero integer \(X+c k\) determines only divisor-level
many \(q,n\). On the actual ranges this gives
\[
 \left|\sum_q B_{0,pq}(X)\right|,
       \ |B_{0,pq}(X)| \ll A^\epsilon
                  L_p L_q (1+L\|\theta_p\|)^{-A}.
\]
For the weighted sum of squares over \(p,q\), or over
\(p\) with the indicated q-sum, start with the
\(O(S/L)\) true k's and recover \(p,q,n\) from that
nonzero integer. Uniform tails are summed by dyadic
\(n\) length and sufficient Schwartz decay (arbitrary
polynomial tails already negligible). This gives
\(A^\epsilon S(L_p L_q)^2/L\) for either weighted
square sum. The p-band area bound and \(m=\lceil L\rceil\)
therefore apply to the genuine B0 part without any
assumption on an \(n\)-Fourier mask. In particular this
does not estimate a raw \(B_0(0)\) by a divisor of zero.
All true mixed caps can be split into finitely many
\(L_p,L_q\) choices after the exact angular identity.

## 2. Singleton versus fixed-q per-corner fourth bounds

For a singleton color q-sum, the main \(G_{p,L}T_i\)
part has per-block squared Frobenius \(\ll A^\epsilon C S^2\),
and total weighted block energy over \((u,R,p)\)
\(\ll A^\epsilon C^2 S^2 H L\).
For the latter use the pointwise weighted p-square bound
above and exact single-q label injection:
for true \(c\asymp C=NS\), \(a/q\ne a'/q'\) with
short nonzero digits have cross numerator \(\ll HS\ll c\),
so no equal residues. Full counting-measure
Parseval gives \(\sum_{u,R}\|T_i\|_F^2\ll A^\epsilon C^2 S H\).
For a **fixed** \(q\) making a shared role, with total
sum over \(q\) in the fourth budget, use
\(|T_q|\ll H\) in a block, giving per-block
squared Frobenius \(\ll A^\epsilon C H^2\);
the total energy over \((u,R,p,q)\) has the same
\(C^2 S^2 H L\) bound by summing the single-q
Parseval energy. Neither estimate needs a two-table
aggregate or moment at \(X=0\).

A fixed band is an orthogonal direct sum of its
blocks, so its Schatten fourth norm is bounded by
the maximum block squared Frobenius times the sum
of block squared Frobenius norms. Remove the band
difference by weighted Hölder and its rapid tails
as in the ordinary p-band proof. Thus the aggregated
fourth powers (over \((u,R,p)\) or \((u,R,p,q)\)
respectively) are
\[
                     \ll A^\epsilon C^3S^4H^2,
                \qquad\ll A^\epsilon C^3S^2H^4 .
\]
For \(B_0\) the corresponding bounds are both at most
\(A^\epsilon C^3 S (L_pL_q)^4/L^3
 \le A^\epsilon C^3 S H^5\), smaller than either.
If a p cap has been split into a full real cap and
its scalar zero term, that scalar contributes a
single q sum; Parseval and Frobenius fourths give
at most \(C^3 S^3H^2\) over p (singleton q-sum),
or \(C^3 S^2 H^2\) over p,q (fixed q),
also smaller. All statements remain valid for the
full-u projected corner matrices by contraction.
No \(X=0\) raw moment is needed.

## 3. Actual other-role multiplicities

For fixed \((u,R,p)\), use Schatten Hölder on its
four projected corner matrices before taking absolute
values of different role sums. If another prime role
occurs \(r_j\ge2\) times, sum its shared \(q\) in
\(\sum_q\prod_{i\in j}\|A_{p,q}^{(i)}\|_{S_4}\).
Hölder gives \(S^{1-r_j/4}\) times the product of
the \(r_j\) fourth roots of the fixed-q fourth
sums. Singleton roles were already aggregated in
their own corner. Carry out the one outer Hölder
over \((u,R,p)\). Let \(r\) be the total number of
slots with repeated other roles and \(g\) their
number. Relative to the all-singleton budget
\(C^3 S^4 H^2\), the cost is at most
\[
                    S^{g-r/4}(H^2/S^2)^{r/4}.
\]
The possibilities are \((g,r)=(0,0),(1,2),(1,3),
(1,4),(2,4)\). Their respective factors are
\(1,H/\sqrt S,H^{3/2}/S^{5/4},H^2/S^2,H^2/S\).
On the actual first-box range all are
\(O(1+H^2/S)\), and hence the relative bound is
\(N/H^2+N/S\). Both are negative powers uniformly
(the worst is \(-.009840\)). This is an actual
same-one-axis projected trace estimate, not a
pointwise absolute cap assumption for unpaired
right roles.


[Finite CRT, divisor-band, and corner checker](check-full-u-repeated-four-star.py).
