# True-level two separate repeated edges: exact one-axis angular trace

Use the true levels and actual \(d\ne0\) corners of
[the composite-lattice layouts](2026-12-16-first-box-physical-schatten-full-u-repeated-lattice.md).
Here \(u\asymp N\) is prime, \(R\asymp S\) may be
composite, \((u,R)=1,\ c=uR\asymp C=NS\), and all
right primes are units at \(c\). The full additive
left contraction is \(\widetilde\Pi_u=I-\mathbf1\mathbf1^*/u\);
the right coordinate is the full \(R\) grid. This note treats
only \((2,2,1,1,1,1)\) with two repeated-prime *different*
corner edges, on the original levels before shared-X
Poisson. These edges are disjoint or share one corner.
Respectively the bounds relative to \(\mathcal V_4=N^2S^7H^4\)
are
\[
 A^\epsilon(1+S/N),\qquad
 A^\epsilon(1+S/N)(1+H^2/S+H/H_0).
\]
Maximal costs are \(+.010235,+.015420\), not power savings
against \(\mathcal V_4\), but below its \(+.016\) allowance.
They estimate the whole specified physical layouts.

## 1. Actual mixed caps and the single anchor moment

Order the right roles with a shared six-color selector
(as in the linked lattice note). At each corner keep
\(U_{pq}=T_pT_q-B_{0,pq}\) at \(X\ne0\); the actual
\(d\ne0\) table at physical \(X=0\) is negligible, so
the single physical-cell restriction belongs before
each additive projection. Repeat only the actual
allowed mixed real cap choices; all ordinary full
caps \(G_{p,L}\) have Schwartz bands of width \(1/L\)
and amplitude \(L\), \(L\in\{H_0,H\}\).
The ordinary nonzero-digit correction, if present, is a
scalar \(O(1)\) term and has no active band.

This gives the following nonnegative weight bound for
each term of the trace expansion, still at off-zero
physical cells. A repeated-prime occurrence contributes
\(L\) and its true angular band, or a scalar of
size \(O(1)\) (no band). Each singleton slot is either
its ordinary collective single-prime table in absolute
value, or one of the following **explicit replacements
only in a B0 term**.
* At a repeated \(p\)+singleton \(i\) corner, the actual
  summed same-lift term has amplitude \(O(A^\epsilon L_pL_i)\)
  with a Schwartz \(p\) band at \(\max(L_p,L_i)\).
  Use \(L_p\) and the (no smaller) band at \(L_p\)
  for the repeated factor, and a constant \(H\) for
  the singleton. No \(T_i\) is factored from \(B_0\).
* At a two-repeated-prime corner use two active
  factors with amplitudes \(L_p,L_q\) and their
  respective bands, valid because the actual \(B_0\)
  simultaneously has both bands at \(\max(L_p,L_q)\).
* At an isolated singleton+singleton corner use
  \(O(A^\epsilon SH)\) for the off-zero collective
  \(B_0\), split into two constants \(\sqrt{SH}\).

These are the genuine \(pq n=X+c k\ne0\) same-lift estimates
of the [fourfold-star identity](2026-12-16-first-box-physical-schatten-full-u-repeated-four-star.md);
cap dyadic tails follow from the true short \(n\) range
and original Schwartz weights. In particular the bound
for a raw \(B_0(0)\) is never needed. Decompose the active
bands at width \(2^\nu/L\) and allow a fixed power of
\(U=\max 2^\nu\) below, later absorbed with large Schwartz
decay. Only finitely many angular and ordinary cap
subtractions have been taken.

Expand each of the two left \(\widetilde\Pi_u\) insertions
as \(I-J_u\), with entries \(1/u\) for \(J_u\). The two
right insertions are \(I_R\). Take the absolute value
termwise of this fixed sign expansion. In **each** term
there are four singleton factors (true tables or
the stated constants). By AM-GM replace their product
by the average of their four fourth powers. One
physical corner containing that selected factor is now
the fixed anchor. At fixed \(c\), \(X\) at this anchor
is off-zero. The total available fourth moment for
each selected factor over its anchor and all levels is
\[
  \ll A^\epsilon (1+S/N) C^2(SH)^2.                 \tag{1}
\]
For an ordinary true table use off-zero fixed-cap #585
at \(C=NS\), with divisor-level level multiplicity.
For constants \(H,\sqrt{SH}\) this follows just by
\(O(C^2)\) choices of \((c,X)\). Non-anchor off-zero
restrictions can be discarded only for the subsequent
positive geometry count (the cap and B0 bounds have
already been applied at their true nonzero cells).
The anchor never has two repeated labels.

## 2. Weighted counts on the true full grids

The uniform \(p\) grid at variable of modulus \(v=u,R\)
is the actual CRT coordinate
\((B_v x\bar p\bmod v)/v\), with \(B_v\) the fixed
unit multiplier at that modulus. When one endpoint
is fixed, a p band at \(L\) admits
\(O(Uv/L)\) points in the other endpoint (\(v\gg H\)).
At an anchored off-zero point the same p band
allows \(O(A^\epsilon US/L)\) prime choices, by
\(p\mid X+c k\ne0\) and the true \(O(US/L)\) short
\(k\)'s. These bounds retain the indicated actual
cap size, even if the same p has different caps in
the two corners.

