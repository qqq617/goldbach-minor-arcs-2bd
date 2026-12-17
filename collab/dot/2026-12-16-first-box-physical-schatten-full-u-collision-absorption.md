# True one-axis comparison: all repeated labels and original-weight sufficiency

Use the **same original true-level full-u auxiliary norm** as
[the composite-lattice layouts](2026-12-16-first-box-physical-schatten-full-u-repeated-lattice.md)
and [the two-edge layouts](2026-12-16-first-box-physical-schatten-full-u-repeated-two-edges.md).
It has \(u\asymp N\) prime, integer \(R\asymp S\), \((u,R)=1\),
\(c=uR\asymp C=NS\), right primes unit at \(c\), actual
\(d\ne0\) angular matrices, and full additive left
projection \(\widetilde\Pi_u\). Nothing here asserts an
estimate of the common shared-X nonzero mode, or of the
trace at artificial noncoprime levels. Bounds below
are **before** such transforms.

Put \(\mathcal V_4=N^2S^7H^4\) and
\[
       L=A^\epsilon\mathcal V_4(1+H^2/S)(1+S/N).
\]
The maximal relative exponent in \(L\) is
\(+.015420+\epsilon\), below \(+.016\).
With \(M\) the original full true-level one-axis
Schatten-fourth sum and \(D^{(u)}_8\) its signed term
with eight distinct right prime labels (original weights),
we obtain
\[
       |D^{(u)}_8|\ll M+L,\qquad M\ll |D^{(u)}_8|+L.            \tag{1}
\]
In particular only an original-weight distinct-eight
bound on this **auxiliary** norm remains sufficient;
we do not supply it. This is not an identification
with the original problem's two-unit-projected distinct
trace. It adds a diagonal and repeated-label transfer on
the one-axis norm.

## 1. The true fixed-pair Frobenius bound and j≤4

Let \(A_{pq}\) denote one corner with both primes fixed,
before or after the full additive left contraction.
For each true \(c\) we have
\[
    \|A_{pq}\|_F^2\ll A^\epsilon C H^2,\qquad
    \sum_{p,q}\|A_{pq}\|_{\mathrm{op}}^2
       \ll A^\epsilon C S^2(H^2/N)(1+H^2/S).                 \tag{2}
\]
Indeed for the ordinary product of two true single-prime
caps the two short numerators give distinct Fourier
labels modulo \(c\). Equality implies equality of their
cross numerators \(aq\pm bp\), because these differ
by \(O(SH)\ll c\); then reduce modulo \(p,q\), and both
digit differences are \(<\min(p,q)\). Thus ordinary finite
full-grid Parseval gives \(O(CH^2)\) for the square norm.
Subtracting its single physical origin entry or restricting
off-origin cannot increase Frobenius. For the genuine
same-lift term \(B_{0,pq}\) on \(X\ne0\), write \(pq n=X+c k\)
and \(J=\max(L_p,L_q)\) for the actual two cap lengths.
The nonnegligible \(n\)'s have scale \(N/J\), and the
representative map \(n\mapsto X\bmod c\) is injective
on a fixed small-power enlargement of that range
(\(pq\) is a unit, range \(\ll c\)); weights are
\(O(L_pL_q)\) with Schwartz tails. Summing those tails,
its squared norm is \(O(A^\epsilon N J^3)\le O(A^\epsilon C H^2)\).
We need no bound of \(B_{0,pq}(0)\); the physical
origin of the actual \(d\ne0\) table is negligible
as in the fourfold-star proof. Contraction yields
the same Frobenius bound after projection.

The second line of (2) is the **sum of individual
op bounds**, not a conclusion from a stack op bound.
In the composite-lattice proof, the original main
product has per-pair \(O(C f_u f_R)\) squared op
bound by the individual finite frequency Schur
row/column estimate. The origin matrix has squared
op bound \(O(H^4)\). The genuine mixed \(B_0\) has
per-pair squared op bound
\(O(A^\epsilon J^4 f'_u f'_R)\) by the simultaneous
physical angular window lattice. Summing exactly
those per-pair bounds as in its (2) and (3) proves
the second estimate in (2).

For any fixed colored layout of \(2\le j\le4\)
distinct right roles, a corner sees exactly two
different prime labels. Hölder in all \(j\) roles
and levels, using \(|\operatorname{Tr}(A_1 A_2^*
A_3 A_4^*)|\le\prod_i\|A_i\|_{\mathfrak S_4}\),
has factors \(\sum\|A_i\|_{\mathfrak S_4}^4\)
bounded by
\[
 S^{j-2}\underbrace{\sum_{u,R,p,q}\|A_{pq}\|_{\mathfrak S_4}^4}
 _{\displaystyle\ll A^\epsilon C^3 S^2 H^4(1+H^2/S)/N}.
\]
In fact \(\|A\|_{\mathfrak S_4}^4\le
\|A\|_{\mathrm{op}}^2\|A\|_F^2\), then apply (2)
and \(O(C)\) levels. Arbitrary outside role restrictions
can be dropped at this positive Hölder step;
a vertex's caps do not involve those outside labels.
For \(j=4\) this is
\(\ll A^\epsilon\mathcal V_4(1+H^2/S)\),
and \(j<4\) only reduces it. Thus no classification
or equality mask on rational fractions is needed
to finish the small role counts.

