# Pure D8: both target primes of one fixed corner

In the genuine unamplified true-level full-u distinct-eight
trace, fix **one native corner** C and its right prime roles
\(s,t\). Mark any representative in a different corner
that is divisible by s or t. The signed union of these
events satisfies \(\ll L+\sqrt{L M_{\rm nat}}\), in the
notation of the [one-target pure cut](2026-12-16-first-box-physical-schatten-full-u-pure-cross-representative.md):
\[
    L=A^\epsilon \mathcal V_4(1+H^2/S)(1+S/N),\qquad
    \mathcal V_4=N^2 S^7H^4 .
\]
All mixed intersections with **both** target roles marked
have standalone \(O(L)\) bounds. Thus the remaining native
pure term may forbid either prime of this one corner from
dividing any representative of another corner. This is
exact finite signed inclusion-exclusion under the same
native measure and projector. No union between two
different target corners is asserted.

## 1. Exact source states and surviving both-leg marks

Work at native coprime levels \(c=uR\asymp C=NS\) and with
one common eight-color partition of the actual right roles;
no prime sums are copied between different colors.
At a source corner other than C, the marks have only the
following effective states (absolute Schwartz tails are
arbitrarily small in the statements of negligibility).
* No mark: the original genuine angular table.
* Only an s mark on one leg, or only t on one leg: the
  selected-band corner of the one-target proof.
* Both, on separate legs: the two genuinely filtered
  representative caps, keeping both inherited source
  prime colors. On physical \(X\ne0\) its same-lift B0
  is negligible: on \(p h_p=q h_q\) one has
  \(h_p=q n,h_q=p n\) and both \(s,t\) divide n, since
  actual right primes are distinct. The short n scale
  \(N/H_0\ll st\) forces \(n=0\), contradicting
  \(pq n=X\bmod c\). The actual nonzero-angle origin
  is negligible independently, before splitting the caps.

No other states contribute. Two marks of the same target on
both legs yield \(s\mid d\) (or \(t\mid d\)) with genuine
nonzero short d, as in the one-target proof. Two distinct
targets on one leg give \(st\mid h_p\) (or the q-leg
analogue), with \(|h_p|\) of scale \(c/H_0\ll st\), so
only the physical origin could survive, then the actual
other short representative is also zero and the angle
is zero. All these exclusions apply with either native
angle/conjugate orientation. There is no artificial
subtraction of a physical zero or extra rational mask.

For the state both on separate legs, at fixed \(s,t\) first
sum the two marked source prime roles separately, then
use the exact masked full-angle product minus its
negligible B0 above. The ordinary product is literally
\(G^{[s]}(X)G^{[t]}(X)\) or its prescribed conjugation,
where each filtered single table is a true band of its
apparent target prime, with the actual cap height/width.
Both constituent source primes have **already been counted
by the nonzero-integer divisor argument**, at no remaining
factor S. The two filters do not share a source leg. All
selected and unselected factors still have their native
unit gates at c and genuinely distinct roles by the colors.

## 2. Fixed-pair estimates for effective labels, not virtual caps

If a singly marked source with target s retains its
remaining genuine singleton \(q\) **fixed**, its full-angle
product is the s-selected leg times the unchanged cap
at \(q\). Thus its ordinary envelope has two simultaneous
bands on the **actual distinct primes s,q**. In its
genuine masked B0, write \(h_p=q n,h_q=p n\).
The same-lift scale is \(N/J\), \(J=\max(L_p,L_q)\).
Its s-band follows from \(s\mid pq n=X+c k\); its
q-band follows from \(\theta_q(X)=p n/c\bmod1\).
Both widths are at \(J\), and the amplitude is at most
\(A^\epsilon L_pL_q\). This B0 is not assigned a
fictitious q singleton factor: its second band is from
the exact q representative. If q is the selected
source leg in the alternative orientation, use the
other unchanged actual prime instead and the identical
same-lift equation. The cap split can either keep
the finite real high-pass difference as actual full
smooth bands or separately take its scalar constant
correction, with the same estimates below.

Thus at any corner with both of its **effective** prime
labels fixed, we have either a true ordinary native pair,
the singly marked source with its actual remaining
singleton fixed, or the both-marked source. For all
such matrices the following uniform estimates hold:
\[
  \|A_{ab}\|_F^2\ll A^\epsilon C H^2,\qquad
  \sum_{a,b}\|A_{ab}\|_{\rm op}^2\ll A^\epsilon S^2H^4 .        \tag{1}
\]
Here a,b are actual distinct primes appearing as the
band labels. They need not both be denominator primes
of the original source table, but every summed hidden
denominator role was already eliminated by the divisor
bound and the original fixed colors. No subsequent
count reassigns such a hidden role.

To prove the Frobenius assertion for two bands use the
linear CRT grids for both band primes on the **full
modulus c**, where their simultaneous positions at \(X\)
lie in an affine slope lattice of determinant c.
Its shortest vector length \(\ell_c\gg c/S\asymp N\):
if \(a x-b y\) is a nonzero multiple of \(c\) then
\(\max(|x|,|y|)\gg c/S\); if it is zero, the distinct
prime labels imply any nonzero vector has size
\(\gg S\). With real cap lengths \(L_1,L_2\) and
\(J=\min(L_1,L_2)\), both windows are at worst width
\(O(U/J)\), with \(U\) a dyadic tail parameter.
Their simultaneous grid count, by the affine lattice
lemma, is
\[
   \ll U^{O(1)}(1+c/J^2+(c/J)/\ell_c)
                     \ll U^{O(1)}c/J^2 .
\]
Their squared amplitude is \(\ll A^\epsilon H^2J^2\).
A true same-lift term at its actual common scale uses
the same argument at that scale with the smaller
stated amplitude. A scalar correction has only
one band with amplitude at most its actual height
\(J\), yielding squared mass \(O(A^\epsilon cJ)\);
a constant has \(O(c)\). All dyadic powers are absorbed.

