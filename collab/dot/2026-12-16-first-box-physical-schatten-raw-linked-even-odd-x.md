# One complete active even and one complete active odd in a cluster

In the amplified raw four-delta, eight-distinct, all-nonzero-lift
and all-nonzero-source-numerator chart, take the whole Kummer
factors of \(q_2\) and one of \(p_1,q_1\) active. The other odd slot
in cluster 1 is a principal light. The second cluster has all
principal lights or at most one complete active odd slot and two
principal lights (always \(q_4\) light). Then the signed block is
\[
 \ll A^\epsilon (M/H)(H/H_0+H^2/N)\mathcal V_4,
 \qquad M=H A^{.00005},\quad \mathcal V_4=N^2S^7H^4 .
\]
Worst relative exponent .015470. This estimates the two complete
factors, including all their corrections, in the same enlarged
norm only. It is not a statement about other active slots or the
original projected D8.

## Decompose the odd factor first

Use the exact Gaussian decomposition and heavy-union inclusion-
exclusion of [Full 2+1 odd](2026-12-16-first-box-physical-schatten-raw-three-odd-kummer-x.md).
For a static odd term (the scalar or an \(R,Z\)-intersection
not including the \(v\) gate), use
[isolated full even](2026-12-16-first-box-physical-schatten-raw-isolated-even-kummer-x.md):
keep the even factor whole and use its exact zero mean on the
true \(u\) progression. The proof there uses only independence
of the other factors from \(v\), so also applies to these static
odd Gaussian correction coefficients. For an odd vertical
correction use [linked even/vertical](2026-12-16-first-box-physical-schatten-raw-linked-even-vertical-x.md)
with the remaining principal light as the static slot.
Here the genuine finite inclusion-exclusion signs are carried
until the corresponding local summations. No extra cancellation
between separately bounded terms is assumed.

It remains to take the odd pure term. Orient it as \(p_1\)
using the full exact orientation swap of [PV/PV](2026-12-16-first-box-physical-schatten-raw-four-odd-pvpv-x.md).
The odd \(q_1\) is now light; \(p_1\)'s pure read is \(H_1\).
The even \(q_2\) read \(u d_2\), omitted prime sets, the \(t\)
class on \(H_1\), all \(D_i\) and the common \(PQ/(Df)=\kappa\)
are unchanged by the swap. Thus all local factors are
independent of \(d_1\) except the cap, and its entire nonzero
\(d_1\) sum equals \(-W_0\); do this before splitting mixed
hats or truncating a moving \(H_1\)-window.

For the even Gaussian factor expand its correction union as
\(\mathbf1_{q_2\mid R}+\mathbf1_{q_2\mid v}-
\mathbf1_{q_2\mid R,v}\) in the short nonzero \(d_2\) range.
Any nonzero multiple of \(q_2\) in \(d_2\) is in an arbitrary
Schwartz tail, which may be restored in the following complete
sum at negligible cost. Thus for **all** nonpure even pieces
its scalar or correction is independent of \(d_2\) and allows
a second true \(d_2\ne0\) high-pass replacement. These pieces
are paid by the same two progressive completions: write
\(B=1\) for scalar or \(R\)-only, \(B=q_2\) for the \(v\)
intersection. If \(B=1\), any even \(q_2\) slot is paid
by a scalar or by its nonzero \(R\)-divisor; \(f=p_1\) and
only the first shifted frequency \(\nu=0\) is significant.
If \(B=q_2\), \(f=p_1\), \(K=D_1D_2/f\) and \(K/B=q_1p_2\).
The pure lock reads \(p_1\mid q_1p_2\nu+R H_1\) after
dividing \(B\); the narrow other cluster gives
\(u\mid q_1p_2\nu+R H_1\). This determines the class before
recovering \(p_1\), and the \(1/B\) factor pays free \(q_2\).
A zero pure lock has the normal swap \(p_2\mid R H_1\ne0\),
or \(H_1=0\), \(t=0\) with fixed \(h_1\).
There is still only one potentially wide completion here:
the narrow opposite completion is as in 2+1. The raw window
prefactor is \(M_1 M_2/S^2\) from two collapsed \(d\)'s.
Even in the wider \(B=q_2\) case the extra \(M/M_2\)
frequency count is paid, giving the left bound
\(A^\epsilon S H^2/u\) before the zero penalty, which is no
worse than the target. Both zero-coordinate corrections are
covered by the counts below with these same \(d\)-collapses.

## Both pure: prove the simultaneous matching locks

