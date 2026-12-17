# Unamplified all-n: one active odd and one active even in each cluster

Use the same unamplified raw **all-n** four-delta, eight-distinct,
\(v,w\ne0\) summand as
[four odd](2026-12-16-first-box-physical-schatten-raw-four-odd-unamplified-x.md).
All four original lift slots have \(d_i\ne0\).
In each cluster take the **full** Kummer factors of the even
\(q_{i+1}\) and exactly one odd prime of \(D_i\) (where \(i=1,3\)).
The other odd prime in each cluster is principal light.
Then this selected four-active block is
\[
            \ll A^\epsilon (1+H^2/N)\mathcal V_4,\qquad
                       \mathcal V_4=N^2 S^7 H^4 .
\]
There is no \(t\)-cutoff or amplification. In the exact
original-numerator inclusion-exclusion of four odd §1 a marked
cluster has only one possible nonprincipal local slot, so it
never enters this four-active block. The correction supports
are exactly as there, and their other mixed-character terms
remain unestimated. This is not a bound for a whole positive
norm, the original projected D8, or arbitrary other right
activity patterns.

## 1. Keep exact atoms and their one true angle saving

Split all four active Gaussians into pure/scalar/negative-union
pieces and expand the heavy intersections with their exact signs.
Use \(B_i\) for the lift gates in cluster \(i\) and \(f_i\)
for the pure slots, as in four odd. Here \(a_i=\omega(B_i f_i)\le2\).
For the odd active local read, \(Z_\ell=H_i\) or
\(H_i+u d_i\). For the even pure local read it is \(u d_{i+1}\).
A nonpure even gate, on the true short nonzero \(d_{i+1}\)
range, depends only on \(R,V_i\), not on \(d_{i+1}\):
the gate \(q_{i+1}\mid d_{i+1}\) has no such short nonzero
representative. Its omitted tails are arbitrarily small and
may be restored for the full high-pass identity. All exact
omission and true coprime source rules of four odd hold here.

At least one true angle window per cluster is saved as follows.
* If the even slot is nonpure, replace the entire nonzero even
  \(d_{i+1}\) sum by \(-W_0\); the odd \(d_i\) need not be
  collapsed. A scalar pays the even prime, an \(R\) gate
  recovers it, and a lift gate uses its \(1/B_i\) density.
* If the even slot is pure and the odd active slot is pure or
  static (no \(V_i\)-gate), orient the odd active slot as \(p_i\)
  by the whole swap of [PV/PV](2026-12-16-first-box-physical-schatten-raw-four-odd-pvpv-x.md).
  The remaining odd \(q_i\) is principal light and the odd
  \(Z\) read is \(H_i\), independent of the new \(d_i\).
  Hence the full odd \(d_i\ne0\) sum is \(-W_0\).
* If the even slot is pure and the odd slot is vertical,
  orient that vertical as \(q_i\). When its intersection has
  no \(Z\) gate, collapse the odd \(d_i\) as before. If it
  has a nonzero \(Z\) gate, recover that vertical prime from
  the fixed nonzero \(Z\) **in addition** to its \(1/B_i\)
  density; this saves \(1/S\). If \(Z=0\), fix \(h_i=-d_i\)
  (in the reoriented coordinates) and \(t=0\), saving the
  true \(L_{-,i}/S\) count. The other odd slot here is just
  the principal light; there is no second dependent gate.

All angle replacements precede mixed mode splitting and moving
Fourier tail truncations. Cap and prime weights are transported
with their slots in a swap. The shared-\(X\) modulus \(PQ\),
the original \(D_i\)'s and the omitted prime sets are invariant
under the odd swap. Including the corner coefficients, the
\(n\)-integral size and the \(H_i,d_i,d_{i+1}\) window counts,
the raw pair prefactor before any one-angle saving was 1:
\[
 (M_iM_{i+1}/S^2)(L_{-,i}/S)(S/L_{-,i})
       (S/M_i)(S/M_{i+1})=1 .
\]
After the preceding saving denote the resulting bound
\(\eta_i/S\), with \(\eta_i\le H\) (use \(M_{i+1}\), \(M_i\),
\(1\) or \(L_{-,i}\) respectively). This convention does not
credit both a collapse and a second recovery for the same
angle. An unpaid zero odd static/pure read can only cost
\(L_{-,i}\le H\) on the \(t=0\) layer, after fixing the
remaining \(d\)'s. The vertical extra fixed \(h_i\) was
already credited inside \(\eta_i\), not counted again.

## 2. General simultaneous completion and the actual cap widths