For the operator assertion use Schur on the two true CRT
grids \(u,R\). A row or column bound is the product
amplitude times its conditional affine grid count;
the latter is \(O(U^{O(1)} f_v(a,b;J))\), \(v=u,R\),
with the exact composite shortest-vector estimate of
[the lattice note](2026-12-16-first-box-physical-schatten-full-u-repeated-lattice.md).
After summing both prime labels the squared operator
bound is thus at most
\[
 A^\epsilon S^2 H^2J^2(1+u/J^2)(1+R/J^2)
 \ll A^\epsilon S^2 H^4 .
\]
The last inequality follows by expanding
\(J^2+u+R+uR/J^2\): both \(u,R\ll H^2\) and
\(u/H_0^2\ll1\), so \(uR/J^2\ll R\).
A scalar single-band term instead has squared
operator bound \(O(A^\epsilon c)\) per pair (its
row/column L1s are \(O(R),O(u)\)); its sum is smaller.
The original full-angle origin is removed before the
band estimate only while the actual \(d\ne0\) table
allows it. Native additive projection is just a
contraction, and (1) remains true afterward. The
pointwise sum of individual operator bounds, not an
unjustified conclusion from a stacked upper bound,
is what gives the second part of (1).

## 3. Exhaust all mixed intersections

There are three source vertices beside C. For each let its
state be empty, s, t or st as above. Let \(j\) be the number
of effective labels after hidden selected-leg sums:
the two fixed target roles plus two genuine singleton roles
per empty source, one genuine singleton per single-mark
source, and none for a st source.
Thus every corner sees exactly two different effective
prime labels after expanding **these** remaining singleton
roles. Both targets must actually be marked somewhere.

* **No st source.** The possible nonempty state lists
  up to relabeling s,t are \(s,t,\varnothing\) and \(s,s,t\).
  The first is two distinct repeated edges sharing C.
  Apply the positive anchored geometry in
  [the two-edge note](2026-12-16-first-box-physical-schatten-full-u-repeated-two-edges.md):
  the singly marked envelopes and masked B0 surrogates
  have the exact bands from §1, and D is unchanged.
  The second is the (3,2) one-common-corner topology.
  In the [native (3,2) proof](2026-12-16-first-box-physical-schatten-full-u-repeated-three-two.md),
  the double vertex C is genuine native; at fixed s
  the single-t source has the same
  \(A^\epsilon S^3H\) pointwise t-square bound
  (filtered t-band squares sum to \(O(A^\epsilon SH)\), times
  singleton supremum squared \(O(A^\epsilon S^2)\);
  masked same-lift is smaller). The two singly marked
  s corners have the same full band Frobenius estimates.
  Thus the same conditional q-Cauchy and forest count
  applies with these literal matrices.
* **One st source and two empty sources.** This is the
  doubled-edge topology with two free unmarked corners.
  For the two double vertices use (1) summed over s,t
  to bound either PSD stack by \(A^\epsilon S^2H^4\).
  Use the raised-index stacked product argument of
  the lattice note (or its opposite-corner Frobenius
  version) and the genuine two free native Frobenius
  budgets. This is at most \(L\).
* **One st source, one single (say s), one empty.**
  This is (3,2) meeting twice. At fixed s the native
  C stack bound is the unaltered \(A^\epsilon CSH\).
  On the both-filtered second double vertex the same
  bound follows since it literally factors as
  \(G^{[s]}G^{[t]}\), with the s factor independent of t
  once colors are fixed, and the t-factor pointwise
  square sum is \(\ll A^\epsilon SH\).
  Its s factor has absolute row and column sums
  \(\ll A^\epsilon R,\ll A^\epsilon u\). Hence the exact
  Schur stack proof at fixed s applies to the two
  different double matrices. Their B0 or origin terms
  obey the stated prior estimates or are negligible.
  The singly marked remaining corner has its
  \(\sum_{c,s} A^\epsilon C^2(SH)^2\) Frobenius budget
  from the true s-band square and the unchanged
  singleton Parseval. The empty source has its ordinary
  #585 moment. The (3,2) twice-common bound follows.
* **All remaining state allocations have \(j\le4\).**
  Fix and then sum the actual effective labels,
  including each unchanged singleton prime as a real
  prime. For every corner, within its projected trace,
  \(\|A\|_{\mathfrak S_4}^4\le
  \|A\|_F^2\|A\|_{\rm op}^2\), so (1) and \(O(C)\)
  levels give \(A^\epsilon C^2 S^2 H^6\) summed over
  its pair and levels. Hölder over the j labels and
  levels, leaving at most \(S^{j-2}\) choices for its
  other effective labels, yields
  \(A^\epsilon C^2 S^4 H^6=
  A^\epsilon (H^2/S)\mathcal V_4\) at \(j=4\);
  smaller j only improves it. This is a bound on
  the actual mixed trace, not a re-labeling of the
  original eight-prime equality pattern.

In all cases the genuine off-zero and additive projector
conventions are those of the fixed-corner pure trace.
The stated positive norm and absolute band estimates are
applied only **after** the exact signed factorization
of the intersection, not after moving a cross mark
through a projector. Single-target intersections have
already been handled in [the one-target proof](2026-12-16-first-box-physical-schatten-full-u-pure-cross-representative.md);
both-target intersections just proved have standalone
\(O(L)\). Fixed finite inclusion-exclusion yields
the asserted signed union and complement. Bounds
for sets with target roles in different corners do
not follow by monotonicity.


[Exact mixed placements and simultaneous marked-band checker](check-full-u-pure-same-corner-targets.py).
