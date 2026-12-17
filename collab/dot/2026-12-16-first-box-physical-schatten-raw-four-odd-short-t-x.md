# The complete saturated odd \(t=0\) slice

Use the same amplified raw four-delta, eight-distinct, all nonzero
source numerators and all nonzero lift angles as
[Full 2+1 odd](2026-12-16-first-box-physical-schatten-raw-three-odd-kummer-x.md).
Both even \(q_2,q_4\) principal factors are light; all four odd
slots are active. After the exact Gaussian decomposition choose
only the saturated branches, namely each cluster has both
slots pure (\(\mathrm{PP}\)), or one pure and one vertical
(\(\mathrm{PV}\)). Vertical means an intersection term containing
its own lift divisibility, with any other gates retained.
Both-vertical clusters are empty before zero insertion because
\(0<|v|,|w|\ll S^2\).
Here we estimate **only \(t=0\bmod u\)**, including
\(\mathrm{PP/PP}\) and \(\mathrm{PP/PV}\):
\[
       \ll A^\epsilon (M/H)^2(1+H^2/N)\mathcal V_4,\quad
       M=H A^{.00005},\quad \mathcal V_4=N^2 S^7H^4.
\]
Worst relative exponent .015520. This proves neither a general
nonzero-\(t\) bound nor a termwise bound for original projected
D8; other amplified trace patterns are not estimated.

## Linked frequencies and the loss of one \(t\)-layer

Keep exactly the shared-\(X\) return, followed by the even
nonzero \(d\) sums collapsing to \(-W_0\), then the mixed caps,
as in the 2+1 note. On the actual coprime source the smooth
short numerator windows give the equivalence of these four
nonzero numerators with \(v,w\ne0\). All gates and omissions
are extended only **after** obtaining this exact formula;
they never require an inverse of an artificial nonunit \(R\).

Write \(B_i\) for the vertical prime (or \(1\)) and \(f_i\)
for the pure product. Saturation means \(B_i f_i=D_i\), for
\(i=1,3\). The two-wide completion is the same as
[PV/PV](2026-12-16-first-box-physical-schatten-raw-four-odd-pvpv-x.md): first put
\(v=B_1 b\) in its given \(u\)-class, with the entire \(u\)
phase placed in cluster 1, and complete. Its arch frequency
\(\nu/(uD_1)\) has prefactor \(1/(uB_1)\);
\(Q_0=D_2\nu+RH_1\) gives the residual phase
\(e_u(-w Q_0\overline{D_3D_4})\). The pure locks are
\(\ell\mid D_2\nu+R Z_\ell\) for \(\ell\mid f_1\), with
\(Z_{p_1}=H_1\), \(Z_{q_1}=H_1+u d_1\).
Next set \(w=B_3 c\). The phase in \(c\) modulo \(u f_3\)
has read \(-Q_0\overline{D_4}\) at \(u\) and
\(R Z_\ell\overline{D_4}\) at every pure \(\ell\mid f_3\)
(including both pure primes in PP). Poisson gives
\[
 D_4\xi\equiv Q_0\pmod u,\qquad
 \ell\mid D_4\xi+R Z_\ell\quad(\ell\mid f_3),
\]
prefactor \(1/B_3\), arch frequency \(\xi/(u D_3)\).
The two genuine ranges are
\(|\nu|\ll A^\epsilon u M/M_2\), \(|\xi|\ll A^\epsilon u M/M_4\).
Given the two even denominators, they contain
\(O(A^\epsilon u M^2/(M_2M_4))\) pairs satisfying the linked
class. The shared \(u\) condition contains no odd denominators
and does not consume a prime recovered by a pure lock.

Recover every nonzero pure divisor from its matching integer.
For an exact zero with \(R Z_\ell\ne0\), first recover the
matching even \(p_{i+1}\mid R Z_\ell\), then let the zero-lock
odd prime be free, choose the frequencies, and recover the other
pure prime if present. Two such exact zeros in a cluster
cannot coincide since their difference is \(R u d_i\ne0\).
For an exact zero with \(Z_\ell=0\), fix its \(h_i,d_i\) relation
(cost at most \(H\)) and the corresponding frequency is **zero**.
The shared \(u\)-condition now fixes the other frequency in
one \(u\) class, saving the full former factor \(u\) in the
number of linked pairs. Even two such losses cost at most
\(H^2/N\). An additional vertical \(Z\) constraint can be
ignored in this main upper bound, since the vertical choice
is paid by \(1/B_i\) independently.

With no special zero lock, the product of the two clusters is
bounded by \(A^\epsilon S^4 H^2\), exactly the two-wide product
in the PV/PV calculation **before** vertical savings. The outer
factors now are \(N^2 M^2 S^3\), not \(N^3 M^2 S^3\):
there are \(O(N)\) true \(u\)'s, one \(t=0\) layer, the old
\(s\)-sum factor \(u\), and \(M^2S^3\) from the weighted \(R\)
sum divided by the amplification factor. This is
\((M/H)^2\mathcal V_4\) before the precise zero-lock factor.

