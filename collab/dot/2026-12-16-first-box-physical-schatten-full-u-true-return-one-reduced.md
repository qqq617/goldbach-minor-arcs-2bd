# Complete shared-X return to true units, and one independent vertical

Use the published true-level full-grid one-axis comparison and
[its collision absorption](2026-12-16-first-box-physical-schatten-full-u-collision-absorption.md).
Keep all original numerators, native four nonzero angles,
eight distinct right primes and the entire shared \(X\)
completion on the unamplified \(R\asymp S\) scale.
The statement here **regroups the omissions before taking
any bound**. It is not a comparison of separate signed
artificial-\(R\) sectors from previous decompositions.

First, each fixed choice of principal or nonprincipal local
waves at the six right primes returns exactly to
\(R\) coprime to the full squarefree product of the original
nine primes, with the original smooth positive \(R\) measure.
Second, in the ensuing local expansion take five pure
additive factors and one independent vertical factor
(\(v\mid V\) in one of the six slots, with no \(H,d\)
dependent \(Z\)-gate in that factor). The corresponding signed
block on the true levels has bound
\[
        \ll L+\sqrt{L\,M_{\rm nat}},
 \qquad L=A^\epsilon N^2S^7H^4(1+H^2/S)(1+S/N),             \tag{1}
\]
where \(M_{\rm nat}\) is the **same unchanged native
one-axis auxiliary Schatten-fourth sum**, with its original
weights. Thus this ordinary one-reduced sector can be
absorbed by Young alongside the other sectors; (1) is not
a standalone upper bound \(O(L)\) independent of \(M_{\rm nat}\).
It neither estimates the fully unreduced D8 term nor claims
that \(H,d\)-dependent vertical blocks satisfy (1).

## 1. Entire centered X factors before any omission

Let \(\mathcal M=u\prod_{i=1}^4 D_i=u\prod_i p_iq_i\);
all nine primes are distinct at the true source. In
[the common X identity](2026-12-16-first-box-physical-schatten-raw-all-principal-x.md),
with the left-projection updates in
[the full-u chart](2026-12-16-first-box-physical-schatten-full-u-projected-four-active-x.md),
\(\widehat F(X/\mathcal M)\) is the transform of one function
\(F(R)\): it contains \(R^2\), the actual original smooth
positive weight on \(R\asymp S\), and the two actual n-integrals.
All other labels, actual angles and any \(t,j\) indices are
fixed at this step; \(F\) does not depend on the chosen X-omission.
The additive \(s\)-sum first gives the exact factor
\(u\,1_{A_*=0}\) and the remaining \(u\)-local centered wave
\(1_{X+T B=0\ (u)}-1/u\).
All \(R\) support is positive and bounded away from zero.
Extend \(F\) by zero outside this genuine arch support; in
particular \(R=0\) is not a returned geometric value.

Write for one prime \(v\) and one given read \(c_v\)
\[
  A_v(x)=1_{x+c_v=0\ (v)}-\frac1v,\qquad
  D_v(x)=1_{x=0\ (v)}-\frac1v,\qquad
  \beta_v=\frac{v1_{c_v=0\ (v)}-1}{v-1}.
\]
At a six-right local Kummer split the principal wave is
\(\beta_v D_v\), and the nonprincipal wave is \(A_v-\beta_vD_v\)
(equivalently the full nonprincipal multiplicative sum).
Either whole wave has additive mean zero, for **all** \(c_v\),
including zero. The outer \(p_2,p_4\) waves are just \(D_v\).
The \(u\) wave is \(A_u\) with its actual shifted read,
which depends on the masks but is fixed here.
There is exactly one whole wave at every prime. In particular,
we do not use a single term of a centered expansion in place
of the whole wave.