Write \(L=D_iD_{i+1}\) temporarily for a cluster's right
denominator product (not the arch scales \(L_i\)), and
\(P_i=L/(B_i f_i)\). It always includes \(p_{i+1}\) and any
static right primes. Place the whole \(u\) phase in cluster
1 by the original alignment, set \(v=B_1 b\), and complete
on its true \(u\) class as in [linked even](2026-12-16-first-box-physical-schatten-raw-linked-even-vertical-x.md).
The Fourier argument is \(\lambda=\nu/(u B_1 f_1)\) with
prefactor \(1/(uB_1)\). The exact remaining phase and locks are
\[
 e_u(-w Q_0\overline{D_3D_4}),\quad Q_0=P_1\nu+RH_1,
 \qquad \ell\mid P_1\nu+R Z_\ell\quad(\ell\mid f_1).
\]
For completeness, the combined initial phase in \(b\) is
\(e_{u f_1}(R B_1 b Z\,\overline{B_1P_1})\), with \(Z\)
reading \(H_1\) at \(u\) and the named \(Z_\ell\) at each
pure \(\ell\). With \(\nu=f_1 a-R B_1 Z\overline{B_1P_1}\)
and \(b_0=-w L\overline{B_1D_3D_4}\bmod u\),
the progression phase \(e_u(a b_0)\) is exactly the
displayed remaining phase. In cluster 3 set \(w=B_3 c\).
The phase modulo \(u f_3\) has read
\(-Q_0\overline{P_3}\) at \(u\) and \(R Z_\ell\overline{P_3}\)
at each pure \(\ell\). Its shifted frequency \(\xi\) has
prefactor \(1/B_3\), Fourier argument \(\xi/(u B_3f_3)\) and
locks
\[
 P_3\xi\equiv P_1\nu+RH_1\pmod u,\qquad
                  \ell\mid P_3\xi+R Z_\ell\quad(\ell\mid f_3).
\]
All denominators here are units at the inverses used; no
inverse of returned \(R\) occurs in these CRT identities.

In an exact cluster Fourier product the two arch reads are
\(D_{i+1}\rho_{\rm even}=P_i\nu_i/(uR)\) and
\(D_i\rho_{\rm odd}=H_i/u+P_i\nu_i/(uR)\). If the larger even
cap is assigned to the \(q\) slot, its centre in the first
read is \(-d_{i+1}\); otherwise zero. In a collapsed even
cap it is always zero. The odd larger cap similarly puts
the second read at \(-d_i\) or zero. Therefore the \(\nu_i\)
window is centred at either \(0\) or \(-uR d_{i+1}/P_i\),
of width \(O(A^\epsilon u R S/(P_i L_{i+1}))\); the \(H_i\)
window is \(O(A^\epsilon u S/L_{-,i})\) at the difference
of these centres scaled by \(u\). This uses both true mixed
caps, as derived in linked even; it does not move a sharp
real cap through a high-pass identity.
If \(a_i=2\), \(P_i\asymp S^2\), and the whole frequency
window including its centre is \(o(u)\), even when
\(d_{i+1}\) remains nonzero: its scale is at most
\(A^\epsilon u/H_0\). Its **width** is \(O(A^\epsilon u/L_{i+1})\).
If \(a_i\le1\), \(P_i\gg S^3\), and the full frequency
window, including its centre, is \(o(1)\), so only zero
survives at arbitrary Schwartz accuracy. These assertions
use \(R\asymp S\) and true \(|d_{i+1}|\ll A^\epsilon S/M_{i+1}\).
The \(H_i\)-window bound plus \(\eta_i/S\) incorporates the
retained real cap volumes; the actual Fourier integral
before the progression prefactor is
\(O((L_{-,i}/S)(S^2 L_{+,i}))\) from the exact product.

## 3. Mode budgets, with exact-zero swaps

If one \(a_i\le1\), orient it as the second cluster by exchanging
clusters and negating \(t\); its Fourier frequency is 0 and
it gives \(u\mid P_1\nu+RH_1\). If \(a_1=2\), \(P_1\)
contains only \(p_2\) and the remaining **principal light**
odd prime: it does not contain the two pure/vertical primes
under recovery, so its \(u\) class selects at most one
\(\nu\) in the true short window. If \(a_1\le1\), \(\nu=0\)
already. A pure second-slot gate just uses a nonzero \(RZ\)
divisor (or \(Z=0\) as below).
The \(1/B_i\)'s pay their vertical primes even when the prime
is also recovered for the \(\eta_i\) saving. Every other
static prime is paid by its light scalar or its
\(R,Z\) gate. The one free even \(p\) per cluster supplies
\(S\), with the usual one-prime swap for an exact-zero odd
lock with \(RZ\ne0\). The pair bounds are then at most
\((\eta_1/S)S\,S^2H/u\le S^2H^2/u\) and
\((\eta_3/S)S\,S^2H\le S^2H^2\).
The \(Z=0\) fixed-\(h_i\) losses have cost at most \(H^2/N\)
on one \(t=0\) layer, so the outer \(N^2,u,S^3\)
give the asserted budget.