Here let \(f=p_1q_2\), \(K=P_0=q_1p_2\), and \(B=1\).
As in the linked-even vertical note, take \(Z\bmod u f\)
with \(Z=H_1\) at \(u,p_1\), and \(Z=u d_2\) at \(q_2\).
The first-cluster phase is \(e_{u f}(R v Z\overline{P_0})\).
Complete \(v\) on the true alignment \(u\)-class. With shifted
\(\nu=f a-R Z\overline{P_0}\) the residue phase is
\(e_u(-w Q_0\overline{D_3D_4})\), \(Q_0=P_0\nu+R H_1\).
One has both pure locks
\[
              p_1\mid P_0\nu+R H_1,\qquad
              q_2\mid P_0\nu+R u d_2 .
\]
The narrow other-cluster completion in \(w=B_3 c\) has period
\(uB_3f_3\ll uS\), genuine smooth width \(\gg S^2 M_4/M\)
and imposes \(u\mid Q_0\) plus any pure other-cluster lock.
The modulus \(P_0=q_1p_2\) in the displayed conditions
is independent of **both** pure primes under recovery.

Use the exact first Fourier product
\(R^{-1}\widehat W_1(H_1/(uD_1)+D_2\lambda/R)
  \overline{\widehat W_2(D_1\lambda/R)}\)
at \(\lambda=\nu/(u f)\). In particular
\(D_2\rho_2=P_0\nu/(uR)\) and
\(D_1\rho_1=H_1/u+P_0\nu/(uR)\).
As \(d_1\) is already collapsed, and \(\epsilon_2=1\) iff the
larger even cap is assigned to \(q_2\), the two true centers are
\[
 \left|\nu+\epsilon_2\,uR d_2/P_0\right|
   \ll A^\epsilon uM/L_2,\qquad
 \left|H_1-\epsilon_2 u d_2\right|
   \ll A^\epsilon uS/L_{-,1}.
\]
This is the same mixed-scale proof with \(P_0\) replaced,
not an assumption that an independently moved cap is uniform.
The class and both arch windows can be used before recovering
\(p_1,q_2\). There are \(O(A^\epsilon(1+M/L_2))\) frequencies
per class. A nonzero matching integer recovers its pure prime.
If exactly one matching integer is zero and its \(RZ\ne0\),
recover \(p_2\mid RH_1\) or \(p_2\mid R d_2\) **before**
choosing the frequencies, then allow that pure prime to be
free in place of \(p_2\). This is a one-prime exchange, not
a fictitious independent recovery of both slots from one
matching integer. An exact zero with \(Z=0\) can only be
the odd one and fixes \(H_1=\nu=0\), \(t=0\).

**Both pure locks can be exactly zero.** Then
\(H_1=u d_2\ne0\), \(t=0\), and \(p_2\mid R d_2\ne0\).
Recover \(p_2\) first from this common nonzero integer, then
choose the frequencies; both pure primes are free but **only
one** is exchanged for \(p_2\). The extra \(S\) is offset by
fixing \(h_1=d_2\) in the true \(S/L_{-,1}\) window.
The loss is at most \(L_{-,1}\), on the \(t=0\) layer.
The other cluster's own matching lock and its possible \(H\)
loss are independent of this exchange (disjoint right primes).
There is at most one such left \(L_{-,1}\) loss:
the \(H_1=0\) case and the double-zero case are disjoint.

The ordinary left bound after the \(d_1\) collapse is exactly
\(A^\epsilon S^2 H(M_1/L_2)/u\) (corner-window prefactor
\(M_1/S\), one free prime, width \(S^2 L_{+,1}/(M u)\),
and \(1+M/L_2\) choices).
The right bound is \(A^\epsilon S^2 H^2/M\) by the narrow
completion. The combined compensated \(t=0\) case
has factor \((M_1/L_2)L_{-,1} H/N\le H^2/N\), so no
extra \(H/H_0\) attaches to it. Ordinary mixed modes cost
\(M_1/L_2\le H/H_0\). This yields the stated normalization.

## Exact zero inclusions

Add and remove \(v=0,w=0\) by the same finite inclusion-
exclusion as before, after the true coprime nonzero-source
equivalence, in every actual omission and expanded term.
At own \(v=0\), all pure phases in cluster 1 become 1.
Take the full even \(d_2\ne0\) sum \(-W_0\) now, with its
untruncated \(H_1\) progression restored first, as in the
saturated \(t\) argument. Odd \(d_1\) was already collapsed.
Absolute two-cap pair prefactor is \(M_1 M_2/S^2\), and
the principal \(q_1\) light leaves at most three free choices
\(S^3\), giving \(SH^2\). This does not include \(1/B\)
in a mode with \(v\)-gates. The other variable lies in the
zero \(uB_3\) class and gives its standard \(S^2 H^2/(M u)\)
with the allowed right zero-lock loss. The \(v=0\) cost is
even smaller than the pure-even-plus-vertical proof's \(S^2H\)
raw budget. At \(w=0\) the opposite pair keeps its two true
principal lights for raw \(SH\); first-cluster frequency
class is lost at a factor at most \(u\), and the same
zero-lock swaps or fixed-\(h_1\) counts apply.
Both-zero corrections use the raw \(SH^2,SH\) and no
progression density, strictly smaller. All margins are
unaffected. No independent zero-mean assertion is needed
for the linked pure factors.

[Exact checker](check_first_box_physical_schatten_raw_linked_even_odd_x.py) verifies both arithmetic locks, the simultaneous zero, and the real cap centers.
