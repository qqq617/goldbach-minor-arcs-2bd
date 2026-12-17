# True one-axis (3,2,1,1,1) angular trace

Use the full-grid one-axis comparison **on the true
coprime levels before shared-X Poisson**, as in
[fourfold star](2026-12-16-first-box-physical-schatten-full-u-repeated-four-star.md)
and [triple star](2026-12-16-first-box-physical-schatten-full-u-repeated-triple-star.md).
Here \(u\asymp N,\ R\asymp S,\ (u,R)=1\), \(c=uR\asymp C=NS\),
and the matrices are the actual nonzero-\(d\) angular
corners with distinct right primes in each corner.
For the occurrence pattern \((3,2,1,1,1)\), let \(p\)
be the prime in three corners and \(q\) the one in two.
Both placement types, one or two corners in common, satisfy
\[
 \ll A^\epsilon\left[
          (H/H_0)^2{N\over H^2}+{\sqrt N\over H}
                    \right]\mathcal V_4,\qquad
             \mathcal V_4=N^2S^7H^4 .
\]
The two exponents are at most \(-.009130\) and \(-.007265\),
respectively, both genuine savings relative to \(\mathcal V_4\).
The bound is on the entire specified physical pattern (including
any rational label coincidences), not with a later rational
mask inserted. It treats no other multiplicity pattern or
artificial post-transform \(u\mid R\) levels.

## 1. Conditional angle bounds

Use one exact ordered five-color selector for \(p,q\) and
the three singleton roles. The full cap of a corner is
the actual product \(T_{r_1}T_{r_2}\), or the singleton
aggregate in a free slot. Its \(d\ne0\) part is that
product minus the true \(B_0\) same-angle table.
Exclude physical \(X=0\) in these two parts only
because the **actual** \(d\ne0\) table there is negligible
(short representatives both zero). It is a physical point
exclusion, not a Fourier mask. Each corner is subsequently
projected on the full \(u\) axis, or equivalently one can
keep the two \(I-J_u\) factors around the trace.

For a fixed \(p\), use the uniform p-CRT grids and common
\(m=\lceil H_0\rceil\) boxes of triple star. A p band has
Schwartz tails with the band difference, at true cap
amplitude at most \(H\), and block area \(O(C/m^2)\).
The corresponding B0 term has the **same p band** at
amplitude \(\ll A^\epsilon H^2\): \(p q n=X+c k\)
has one allowed k residue mod p in its true
\(O(S/\max(L_p,L_q))\) main range, and then at most
divisor-level many \(q,n\) from \(X+c k\ne0\).
Schwartz n tails allow arbitrary decay with the p-band
difference. In particular at fixed \(p,X\ne0\)
\[
          \sum_q |B_{0,pq}(X)|^2
                \ll A^\epsilon H^4 w_p(X)^2,\qquad
                 w_p=(1+m\|\theta_p\|)^{-B}
\]
for any fixed \(B\) and with the actual mixed caps.
Weighted square aggregation over \(p\) or \(p,q\) is
as in fourfold star, and never uses a divisor of 0.
For fixed \(X\ne0\), \(\sum_q|T_q(X)|^2\ll A^\epsilon SH\)
and \(|T_i(X)|\ll A^\epsilon S\) for singleton aggregates.
Therefore a corner with \(q\) and a singleton, no
fixed \(p\), has
\(\sum_q|T_q T_i-B_{0,q,i}|^2\ll A^\epsilon S^3H\),
since the B0 pointwise square sum with q fixed-role
aggregation is \(\ll A^\epsilon SH^3\).
All arrays in these inequalities are restricted to
off-zero physical \(X\), as the actual angular
tables permit.

## 2. p and q meet once: conditional q Cauchy in the forest

