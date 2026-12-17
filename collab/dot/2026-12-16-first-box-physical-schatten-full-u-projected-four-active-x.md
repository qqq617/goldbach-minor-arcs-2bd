# One full-grid additive projection: four-active unamplified blocks

This is a **different positive comparison** from the raw unit
grid. Use the true right tables, four nonzero lifts, eight distinct
right primes, and \(R\asymp S\) **without amplification**.
The following two selected four-active Kummer blocks of the
full-grid, one-axis-centered norm satisfy
\[
                    \ll A^\epsilon (1+H^2/N)\mathcal V_4 ,
                    \qquad \mathcal V_4=N^2 S^7 H^4:
\]
1. Four odd factors active, both even \(q_2,q_4\) principal light,
   as in [unamplified all-n four odd](2026-12-16-first-box-physical-schatten-raw-four-odd-unamplified-x.md).
2. One odd and one even active per cluster, the other odd factor
   principal light, as in
   [unamplified all-n four mixed](2026-12-16-first-box-physical-schatten-raw-mixed-four-active-unamplified-x.md).

Here **all original \(n_i\)** are retained. In this comparison
the original frequency zero is annihilated by the full additive
\(u\) projection itself, not by a separate \(n_i=0\) insertion.
The other active patterns are not bounded, and this result does
not identify the one-axis projection with the original projected
trace termwise.

## 1. Positive comparison and the exact rank subtraction weights

Let \(B_R\) be the actual four-nonzero-lift table as a matrix on
\(x\bmod u,\ y\bmod R\), with all original integer numerators.
On unit coordinates let the original projections be onto
mean-zero functions. The isometric embedding of the \(u\)-unit
space by zero extension takes its original mean-zero subspace
into the full counting-measure subspace
\(\{g:\sum_{x\bmod u}g(x)=0\}\). Thus its orthogonal projector
(after embedding), \(P_u^*\), is a subprojection of
\(\widetilde\Pi_u=I-\mathbf1\mathbf1^*/u\).
The embedded right projector \(P_R^*\) is similarly a contraction.
Consequently for the original true \(R\)
\[
  \|P_u^* B_R P_R^*\|_{S_4}
       =\|P_u^*\,\widetilde\Pi_u B_R\,P_R^*\|_{S_4}
       \le \|\widetilde\Pi_u B_R\|_{S_4}.
\]
This uses the actual \(B_R\) extending the original unit entries,
not an identification of original and full-grid diagonal kernels.
The upper norm is positive for each \(R\), so broaden the original
\(R\)'s to the same smooth positive integer envelope as in the
unamplified all-n notes, preserving the true right coprimality.
Only now expand its trace. The two right kernels are full
\(R\)-deltas. The two left Fourier kernels are exactly
\[
 u\big(\mathbf1_{\lambda=\mu\bmod u}
       -\mathbf1_{\lambda=\mu=0\bmod u}\big).
\]
Indeed the second term is the coefficient of the global rank-one
constant projector, with counting measure. The left edges are
\(\{1,4\}\) and \(\{2,3\}\).
On each edge first impose its ordinary equality. If its subtraction
is selected, impose \(n_1/D_1=0\bmod u\) or \(n_2/D_2=0\bmod u\),
respectively. The other endpoint then also vanishes modulo \(u\).
Use an extra Fourier variable \(j_1\) or \(j_2\bmod u\) for these
masks, each with factor \(1/u\), and sign \((-1)^e\) for \(e\)
selected subtractions. An absent variable is defined as 0.
The **old** \(s,t\) factors still cancel the two powers \(u\)
in the two left kernels, not these new \(u^{-e}\)'s.

All \(n_i\)'s can be completed in this expansion, with their
same original smooth caps. The full projection annihilates
every \(n_i\equiv0\bmod u\), including \(n_i=0\), before the
norm is expanded; there is no need to enumerate their
corrections separately in this chart. The selected four-active
Kummer blocks also vanish at \(v=0\) or \(w=0\) **before**
expanding the Gaussian atoms: all shift reads of the active
slots in that cluster are multiples of \(V_i\), and the
complete nonprincipal reconstruction vanishes then. Thus one
may restrict \(v,w\ne0\) in these blocks on the true source,
then use the same exact finite removal of inserted lift zeros
after atom formation. This is not the false implication that
a single original \(n_i=0\) forces \(V_i=0\) at unamplified width.

## 2. Exact extra Fourier signs in the shared return

As usual \(n_2/D_2=n_1/D_1-Rv/(D_1D_2)\) on the right edge.
Thus the \(j_2\) phase adds \(j_2 n_1/D_1\) and
\(-Rj_2 v/(D_1D_2)\) to the additive \(u\) numerator.
After the \(s\) alignment, write
\[
       T=t+j_2,\qquad U=T+j_1,\qquad
               H_1\equiv-U,\quad H_3\equiv t\pmod u .
\]
The whole \(u\) phase placed in the first cluster reads
\(-T\), **not** \(H_1\) when \(j_1\ne0\). Equivalently the
\(u\) read \(X+tB\) in the common \(X\) waveform becomes
\(X+T B\); the \(s\)-alignment remains identical.
At the odd right primes the reads are the actual shifted
\(H_i,H_i+u d_i\), and at any pure even prime the read is
\(u d_{i+1}\). The \(PQ/(Df)=\kappa\) completion factor
still cancels its full omission coefficient; only the \(u\)
read has changed. No extra \(R\) inverse is introduced in
artificial terms. In particular \(R\) is allowed to be
nonunit **after** the same true coprime derivation and
exact omission expansion, not by reinterpreting an
original rank mask on an artificial level.