For any choice of those principal/nonprincipal branches set
\(G(X)=\prod_{v\mid\mathcal M}G_v(X\bmod v)\), and use
the normalized additive transform
\[
 \widehat G(k)=\mathcal M^{-1}\sum_{x\bmod\mathcal M}
                    G(x)e_{\mathcal M}(-kx),\qquad
 \widehat F(t)=\int_{\mathbb R}F(R)e(-tR)\,dR .
\]
The exact signed regrouping by the same returned \(R\) is
\[
 \begin{split}
 \sum_{X\in\mathbb Z}\widehat F(X/\mathcal M)G(X)
    &=\sum_{R\in\mathbb Z}F(R)\,\mathcal M\widehat G(R),\\
 \mathcal M\widehat G(R)
    &=\prod_{v\mid\mathcal M}
          v\,\widehat G_v\!\left(R\overline{\mathcal M/v}\right).
 \end{split}                                                     \tag{2}
\]
The first formula is additive expansion of the finite periodic
function followed by Poisson
\(\sum_X\widehat F(X/\mathcal M)e(kX/\mathcal M)
=\mathcal M\sum_{m}F(k+\mathcal M m)\).
The second is CRT with the normalized local additive Fourier
transform at period \(v\). Since every \(\widehat G_v(0)=0\),
**all** \(R\) divisible by any of the nine primes cancel,
including the already unsupported \(R=0\). This is pointwise
in \(F\) and in all other labels, with the same \(F(R)\)
in each contribution to that R. It shows why the full
omission sum matters, and requires no equality of
arch weights at *different* returned \(R\)'s or inversion
of any nonunit \(R\). Rank subtractions have not yet
been estimated separately.

For a true unit \(R\) put \(a_v=R\overline{\mathcal M/v}\bmod v\).
The exact three possible local factors in (2) are
\[
          e_v(a_v c_v),\qquad
          \beta_v,\qquad
          e_v(a_v c_v)-\beta_v ,
\]
for unsplit \(A_v\), principal and nonprincipal, respectively.
For outer \(D_v\) the factor is 1. In particular the
nonprincipal factor splits on the actual unit support as
\[
       e_v(a_v c_v)+\frac1{v-1}
                   -\frac{v}{v-1}1_{v\mid c_v}.
 \tag{3}
\]
All reads \(c_v\) at the six right primes are the local
unit times \(V Z_v\) given by the original CRT separation;
\(V=v_{\rm lift}\) or \(w_{\rm lift}\).
Thus the last gate is exactly
\(1_{v\mid V}+1_{v\mid Z_v}-1_{v\mid V}1_{v\mid Z_v}\).
The same vertical choice is possible in the principal
\(\beta_v\), with opposite sign. Select only the independent
\(1_{v\mid V}\) atom in this note.
The even read \(Z_{q_{i+1}}=u d_{i+1}\) has no nonzero
multiples of \(q_{i+1}\) on its effective \(d_{i+1}\) range;
when carrying the full angle identity those possible
nonzero multiples are in negligible Schwartz tails.
No artificial \(R\)-divisibility gate remains after (2).
In particular the \(R\)-hit estimate in the omission-by-omission
ordering is a different subseries.

## 2. Exact one-reduced reconstruction with native caps

Keep exactly one independent vertical and take the pure
additive term from the other five right factors.
That choice has the actual sign and bounded single-prime
coefficient \(v/(v-1)\) from (3) or its principal counterpart;
these coefficients live **on the removed right prime**.
If the vertical slot is odd, use the exact whole odd p/q
swap putting its one remaining pure odd factor on \(p_i\);
if it is even, it is the \(q_{i+1}\) slot. No other slot
or its right-unit gate is exchanged. On the vertical slot
only, the complete \(d\ne0\) sum now gives \(-W_0\)
because its gate has no \(H,d\) dependence.
All nonvertical angles and original digit caps are left
unchanged. The source's harmless common numerator cutoff
can be kept angle independent and compared to the native
table by arbitrary Schwartz accuracy; it is not a cap on
any artificial branch.

