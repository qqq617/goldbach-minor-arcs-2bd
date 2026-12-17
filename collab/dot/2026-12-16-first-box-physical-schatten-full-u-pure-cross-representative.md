# Pure distinct-eight trace: one target prime dividing a different representative

In the original-weight, all-pure, true-level full-grid
one-axis distinct-eight trace, fix one actual right prime
role \(s\) in one corner \(j\). For a different corner
\(i\) with its two actual right primes \(p,q\), mark the
condition that \(s\) divides one particular actual
Poisson representative \(h_p\) or \(h_q\) of that corner.
No extra angle, frequency or R mask is inserted.
Then the signed contribution of this **one selected event**
is
\[
          \ll L+\sqrt{L M_{\rm nat}},\qquad
          L=A^\epsilon\mathcal V_4(1+H^2/S)(1+S/N),
             \quad \mathcal V_4=N^2S^7H^4.                    \tag{1}
\]
The same is true of the union over all other source
corners and both legs **for this one fixed target role s**,
by the exact intersection proof below. One may thus
restrict the remaining pure term to cross-representatives
not divisible by this designated s, at absorbable cost.
This does not treat the union for several distinct
target roles, or the surviving fully pure distinct-eight
trace. It uses no selected nonprincipal character atom
and is not an artificial-level comparison.

## 1. Genuine marked physical identity, including B0

All levels are the native \(c=uR\asymp NS\),
\(u\) prime, integer \(R\asymp S\) with \((u,R)=1\).
Right primes at every corner are units at c and distinct.
At source corner \(i\), the actual physical Poisson
representatives obey
\[
 p h_p\equiv q h_q\equiv X\bmod c,\qquad
       p h_p-q h_q=c d,\qquad d\ne0 .
\]
Their weights are the actual smooth Poisson products
with the native phases/conjugations; after a genuine
full-cap split their absolute envelopes have heights
\(L_p,L_q\) and Schwartz scales \(c/L_p,c/L_q\),
where \(L_p,L_q\in\{H_0,H\}\).
The color selector fixes roles but never shortens a
complete physical Poisson sum by itself.

Mark \(s\mid h_p\). The exact marked angular table
is the full-angle product with the p leg filtered by
\(s\mid h_p\), **minus its true \(d=0\) piece under the
same filter**. For mark \(s\mid h_q\) the filter is
instead on the other leg, with no modification of
the native phases of either factor. These identities
hold before the left projector, simply by partitioning
the same representative pairs into equal and unequal
lifts. If the native corner has the conjugate orientation,
conjugate both full and same-lift terms; the divisibility
filter is unchanged. If a leg is written with the
opposite signed representative, s-divisibility is
also sign invariant and \(d\ne0\) is unchanged.
In the same-lift piece \(h_p=q n,\ h_q=p n\),
so either selected condition is exactly \(s\mid n\)
because the eight primes are distinct. Neither
formula discards an uncontrolled same-lift table.

At physical \(X=0\) both true short representatives
are zero, hence in the excluded \(d=0\) angle,
regardless of the selected divisibility. The actual
marked nonzero-angle table is thus negligible here;
exclude that single physical point before taking
either of its two bounds. In particular we never
apply a divisor estimate to an \(X=0\) term of the
full-angle or masked B0 piece separately.

For \(X\ne0\), write \(p h_p=X+c k\) for the selected
leg. Since \(s\ne p\), \(s\mid h_p\) is equivalent
to \(s\mid X+c k\), fixing k modulo s on its
entire genuine scale \(O(S/L_p)\). For each such
k the nonzero integer \(X+c k\) leaves divisor-level
many possibilities for the source prime p and its
representative. This holds under any fixed right color.
Thus after summing its p role the selected p leg
has a genuine **s angular band**
\[
       \ll A^\epsilon L_p(1+L_p\|\theta_s(X)\|)^{-B},
             \qquad \theta_s(X)=X\bar s/c\bmod1 ,
 \tag{2}
\]
with the standard dyadic extension of k and
Schwartz summation. Indeed whenever \(s\mid X+c k\),
\(\theta_s(X)=(X+c k)/(cs)\bmod1\).
This p sum may use phase dependent on p and the
signed leg; the bound takes absolute values only
after the native marked physical representation.
For the other orientation use actual \(L_q\).
The unchanged singleton cap at the other leg remains
its native table, not a restricted frequency band.

For marked B0, the same argument now recovers both
p,q from \(pq n=X+c k\ne0\). Its genuine n scale
\(N/J\), \(J=\max(L_p,L_q)\), gives k scale \(S/J\),
so the masked B0 is bounded by an s band of width
\(1/J\), height \(A^\epsilon L_pL_q\le A^\epsilon J H\).
This is a band with a constant H in place of the
unchanged singleton; it is not a factorization of
B0 by that singleton cap. On each fixed nonzero
physical cell a band condition for this s also
permits only divisor-level times \(S/J\) prime choices
for s (start with all short k and recover s).
The ordinary selected cap (2) has the identical
statement with its actual width. Thus the two axes
of these envelopes are the exact uniform s-CRT
grids, also for composite \(R\), and the usual band
counting and positive block energies hold.