Use \(B_i,f_i,P_i=(D_iD_{i+1})/(B_i f_i)\) as in the
mixed all-n proof (the same convention includes the fixed
even \(D_{i+1}\) in four odd). The two actual Poisson
frequencies obey
\[
 P_3\xi-P_1\nu+R T=0\bmod u,\quad
 \ell\mid P_1\nu+R Z_\ell\quad(\ell\mid f_1),\quad
 \ell\mid P_3\xi+R Z_\ell\quad(\ell\mid f_3).
\]
Indeed the first progression has the CRT read \(-T\) at
\(u\), giving residual \(P_1\nu-RT\), and the same right
reads as before. The second Poisson thus gives the displayed
\(u\) relation. Pure lock denominators, prefactors
\(1/(uB_1),1/B_3\), mixed Fourier transforms and translated
caps are unchanged except for the class of \(H_1\).
In a saturated cluster \(\nu_i\) remains absolutely
\(o(u)\), of width \(u/M_{\rm even}\) (or \(u/L_{\rm even}\)
with true larger-cap mixed recentering), and its center is
fixed by already chosen \(P_i,R,d_{\rm even}\), not by \(t,j\)
or any pure-prime choice. In a nonsaturated cluster only
zero survives. Use all the actual angle savings of the
two all-n notes, none based on a cap depending on \(j\).
In particular an even exact-zero pure lock is impossible:
its integer equality forces \(\nu_i=0\bmod u\), then
\(\nu_i=0\) by absolute shortness, contrary to \(d_{\rm even}\ne0\).

## 3. Generic short modes and all odd exact-zero branches

If one cluster is nonsaturated, orient it second. For clarity,
if the masks were already opened, write
\(E_1=n_1/D_1-n_4/D_4,\ E_2=n_3/D_3-n_2/D_2\).
Then \(E_1+E_2=R\, [v/(D_1D_2)+w/(D_3D_4)]\).
Exchanging the two clusters sends
\((j_1',j_2')=(j_2,j_1)\),
\(t'=-t-j_1-j_2\), and \(s'=s+t+j_1\), by representing
the old \(n_2/D_2\) at the new \(n_1/D_1\) and the
old \(n_1/D_1\) at the new \(n_2/D_2\).
Thus \(T'=-T,\ U'=-t\), and the two \(H_i\) classes
swap correctly; \(u^{-e}\) and its sign are unchanged. The remaining
\(u\)-class in the first short window selects at most one
frequency. The \(j\) choices cost exactly \(u^e\), paid by
\(u^{-e}\). Any needed true odd \(Z=0\) condition puts
\(U=0\) for a first-cluster \(Z\), or \(t=0\) for a second,
fixing one \(h_i\) and deleting at least one layer in the
\(t,j\) count. This costs at most \(H^2/N\) together,
whether the two constraints coincide or not. An exact-zero
with nonzero \(RZ\) still exchanges its own matching even
prime after choosing \(t,j,H_i,d_i\), without needing its
recovery to define an additional \(j\).
Thus the original nonsaturated budget is unchanged.