For \(j=5\) the possible multiplicities are the
[four-star](2026-12-16-first-box-physical-schatten-full-u-repeated-four-star.md),
[(3,2)](2026-12-16-first-box-physical-schatten-full-u-repeated-three-two.md),
and \((2,2,2,1,1)\) of the composite lattice.
For \(j=6\) they are the [triple-star](2026-12-16-first-box-physical-schatten-full-u-repeated-triple-star.md)
and all double/other two-edge layouts. All these
bounds are on the *entire* angular patterns so
also allow equal rational frequency labels where
they occur. Multiplying each allowed prime-slot
weight by an arbitrary coefficient of modulus at
most 1 independent of \(c\) and the cell preserves
the proofs: the cap envelopes, arithmetic same-lift
bounds and off-origin moments are uniform for the
fixed-cap single-color arrays. The bounds also
permit distinct such arrays for the different
corners and different actual cap choices in each.
Thus the total \(j\le6\) budget is \(O(L)\).

## 2. The translated isolated one-edge absorption

This is the finite argument of
[the two-unit seven-absorption note](2026-12-16-first-box-physical-schatten-seven-absorption.md),
now with the proved repeated budget on this different
auxiliary norm. For a fixed coloring the single repeated
prime \(p\) occurs in two matrices \(A_p,B_p\);
the remaining matrices are \(D,E\) with both roles
aggregated. They are all from the same genuine angular
mapping and same one-axis contraction. In the adjacent
case, Frobenius Cauchy with the stack
\(\sum_p A_p B_p^*\) (or its transposed orientation)
gives \(\ll\sqrt L (M_4(D)M_4(E))^{1/4}\), where
\(M_4(U)=\sum_{u,R}\|U_{u,R}\|_{\mathfrak S_4}^4\).
The positive squared stack energy expands on the same
true levels into four projected angular corners,
with at most six roles, since each stack variable
has two occurrences. This remains true if the two
stack variables coincide; it then has one fourfold
prime. The exact finite equality patterns of the
other four slots are split before the already proved
low-count bounds.

For opposite vertices, use Cauchy over \((u,R,p)\)
on the two products (e.g. \(A_pD^*,B_pE^*\)). One
squared product sum is
\(\sum_{u,R}\operatorname{Tr}((\sum_p A_p^*A_p)D^*D)\),
and therefore \(\ll\sqrt{L\,M_4(D)}\) by Frobenius
Cauchy on this PSD stack (its energy is again a
full unchanged four-corner trace with \(\le6\)
roles). The other is symmetric; thus the same bound
holds in both placements. Mixed corner cap arrays,
adjoints, and orientations are allowed by (2) and
the earlier specific layouts. No auxiliary projection
on the short-frequency supports has been introduced.

## 3. Original rather than unknown color weights

Use the exact angular bilinear mapping
\[
    U_{\alpha,\beta}=\widetilde\Pi_u
     \Big[\sum_{p\ne q}\alpha_p\overline{\beta_q}\,
                  U^{\mathrm{raw}}_{pq}\Big]
\]
at each true level, with its fixed original caps,
unit gates, and **true** \(d\ne0\) mask. Bilinearity
includes the actual B0 subtraction. In particular
\(p\ne q\) is enforced **before** any selector expansion.
The slot weights include the original weights
through their bounded normalized versions. For
a random independent seven-coloring of primes,
write \(1_{\mathrm{col}(p)=i}=1/7+\varepsilon_i(p)\).
Every colored two-slot aggregate corner is
\(7^{-2}U_{\alpha,\beta}\) plus at most three
error tables, each with one or two centered
selector slots, with the same physical projection.
If the corner is an adjoint, transpose, or complex
conjugate in the matrix calculation, perform the
same decomposition before that operation; its
norm is unchanged.

For the fourth trace of any error table every
corner has at least one marked slot, so four or
more marked slots altogether. In the seven- and
eight-distinct families at most two slots are
non-singleton; some marked slot is therefore an
actual singleton. Its centered color kills the
expectation exactly, by conditioning on all other
primes. No independence between selector functions
at the *same* prime is claimed. The remaining
\(j\le6\) terms for every realized coloring have
the uniform budget \(L\). Minkowski on the joint
level/color \(L^4(\mathfrak S_4)\) gives for each
remaining color table
\((\mathbb E M_4(D))^{1/4}\ll M^{1/4}+L^{1/4}\),
and similarly for E. Average the preceding stack
bound over the same shared coloring and apply
probability Cauchy. Recovery of each seven-label
layout uses only the fixed factor \(7^7\), giving
\[
                   |D^{(u)}_7|\ll L+\sqrt{LM}.
\]
Now \(M=D^{(u)}_8+D^{(u)}_7+D^{(u)}_{\le6}\);
Young absorbs \(\sqrt{LM}\) for either requested
direction in (1). Nothing replaces one or both
native prime weights in the remaining \(D^{(u)}_8\).
This argument neither estimates the fully distinct
term nor assumes averaging away its centered signs.


[Finite projected-stack, role, and selector checker](check-full-u-collision-absorption.py).