In cluster \(i=1,3\), write \(D_i=b_o f_o\) for the odd
vertical and pure factors, \(D_{i+1}=b_e P_e\) for the
even reduction, and \(V=b_o b_e b\). There is at least one
pure odd prime in each cluster. As in the exact h-return
of [two reduced](2026-12-16-first-box-physical-schatten-full-u-two-reduced-x.md),
the full \(H_i=u h+\text{class}\) progression completes
against \(e_{f_o}(R b h\overline{P_e})\); the \(D_i\) sampling
Jacobian cancels \(1/D_i\). It recovers \(n_i=b_o a_i\)
with \(P_e a_i=R b\bmod f_o\). The other numerator is
\(n_{i+1}=b_e a_{i+1}\) and the exact relation is
\(P_e a_i-f_o a_{i+1}=R b\).
The surviving odd/even \(d\)-twists reconstruct the **native**
\(e_{q_i}(\pm n_i d_i\bar p_i)\) (and analogous even slot),
by this same integer relation modulo each retained
twisting prime. This step does **not** replace the unreduced
pair by a positive frequency cap or change a real high-pass hat.
The remaining \(u\) phases give the identical additive
projection after combining the two rank masks, since
all \(R\) are now true units and the true alignment
\(A_*=0\) is exactly the second \(u\) edge combined with the first.
If one of the reconstructed lifts is zero, the two rational
labels in that cluster are equal, and their disjoint right
denominators and short numerators force both zero, killed
by the additive projector. This justification is only
after combining the masks, not for individual additive
rank pieces.

With one common eight-color selector, the three unreduced
corners are now the genuine colored copies of the same
native \(d\ne0\) table, with unchanged cap positions and unit
gates. Apparent orientation conjugations/adjoints are dealt
with after forming these identical native copies.
The remaining corner is a reduced prime table \(B\) with
digit coefficient \(O(A^\epsilon H)\) after summing removed
prime weights, preserving \(q_v\nmid uR\) in that
local sum. No \(\kappa\)-omitted prime weight is left on
any unreduced corner. The return weight remains precisely
\(R^2\) times the native smooth \(R\)-weight before inserting
the two \(R\)-Fourier kernels, not a new power of \(R\).
Thus the measure after returning the matrix trace is
the same as \(M_{\rm nat}\).

## 3. Mixed-energy absorption on the unchanged measure

Use counting measure in each matrix and the same nonnegative
level weights as \(M_{\rm nat}\) in all energies below.
For any orientation put \(B\) next to one unreduced corner
\(U\) in the trace, with the other two denoted \(D,E\).
The genuine reduced degree bound of two reduced gives
\(\|B\|_{\rm op}^2\ll A^\epsilon C H^4 S/u\).
(The usual left zero-frequency row is excluded by projection;
the right prime-fraction bucket proof uses only true units.)
The unchanged native off-origin \(m=2\) moment plus its
genuine \(B_0\) bound gives
\(\sum \|U\|_F^2\ll A^\epsilon(1+S/N) C^2(SH)^2\).
The \(X=0\) cancellation is made on the **actual** unreduced
angular corner before that estimate; the smooth-\(R\) weights
are identical in the other factors. Hence either adjacent
mixed product satisfies
\[
            \sum\|BU^*\|_F^2
       \quad\text{or}\quad \sum\|B^*U\|_F^2
                     \ll L .
\]
Indeed multiplying gives ratio
\((H^2/S)(1+S/N)\) against \(\mathcal V_4\), which is
dominated by the stated \(L/\mathcal V_4\).
Frobenius Cauchy now bounds the signed mixed trace by
\(\sqrt L(M_4(D)M_4(E))^{1/4}\).
Use the exact original-weight colored decomposition from
[collision absorption](2026-12-16-first-box-physical-schatten-full-u-collision-absorption.md)
with eight colors in place of seven. The needed four-mark
cancellation and native \(j\le6\) uniform bounds are unchanged.
It yields the estimate (1) after the same common color average.
For a finite number of these single-vertical sectors one may
absorb the \(\sqrt{L M_{\rm nat}}\) term with any prescribed
small coefficient on \(M_{\rm nat}\), paying a constant times L.
No \(M_{\rm nat}\)-independent sector bound is asserted.

When all six slots select pure additives the same exact
return leaves all four original corners unreduced and is
the original signed distinct-eight block again.
It is not an estimate or cancellation of that block.
The checker verifies (2), local zero frequencies and true
same-R cancellation with independent smooth-mode values, and
the mixed-energy exponent. It does not test the analytic
estimates merely by sampling them.


[Exact local Fourier and same-R checker](check-full-u-true-return-one-reduced.py).