## Removing the two inserted zeros

Use exact two-variable inclusion-exclusion after temporarily
inserting the lift zeros in the progressions.

* A cluster at its own lift zero always costs at most \(S H^2\)
  on the raw grid, **without** its \(1/B_i\) factor. Before any
  special saving the absolute \(H_i,d_i\) count gives \(S^2H\):
  two-corner factor \(M_{i+1}/S\), three free right choices
  after the even principal scalar. In a PP cluster both pure
  phases are exactly 1 at this lift zero; all remaining slot
  factors and omissions are independent of its odd \(d_i\).
  Use the full \(\sum_{d_i\ne0}W_{d_i}(n_i)=-W_0(n_i)\)
  before truncating \(H_i,d_i\) for the bound; it saves
  \(M_i/S\). This does not invoke a fictitious \(d_i\)-independent
  phase at a nonzero lift. In PV use its actual vertical saving
  (odd \(d_i\) collapse if independent of \(Z\), nonzero \(Z\)
  divisor recovery otherwise, or fixed \(h_i=-d_i\) at \(Z=0\))
  as proved in PV/PV. These retain the still applicable
  \(Z\)-gate and never divide by a zero lift.
* With exactly one zero, the other variable is in its zero
  \(uB_i\) progression, and the \(u\)-phase is 1 there.
  Complete its full pure product. Its unrestricted shifted
  frequency range is \(O(A^\epsilon u M/M_{i+1})\) and the
  prefactor is \(1/(uB_i)\); the above right locks give a raw
  count at most \(A^\epsilon S^2H\), using the same zero-lock
  swap if needed. If a true \(Z_\ell=0\) defeats a divisor
  recovery, its frequency is zero, saving \(u\) against the
  at most \(H\) unpaid fixed-\(h_i\) loss. There cannot be two
  such zero locks in this cluster. Hence the single-zero
  cost relative to \(\mathcal V_4\) is bounded by the even
  smaller \((M/H)^2 H/S\) times a negligible small power.
* Both zero: keep both raw \(SH^2\) estimates and the actual
  outer \(N^2 M^2S^3\), giving relative \(M^2/S^2\).
  This has neither a \(u\)-density nor a vertical discount.

All truncation and derivative losses can be chosen below the
strict .000480 margin. The [finite checker](check_first_box_physical_schatten_raw_four_odd_tzero_x.py) validates the zero
lock/class mechanism for both saturated arrangements, as
well as the exact worst exponent including each zero correction.

## The true short nonzero \(t\)-window

As a separate, compatible selection on the same expanded terms,
take centered representatives \(0<|t|\le T=A^{.0155}\). The
same linked-frequency argument gives \(O(A^\epsilon u M^2/
(M_2M_4))\) choices per given \(t\). Since
\(Z_\ell\equiv\pm t\bmod u\), **none** has \(Z_\ell=0\) at
nonzero \(t\). Any exact zero of the matching integer therefore
only swaps its own pure odd prime with its own even \(p_{i+1}\):
for each chosen subset of such zeros, first recover the indicated
even primes from their fixed \(R Z_\ell\ne0\), then choose the
two linked frequencies, then recover every remaining nonzero
pure divisor. Zero cases in opposite clusters may occur together
and use distinct even primes; two in the same PP cluster are
impossible by the signed nonzero difference \(R u d_i\).
A PV type involving \(Z=0\) does not occur here, and any other
vertical intersection can still be discarded after the same
progressions in the main estimate.

Thus the relative main bound is \(A^\epsilon (M/H)^2 T\).
The inserted-zero estimates are unchanged **per \(t\)**.
In the PP cluster at its own artificial zero, undo any
analytic tail truncations of \(H_i\) and its translated window
with their uniform original Schwartz error, so the coefficient is
the full \(H_i\equiv\pm t\pmod u\) progression from the initial
\(n_i\)-Poisson formula. Since both pure phases are 1 at zero,
at every fixed such \(H_i\) the entire \(d_i\ne0\) sum is the
true high-pass identity \(-W_0(n_i)\); the fixed \(n_i\) cutoff
is independent of \(d_i\). Only now use its unshifted \(H_i\)
window and discard Schwartz tails. In particular one does not
collapse \(d_i\) inside a moving mixed-cap truncation.
For a single inserted zero the other progression is \(V\equiv0
\bmod u B_i\); neither sign of \(t\), nor which cluster
vanished, affects its own pure completion, and no \(Z=0\)
loss now occurs. The one- and two-zero bounds proved above
therefore also sum over the \(O(T)\) choices. The worst relative
exponent is \(.00010+.01550=.01560\), with .00040 slack.
This leaves \( |t|>A^{.0155}\) unresolved in PP/PP and PP/PV.