The corner roles are
\(A=(p,q), B=(p,i), C'=(p,j), D=(q,k)\) in any
ordering, where i,j,k are the three singleton colors.
Expand the three p-corners into a band term (full p
cap times the other cap or B0 with its own band), or
a scalar digit p term. Let \(\epsilon_A,\epsilon_B,
\epsilon_{C'}\) record the scalar choices. For every
fixed configuration of blocks in the **p** grids,
Cauchy in q gives
\[
 \begin{split}
     &\sum_q\|A_{\rm block}\|_F^2
         \ll A^\epsilon(C/m^2) S H^3 H^{-2\epsilon_A},\\
     &\sum_q\|D_{\rm block}\|_F^2
         \ll A^\epsilon(C/m^2) S^3 H .
 \end{split}
\]
The first may keep arbitrary band decay for
\(\epsilon_A=0\). Indeed the ordinary A part uses
\(|G_p|^2\sum_q|T_q|^2\) or the scalar bound; the
B0 \(H^4\) conditional estimate is no larger than
\(SH^3\). The second comes directly from the
pointwise q/singleton estimate, even though its
block is in the **p** grids, not the q grids.
Thus their two roots cost
\(\ll A^\epsilon C S^2 (H/m)^2 H^{-\epsilon_A}\).

Expand the two full-u kernels \(I-J_u\); if \(k'\)
are \(J_u\), their block op price is \(m^{-k'}\).
The three possible band edges and four unbroken
connections are the original eight endpoint cycle
with the D angle removed and some other edges
missing, hence a forest, as in triple star.
A complete block of \(B\) fixes \(1+\epsilon_B\)
components, giving multiplicity
\(m^{k'+\epsilon_A+\epsilon_{C'}}\) over other boxes,
and symmetrically for \(C'\).
Their actual band-Frobenius total square over
\((c,p,\text{blocks})\) is \(\ll A^\epsilon C^2 S^2H^2\),
with rapid offsets, using pointwise weighted
p-square and single-prime Parseval; this includes
the cheaper actual B0 band. A scalar choice costs
\(C^2S^2H\), by single-prime Parseval and the p
choices, with no band needed. Hence Cauchy for
\(B,C'\) after the q sum gives their total root
product
\[
  A^\epsilon C^2 S^2 H^2
       H^{-(\epsilon_B+\epsilon_{C'})/2}
       m^{k'+\epsilon_A+(\epsilon_B+\epsilon_{C'})/2}.
\]
Together the scalar factors and \(m/H\ll1\)
absorb the multiplicity beyond \(m^{k'}\),
which is exactly paid by the rank factor.
Summing the true offsets gives
\((H/H_0)^2 A^\epsilon C^3 S^4H^2\).
This proof does not require \(D\)'s box ends to
be independently free in a special degenerate
configuration; it uses its pointwise q Cauchy
on the actual fixed boxes.

## 3. p and q meet twice: stacked operator bounds

Now \(A_q,B_q\) are two actual \(p,q\) angular corners,
the other corners \(U=(p,i)\), \(V=(j,k)\).
For fixed \((u,R,p)\) and any actual orientation,
\[
 \left\|\sum_q A_q A_q^*\right\|_{\rm op},
 \quad \left\|\sum_q A_q^* A_q\right\|_{\rm op}
                             \ll A^\epsilon C S H
\]
and likewise for \(B_q\).
For the main part \(T_p T_q\), Cauchy in q at two
physical cells gives \(SH\) from the two pointwise
q-square sums. The absolute row and column sums
of \(T_p\) are respectively \(O(A^\epsilon R)\)
and \(O(A^\epsilon u)\), by the uniform p grids
and cap tails (the scalar subtraction has the
same bound). Schur gives the claim; cells \(X=0\)
were already removed in the exact angular decomposition.
For the B0 part its conditional square sum above
gives \(H^4 w_p(x,y)w_p(x',y)\) as a two-cell
bound. The p-band row and column sums of \(w_p\)
are \(O(R/m),O(u/m)\), so Schur bounds the stack
by \(C H^4/m^2\ll C S H\) on the stated scales.
The sum of both parts follows by
\(\sum(A+B)(A+B)^*\preceq2\sum AA^*+2\sum BB^*\),
and similarly for the adjoint stack. Full-u projection
preserves these upper stack bounds by \(0\preceq
\widetilde\Pi_u\preceq I\), not by assuming it
preserves angle-band structure.

If the two \(p,q\) corners are adjacent, the
stacked product \( \sum_q A_q B_q^*\) (or its
adjoint orientation) has operator bound \(CSH\)
by the two stack operators. Pair with the two
other Frobenius norms. If opposite, Cauchy on
the two matrix-product Frobenius factors uses
\(\sum_q\|A_q U^*\|_F^2\le CSH\|U\|_F^2\),
and similarly for the other, giving the same
per-\((c,p)\) bound \(CSH\|U\|_F\|V\|_F\).
These are mixed-matrix bounds; the two \(p,q\)
caps may differ.

Now actual \(U\) has aggregate squared Frobenius
\(\ll A^\epsilon C^2 S^2H^2\) over \((c,p)\),
from pointwise p-square times single-prime
Parseval and its smaller B0 band.
The unshared free \(V\) has aggregate squared
Frobenius \(\ll A^\epsilon (1+S/N) C^2 S^3H^2\)
over \((c,p)\): there are \(O(S)\) extra p choices,
and off-zero fixed-cap #585 plus its genuine
off-zero zero-angle sum gives the rest.
Cauchy yields relative
\(\frac{N}{\sqrt S H}\sqrt{1+S/N}\ll\sqrt N/H\).
Finally sum the finite placement cases and
the same color expectation. This completely
accounts for the two placements of this specified
multiplicity pattern without dropping any
rationally equal labels in its full trace.


[Exact placement and exponent checker](check-full-u-repeated-three-two.py).