Consider two saturated clusters. Before counting
\((t,j_1,j_2,\nu,\xi)\), the ordinary prime recovery and
amplitude factor is \(\ll \eta_1\eta_3 S^4H^2/u\) as in
the two all-n notes (in four odd one may take \(\eta_i=M_{\rm
even}\)). After \(\#u\), the \(s\)-factor \(u\) and the
\(R^2\)-weighted sum, an effective count \(D\) of these
tuples, **including** \(u^{-e}\), contributes at most
\(D\,\eta_1\eta_3/(N H^2)\) relative to \(\mathcal V_4\),
with the named fixed-\(h\) penalties when needed.

For \(u\nmid R\) and no exact-zero matching integer,
choose both short frequencies first. They fix \(T\);
the selected \(j\)'s are free and \(t=T-j_2\).
The \(u^e\) extras cancel and the ordinary short-frequency
estimate is unchanged. Nonzero matching divisors are
recovered as in all-n.

For an exact-zero odd lock in cluster 1 the linkage gives
\(P_3\xi=R j_1\bmod u\); a cluster-3 exact zero gives
\(P_1\nu=R j_2\bmod u\). The reductions use
\(Z_{\ell,1}\equiv-U\), \(Z_{\ell,3}\equiv t\).
There is at most one exact-zero lock per cluster; in
four odd the two possible integers differ by the nonzero
\(Ru d_i\), and in mixed the even zero is impossible.

* Single zero, nonzero \(Z\) in cluster 1. If \(j_1\)
  is absent, \(\xi=0\). Choose \(t\) and the other optional
  \(j_2\), then \(H_1,d_i\); swap its own \(p_2\mid RZ\)
  and determine \(\nu\) by the exact equation. Effective
  count \(O(u)\). If \(j_1\) is present, choose the opposite
  short \(\xi\) with \(P_3\) already fixed (no opposite
  exact zero), thereby fixing \(j_1\). Choose \(t\)
  and free \(j_2\) next, then make the same swap and
  determine \(\nu\). The additional short window has
  \(O(A^\epsilon u/L_{\rm even})\) choices and an extra
  \(1/u\), so effective count no larger than \(O(A^\epsilon u)\).
  The cluster-3 mirror uses \(j_2\) and \(\nu\).
* Single zero with \(Z=0\) in cluster 1. Then \(\nu=0\)
  and \(U=0\), and one \(h_1\) is fixed. If \(j_1\) is
  absent, \(\xi=T=0\); the free \(j_2\) is exactly paid.
  If \(j_1\) is present, choose the short \(\xi\) determining
  \(T\), then \(j_1=-T\), and choose the optional \(j_2\).
  The weighted count is at most constant up to \(A^\epsilon\).
  In the mirror, \(\xi=t=0\) and \(\nu\) determines the
  optional \(j_2\) while any \(j_1\) is paid.
* Two zeros. Reduction of the two exact equations and the
  linkage gives \(j_1=-t,\ j_2=T-t\). If both \(Z\)'s are
  nonzero, both \(j\)'s must be selected (otherwise the
  relevant opposite frequency would be zero). Choose \(t,T\)
  first, then the independent \(H_i,d_i\) windows and two
  **different** matching even primes from their nonzero
  \(RZ_i\); each of \(\nu,\xi\) is now exact. The \(O(u^2)\)
  choices cost \(u^{-2}\), so effective count at most 1.
  If just the first \(Z=0\), \(\nu=0\) forces \(j_2=0\),
  and the opposite nonzero requires \(j_1\) selected.
  Choose \(t\), fixing \(T=t,j_1=-t\); the prefactor pays
  it, and one \(h_i\) is fixed. For just the second \(Z=0\)
  the mirror uses \(t=0,j_1=0\) and \(j_2=T\) selected.
  If both \(Z=0\), both frequencies, \(t,T,j_1,j_2\) all
  vanish and at most two \(h_i\) are fixed. No divisor
  bound is applied at zero. The worst \(H^2/N\) budget is
  the same as before.

When \(u\mid R\) artificially, sum the actual \(R\) multiples
at the usual \(1/u\) density. Keep \(t\) arbitrary, pay all
\(u^e\) choices of \(j\) against \(u^{-e}\), and use the
one shared class in the short ranges. An exact zero forces
its own frequency to vanish modulo \(u\) and hence to be
zero, so must have \(Z=0\). The condition \(U=0\) or \(t=0\)
removes at least one entire layer even when a \(j\) is
selected; both-zero loss for \(h_i\) remains \(\le H^2/N\).
This is uniform in whether \(u\) was an omission or a
nonunit return on another omission.

## 4. Inserted lift zeros and remaining scope

At own \(V_i=0\), all atomic pure phases equal 1. Do not pay
any raw zero with \(1/B_i\). Return the full \(H_i\) progression
with its true class \(-U\) or \(t\) before doing a high-pass
angle replacement, exactly as in the two all-n notes. The
class change does not move a cut into a complete \(d\)-sum.
Retain an actual vertical \(Z\) or static gate in the cases
where the raw own-zero bound used it. In the mixed block
one can as before orient the sole active odd as \(p_i\) at
its own zero to keep any \(Z\)-gate independent of the odd
angle. The raw \(S^2H,SH\) nonsaturated bounds and \(SH^2\)
saturated/mixed ones are unchanged.
If the other lift remains, it is in its zero \(uB_i\) class,
so every \(u\) phase is 1 on that progression, including the
added \(j_2\) phase. Its full pure completion uses the
unrestricted short frequency window and independent matching
prime recovery; no shared class saving is credited.
Zero \(Z\) costs have their own \(U=0\) or \(t=0\) layer.
The \(u^e\) possible \(j\)'s pay precisely \(u^{-e}\), without
inserting any false nonzero-numerator condition inside the
analytic progression. Both inserted zeros have the same
raw bounds and no progression density. All corrections
fit the original single-/double-zero margins.

Thus the selected blocks are bounded with the true two
rank subtractions and both-sign inclusion-exclusion on the
new full-grid projection comparison. No conclusion for the
remaining Kummer activity patterns, repeated-prime terms,
or the whole projected norm follows. The check script tests
the two projector masks, the reoriented CRT, and the exact
linked-zero rules with all four choices of selected edges.

[Exact checker](check_first_box_physical_schatten_full_u_projected_four_active_x.py) tests both rank masks and linked zero cases.