## 2. The signed value of a single event

Use one common ordered eight-color selector and restore
the particular eight-distinct layout by its bounded
expectation. At fixed s, let \(A_s\) be the marked
source corner above, and \(B_s\) its ordinary native
target corner with s fixed. The remaining two corners
\(D,E\) are each genuine full native colored angular
tables. All have the unchanged additive left projector.
The signed matrix form retains the s variable in the
specified two vertices. Nothing is asserted for a
different direction with arbitrary labels outside
these role colors.

For adjacent source and target, the stack
\(\sum_s A_s B_s^*\) or \(\sum_s A_s^*B_s\) has full
aggregate squared Frobenius \(O(L)\).
Indeed the \(s,s'\) squared expansion has the exact
two disjoint repeated-edge layout. For \(s\ne s'\)
use the [positive two-edge proof](2026-12-16-first-box-physical-schatten-full-u-repeated-two-edges.md)
on the stated literal band envelopes for its four
vertices. This only uses four singleton factors,
each either original or the constant B0 surrogate;
each allowed anchor is off-zero and obeys the
same divisor lock. It gives
\(A^\epsilon(1+S/N)\mathcal V_4\).
For \(s=s'\) all bands are the same true s grid.
The anchored intact path loses at most two band
widths on the free coordinates and has the \(S/H_0\)
prime lock if its anchor is active. The bound is
the [one-Z Gram equal-prime bound](2026-12-16-first-box-physical-schatten-full-u-z-only-sparse-even-gram.md)
(or the fourfold-star block bound), and is strictly
smaller than \(L\). Any left rank-one breaks occur
with their exact \(1/u\), as in those native proofs.
The identical upper bound holds for the two PSD
stack energies \(\sum_s A_s^* A_s\) and
\(\sum_s B_s^* B_s\) (or row versions), since their
squared expansions use exactly the same bounds,
with repeated singleton colors allowed in the
positive anchor moment.

Frobenius Cauchy therefore gives the adjacent
signed trace bound \(\sqrt{L}(M_4(D)M_4(E))^{1/4}\)
at fixed color outcome. In the opposite-vertex
case use Cauchy on the actual products with the
unmarked intervening corner, and then the PSD
stack energies as in
[true full-u isolated-edge absorption](2026-12-16-first-box-physical-schatten-full-u-collision-absorption.md).
It gives the same bound. Only \(D,E\) require an
unknown fourth norm, and they are **native** tables.
The original-weight centered-selector argument in
the last reference works with eight colors as in
true-return. After the same color average their
contribution is (1), absorbable by Young.

## 3. Exact finite union for one designated target

Work on the same original physical representative
expansion with a fixed target role s (the target
prime still varies over its color). Other corners
give at most six marked events for this s.
Inclusion-exclusion is now on these actual marks
**before** separating the full and zero-angle parts.
A term that marks both legs of the same source
corner implies \(s\mid p h_p-q h_q=c d\).
Since \(c\) is a true unit at s, \(s\mid d\); on the
genuine nonzero-d scale
\(|d|\ll S/H_0\ll s\) such a term is empty. Outside
that effective range its absolute Schwartz tail is
arbitrarily small; no exact zero outside it is claimed.

Every remaining intersection of two or three marks
therefore marks different source corners. At each
one keep its exact marked table \(A_s\) as in
§1. All masks now factor at fixed s: none of the
three source corners modifies another's singleton
weight or physical cell. Thus there are respectively
three or four corners with the true s band (including
the target corner). The
[true triple-star](2026-12-16-first-box-physical-schatten-full-u-repeated-triple-star.md)
and
[true fourfold-star](2026-12-16-first-box-physical-schatten-full-u-repeated-four-star.md)
positive band proofs apply directly to these
envelopes. In their block estimates each additional
marked leg prime was already summed by the
nonzero-integer divisor bound of §1, with no S
cost left over, and the unmarked singleton is
identical. Their B0 block estimates use at most
the stated amplitude \(O(J H)\) and off-zero
s-band occupancy, exactly satisfied by the masked
same-lift term. The remaining unmarked fourth
corner of a triple-star is the genuine native
one. Original cap/scalar orientations and both
left rank-one breaks therefore have exactly the
same native costs as in those proofs. These signed
intersections have total \(O(L)\), not a comparison
with a positive superset of marking events.
Together with (1) for the one-mark terms, finite
inclusion-exclusion proves the stated single-target
union and its exact complement. This argument
does not permit an additional independent target
prime with its own cross-corner selectors.


[Exact representative orientations, marked same-lift and finite union checker](check-full-u-pure-cross-representative.py).