For a variable simultaneously constrained on the
\(p,q\) grids at widths \(O(U/J)\), the number is
\[
       O\!\left(U^{O(1)} f_v(p,q;J)\right),
 \qquad
 f_v(p,q;J)=1+v/J^2+(v/J)/\ell_v.
 \tag{2}
\]
This is the affine lattice \(\Lambda_v\) from the
[composite-lattice layouts](2026-12-16-first-box-physical-schatten-full-u-repeated-lattice.md).
For fixed p the proof of that note also gives the
one-sided bound
\[
 \sum_q f_v(p,q;J)\ll A^\epsilon S(1+v/J^2),\quad
 \sum_{p,q} f_u(p,q;J) f_R(p,q;J)
 \ll A^\epsilon S^2(1+u/J^2)(1+R/J^2).
 \tag{3}
\]
Indeed in the fixed-p short-vector counting step, for
each reduced direction and \(d\mid v\), q is in a
fixed unit class mod \(v/d\) with \(O(1+Sd/v)\)
choices; combine \(O((M/d)^2)\) directions with
\(\sum_{d\mid v}1/d\ll A^\epsilon\). This includes
the prime case \(v=u\); all R ratios do use genuine
unit p and q. The joint bound follows directly from
the two-modulus lemma. In every usage
\(H_0\le J\le H\), so \(1+u/J^2\ll1\); we do not
assume \(R/H_0^2\le1\).

Contract the four identity connections of the trace
except the selected \(J_u\) connections. A selected
rank-one connection instead supplies a new free
\(u\) variable and a factor \(1/u\); it need not
force the variables distinct. The unrestricted
coordinate count at a fixed anchor after weighting
these factors is \(O(C)\). Each active angular
edge is a constraint between a row and a column.
Remove the anchor's own angular edge. If in the
remaining forest the two anchored coordinates
are disconnected, orient trees from the fixed roots
or choose an arbitrary free root in a component.
A single-band constraint cancels its exact amplitude
by the point density \(O(U/L)\). An active anchor
constraint likewise cancels its \(L\) by the prime
count \(O(A^\epsilon US/L)\). The total weighted
conditional count is at most
\[
 \begin{cases}
 A^\epsilon U^{O(1)} C S^2,&\text{no double window},\\
 A^\epsilon U^{O(1)} C S^2 H^2/N,&\text{one double window}.
 \end{cases}                                                     \tag{4}
\]
For the double restriction replace two \(L\)'s by \(H^2\),
use (2) in the forest step, then (3) (with p fixed if
anchored) and \(v^{-1}(1+v/J^2)\ll1/N\).
This uses a **single** average over q in that step,
never an unconditional q estimate after tightening
the anchor to a different prime. Relative to \(\mathcal
V_4\), after (1) the two lines cost at most
\((1+S/N)N/H^2\) and \(1+S/N\), respectively.

## 3. Intact paths between the anchor endpoints

The complement to (4) has no selected \(J_u\) and
all three non-anchor vertices have active angular
constraints. They form the three-window path between
both anchored endpoints with two internal variables.
If the repeated edges are disjoint, every non-anchor
has just one band, and their colors include both \(p,q\).
If the repeated edges meet, an intact path is only
possible at the isolated anchor D; the other vertices
are \(A=(p,i),B=(p,q),C'=(q,j)\). The path has
one band per vertex if exactly one cap of B is scalar.

In either single-per-vertex case, choose the first
free variable of modulus \(w\) from a fixed end and
its own single band. Pick the order so the remaining
free variable lies on an adjacency with two different
colors, as is possible since both occur. The first
band's cost \(O(Uw/L)\) cancels its amplitude \(L\).
The other variable \(v=c/w\) contributes \(f_v\)
weighted with the remaining amplitude at most \(H^2\).
An active anchor's real cap still cancels by prime
lock; otherwise it has no amplitude.
The resulting conditional count is
\[
       \ll A^\epsilon U^{O(1)} S^2 w H^2(1+v/H_0^2)
                   \ll A^\epsilon U^{O(1)} S^3 H^2.
\]
The last inequality uses \(wv=c\) and \(N/H_0^2\ll1\),
not \(S/H_0^2\ll1\). With (1) this fits
\(A^\epsilon(1+S/N)\mathcal V_4\).

Finally, if B has both its active bands, let \(J\) be
the **smallest** of the four active cap lengths. If B
is at a path end, its inner variable is double
constrained from the anchor; selecting that one
first makes the remaining variable meet the p and q
grids. If B is in the middle, subtract the p band
of A from the p band of B in the actual linear CRT
angle, yielding a p window on the other internal
variable; likewise subtract C' from B on q.
Each variable now has a p and q window, all widths
\(O(U/J)\). This argument also applies if B is
the true same-lift term with two genuine bands.
Use (3) for both variables and retain the **actual
product** of the four amplitudes \(\le H^3J\).
The conditional count is therefore
\[
   \ll A^\epsilon U^{O(1)}
          S^2 H^3 J(1+u/J^2)(1+R/J^2)
   \ll A^\epsilon U^{O(1)} S^2(H^4+S H^3/H_0).
\]
Multiply by (1), giving
\((1+S/N)(H^2/S+H/H_0)\mathcal V_4\).
All stated costs now follow by summing the dyadic
tails and the finite rank/scalar/color/layout cases.
The proof controls the unchanged actual projected
angular layout; no completion to a different
denominator or projector has been invoked.


[Exact rank, anchor, and exponent checker](check-full-u-repeated-two-edges.py).