If both \(a_i=2\), both \(P_i\) contain only the matching free
even \(p_{i+1}\) and the other, principal-light odd prime.
In the ordinary prime recovery order the factor before
counting \((t,\nu,\xi)\) is
\[
               O(A^\epsilon\eta_1\eta_3 S^4 H^2/u).
\]
Fix these \(P_i\) and \(R,d_i,d_{i+1}\) first. For \(u\nmid R\),
choose \(\nu,\xi\) in their genuine (possibly shifted) windows;
\(P_3\xi-P_1\nu+Rt\equiv0\) determines the unique \(t\).
The number is \(O(A^\epsilon u^2/(L_2L_4))\), and then
recover all nonzero pure matching divisors after choosing
the \(H_i\) windows. The relative budget is at most
\((N/H^2)(H/H_0)^2\), which is a negative power.

An even pure **exact-zero** lock is impossible in a short
window: \(P_i\nu_i+R u d_{i+1}=0\) implies \(u\mid\nu_i\),
hence \(\nu_i=0\), contradicting original \(d_{i+1}\ne0\).
An odd exact-zero lock pins the *opposite* frequency to zero
by the linked class. If its own \(R Z_\ell\ne0\), count
\(t\) first, fix \(H_i,d_i\), swap its matching even
\(p_{i+1}\mid R Z_\ell\) (recover this one divisor before
the frequency), and use the exact zero equation to determine
its own frequency. This leaves \(O(N)\) triples and the
same net free primes; relative bound \(\eta_1\eta_3/H^2\le1\).
If an odd \(Z=0\) causes a zero lock, both frequencies
and \(t\) are zero and one \(h_i\) is fixed. If there are
two exact zeros (one in each cluster), the opposite pin
makes the other zero have \(Z=0\), hence both \(Z\)'s are
zero. The two \(h_i\) losses cost at most \(H^2\) against
one triple, giving relative \(\le H^2/N\).
These recovery orders do not choose \(t\) through a prime
that itself requires knowing \(t\).

When \(u\mid R\) artificially, count actual multiples
in the \(R^2\)-weighted \(R\)-sum, saving \(1/u\).
In the short ranges one linked class still leaves at most
one of the frequencies given the other, even for a shifted
cap; count arbitrary \(t\).
The relative generic bound is \(\le1/H_0\).
An odd exact-zero with \(RZ\ne0\) is impossible here
(\(u\mid\nu_i\) would force \(\nu_i=0\)), and the true
\(Z=0\) bounds may use their own \(t=0\) layer as before.

## 4. Artificial lift zeros, separately from original-n correction

Insert and subtract the two lift zeros by finite inclusion-
exclusion on each same returned omission. When a cluster is
at its own zero, all pure phases are exactly 1 there, and
there is no \(1/B_i\) saving. All even gates may be kept
independent of the nonzero \(d_{i+1}\) with the same negligible
tail allowance, so collapse that angle. At this own zero
one may independently orient its sole active odd as \(p_i\):
any retained odd \(Z\) gate now reads \(H_i\), independent of
the new \(d_i\), and the other odd slot is principal light.
Restore the full \(H_i\) progression first and perform the
full odd \(d_i\ne0\) high-pass replacement. None of this
is applied inside a translated tail mask, or to a nonzero
\(V_i\) in that cluster. Both angle replacements give
\(M_i M_{i+1}/S^2\), and one principal light leaves only
three free right choices, so the raw own-zero bound is
\(SH^2\), retaining any actually used masks.

If the other variable remains, it lies in the zero \(uB_i\)
class and has its genuine pure completion before the count.
Its short full window, with prefactor \(1/(uB_i)\), gives
pair \(\ll S^2 H^2/H_0\) (if \(a_i\le1\) only zero gives
the smaller \(S^2H^2/u\)). Exact-zero with \(RZ\ne0\) still
swaps one matching \(p_{i+1}\); an odd \(Z=0\) pins the
frequency and fixes its own \(h_i\), on the true \(t=0\)
layer. The even exact-zero cannot occur for the same
short absolute reason when that angle is still nonzero.
This yields overall \(N/(S H_0)\) relative for a single
inserted zero, apart from at most \(1+H^2/N\) in the
fixed zero cases. Double zero without any progression
density costs \(N/S^2\) relative.
All such terms are smaller than the stated bound.
The worst exponent is still \(2h-z\le .015420\), with
a strict .000580 margin. Full original-numerator
corrections and all other trace kernels remain separate.

[Exact checker](check_first_box_physical_schatten_raw_mixed_four_active_unamplified_x.py) verifies phase transport and actual arch windows.
