# Two dependent odd static slots in the unamplified full-u trace

Use the full-grid additive \(u\) projection and its four exact
signed Fourier masks from
[full-u four active](2026-12-16-first-box-physical-schatten-full-u-projected-four-active-x.md),
with no \(R=m r\) amplification and with all original integer
numerators. In each of the two clusters, select the following
atomic configuration, after Gaussian/principal intersection
expansion on the complete shared \(X\):
* one odd static prime \(\ell_i\mid Z_{s,i}\) (\(i=1,3\)):
  its gate includes \(Z\), not lift divisibility; an extra
  \(R\)-gate can be retained;
* even \(q_{i+1}\) vertical; the other odd prime pure additive
  or vertical, with the true extra \(R,Z\) gates on any
  vertical intersections.

Thus each \(a_i=2\), its unique static slot is **dependent**,
and both even slots are nonpure. All eight right primes are
distinct and all four original lifts \(d_j\ne0\).
Then these two-cluster atoms, including the true/inserted
zero lifts, are bounded by
\[
                    \ll A^\epsilon(1+H^2/N)\mathcal V_4,
                       \qquad \mathcal V_4=N^2 S^7 H^4.
\]
In particular this treats a paired case not covered by the
independent-static criterion. It does **not** treat even-pure
dependent atoms, all-dynamic clusters, the other active
patterns, or the whole projected norm.

## 1. Exact setup: dependent reads determine the H grid

The even vertical gates are independent of their actual short
nonzero \(d_{i+1}\); any nonzero even multiple at which this
fails is an arbitrary Schwartz tail. Restore those tails
when performing the full high-pass sum \(-W_0\) before mixed
splitting. Keep the odd \(d_i\) nonzero until the separate
zero-lift treatment. The exact shared-\(X\) output includes
the \(PQ/(Df)=\kappa\) coefficient cancelling the omission
scalar, and yields the true returned \(R=\kappa j\asymp S>0\).
Any \(\kappa\)-divisibility restriction is retained through
this exact transform, and only discarded in upper counts.
In particular a later \(R\bmod u\) counting restriction
is imposed on the already returned \(R\) integers, not on
a reciprocal or a different real scale.

Write \(p_i^*=p_{i+1}\) for the even free prime,
\(P_i=p_i^*\ell_i\), and \(B_i,f_i\) for the chosen lift and
pure prime products. The generalized two-progressions have
\(B_i f_i=D_iD_{i+1}/P_i\), factor \(1/(uB_1)\), then
\(1/B_3\), and centered short frequency windows
\[
     |\nu|\ll A^\epsilon u/L_2,\qquad
     |\xi|\ll A^\epsilon u/L_4 .
\]
There is no translated even centre because those caps were
collapsed; their larger scales \(L_2,L_4\) genuinely control
these widths. Both frequencies are absolutely \(o(u)\).
The \(1/B_i\)'s pay the vertical primes (including both
when both dynamic slots are vertical). Any pure matching
equation is \(\ell\mid P_i\nu_i+R Z_{p,i}\), where \(Z_{p,i}\)
denotes that cluster's pure odd read, when present.
The signed difference between \(Z_{p,i}\) and \(Z_{s,i}\)
is \(\pm u d_i\); it is nonzero and a unit modulo \(\ell_i\).

Write \(Z_{s,i}=\ell_i z_i\), \(z_i\in\mathbb Z\), with zero
allowed; actual arch bounds give \(|z_i|\ll A^\epsilon u/H_0\).
This is absolutely \(o(u)\), so every nonzero \(z_i\) is a
true \(u\)-unit. The shifted exact \(H_i\) window may depend
on \(d_i\), but a common larger absolute window gives this
uniform bound independently of \(R\), and a read
\((\ell_i,z_i,d_i)\) determines \(H_i\) exactly. Do not also
count its old \(H_i\) window. Write \(t,T,U,j_1,j_2\)
as in the full-u comparison, including weight \(u^{-e}\)
for the \(e\) selected masks. A dependent read gives
\[
 U=-\ell_1z_1,\quad t=\ell_3 z_3\pmod u,\qquad
 P_3\xi-P_1\nu+R T=0\pmod u,\quad
 T=t+j_2,\quad U=T+j_1 .
\]
All equations follow from the exact shifted Fourier phases;
\(R\) is not inverted in obtaining them.

For reference, fix the two ordinary free even \(p_i^*\)'s.
Recover pure nonzero matching divisors only once their other
operands are fixed. Before counting \(z_i,\ell_i,\nu,\xi\)
and returned \(R\), the normalized factor is
\[
       {M_2M_4 L_{-,1}L_{-,3}\over N S^2 H^2}.
\]
Indeed for one cluster the two corner factors, \(n\)-integral
and \(d_i\) window (but **not** an \(H_i\) count) combine to
\(M_{i+1} L_{-,i}/S^2\). Multiply by the two lift lengths
\(S^2 L_{+,i}\), the common \(1/u\), the two free \(p_i^*\)
choices \(S^2\), the \(N\) left levels, the old \(s\) factor
\(u\) and the \(R^2\)-weighted scale \(S^3\); divide by
\(\mathcal V_4\). In using this factor, all counts below for
\(R\) are relative to its original length \(S\)
(\(R^2\asymp S^2\) uniformly). The old \(t\)-count is
also **not** included: \(t,U\) are fixed by the two
dependent reads and no further factor for them is allowed.

## 2. Ordinary unit R counts, with all four mask choices

Suppose \(u\nmid R\) and all pure matching integers present
are nonzero. Their right primes will be recovered only after
choosing the actual reads. Denote window lengths by
\(W_z=A^\epsilon u/H_0,\ W_\nu=A^\epsilon u/L_2,\
W_\xi=A^\epsilon u/L_4\).

With no masks, \(T=t=U\), hence
\(\ell_1 z_1+\ell_3 z_3=0\bmod u\). If both \(z_i\)
are nonzero, eliminate the label ratio in the linked equation:
\[
               R=-p_4\xi/z_3-p_2\nu/z_1\bmod u .
\]
Thus after choosing the short \(z_i,\nu,\xi\), \(R\) is
in a true residue class with \(O(S/u)\) representatives.
Fix \(\ell_1\) freely and \(\ell_3\bmod u\) from the first
alignment, with \(O(S/u)\) choices. Then both \(H_i\)
and \(t\) are determined. This saves \(1/u\) in \(R\)
and \(1/u\) in the static-prime pair, relative weighted
count
\[
                        \ll {S^2\over H_0^2}
                                       W_\nu W_\xi A^{O(\epsilon)}.
\]
It matters that the **common** \(R\) is fixed only after the
two short frequency labels and is counted once. Returned
omissions cannot increase its true arithmetic-progression
count.

With only \(j_1\) selected, \(T=t\), and the equation is
\[
           \ell_3(p_4\xi+R z_3)=\ell_1 p_2\nu\bmod u .
\]
If the bracket is nonzero, fix \(\ell_1\) and pin
\(\ell_3\bmod u\); \(j_1=U-T\) is fixed and its weight
\(1/u\) gives the second density. No \(R\) AP is used
in this branch. If the bracket is zero then \(\nu=0\).
For \(z_3\ne0\), \(R\) is fixed modulo \(u\) by that
bracket, so leave both \(\ell_i\) free and count \(R\)
with \(1/u\) density instead. The same weighted bound
holds, with the pinned \(\nu\) only improving it.
If the bracket is zero and \(z_3=0\), then \(\xi=\nu=0\).
There is one \(z\) variable at most, both static primes
may be free, and the \(1/u\) mask coefficient remains:
relative-to-\(R\) count \(O(A^\epsilon S^2/H_0)\),
giving a smaller normalized term.
Only \(j_2\) is the mirror case:
\(\ell_3p_4\xi=\ell_1(p_2\nu+R z_1)\) mod \(u\),
and the same bracket enumeration uses \(z_1\).

With both masks, choose the two static primes, their \(z\)'s,
\(R\) and both short frequencies. The linkage sets \(T\);
the static equations already set \(t,U\). Both \(j\)'s
are determined, so \(u^{-2}\) gives the full two missing
densities. No independent count of \(t\) or \(H_i\) is made.
This includes the possibilities \(z_i=0\) with fewer
short labels.

In the no-mask case a single \(z=0\) is impossible by
the static alignment. If both are zero and both
frequencies nonzero, select \(\ell_1\) freely and
\(\ell_3\bmod u\) from \(P_3\xi=P_1\nu\); the
relative-to-\(R\) count is \(O((S^2/u)W_\nu W_\xi)\),
normalized \(O(1)\). If either frequency is zero both are,
the static primes may both be free and \(t=H_i\)'s
respective class is zero; relative-to-\(R\) count \(O(S^2)\),
normalized at most \(H^2/N\). The \(H_i\)'s are fixed
by \(Z_{s,i}=0,d_i\) here, not given their old window
counts. This covers all static-zero cases not already in
the one-/two-mask enumeration. The generic remaining
contribution has relative \(\ll (N/H^2)(H/H_0)^2\),
a negative power (worst \(-.00913\)).

## 3. Artificial nonunit R and pure exact-zero recovery

If \(u\mid R\), count the actual progression with \(1/u\)
density; the frequency congruence becomes
\(P_3\xi=P_1\nu\bmod u\). If both frequencies are
nonzero, this pins \(\ell_3\bmod u\). The two static
reads still fix \(t,U\); with \(e>0\), \(j_1+j_2=U-t\)
leaves at most \(u^{e-1}\) choices (weight \(u^{-e}\)).
Even ignoring that extra saving the generic unit
budget applies. If both frequencies are zero, with
\(e>0\) this extra mask factor \(1/u\) replaces the
static-prime pin. With \(e=0\) use the static alignment
to pin \(\ell_3\) if the \(z_i\)'s are units; if both
\(z_i=0\) there is still the actual \(R\) density
and no extra short choices. One zero and one nonzero
frequency is impossible. These counts hold for any
omission \(\kappa\) and do not insert a spurious
inverse of a nonunit \(R\).

Now suppose a pure matching integer is exactly zero.
The only pure candidate is the other odd prime. For
example on the left \(P_1\nu+R Z_{p,1}=0\). Reducing
modulo the **static** \(\ell_1\), which divides
\(Z_{s,1}\) but not \(Z_{p,1}\) since
\(Z_{p,1}-Z_{s,1}=\pm u d_1\), forces \(\ell_1\mid R\).
Consequently both clusters cannot have exact pure zeros,
nor can \(u\mid R\) in this branch: on the fixed returned
support \(R\le C S\), while a product of two distinct
right primes is \(\gg S^2\), and \(u\ell_i\gg NS\).
Both exceed \(C S\) for large \(A\), uniformly in omissions.
It also gives \(Z_{p,1}\ne0\) by that same static
divisibility. If \(Z_{s,1}=0\) here, then
\(p_2\mid R u d_1\) by the matching zero, impossible:
\(p_2\) is distinct from \(\ell_1\mid R\), \(R\ll S^2\)
and \(0<|d_1|\ll S\). Hence \(z_1\ne0\).

The correct recovery order is now: choose \(R\), recover
\(\ell_1\) as its divisor, choose \(z_1,d_1\) and hence
\(Z_{p,1}\), swap the free \(p_2\) for one choice
among divisors of \(RZ_{p,1}\), and let the matched pure
odd prime be free. The equality determines \(\nu\)
exactly. The other \(p_4\) stays free. This substitutes
one free prime for one free prime, not two.
With no masks the other frequency is zero by the
linked-zero equation, and \(\ell_3\bmod u\) pinned by
the static alignment (both \(z_i\) units). Bound by
\(O(A^\epsilon(S/u)W_z^2)\) relative to the \(R\) length.
If any mask is present, leave \(\ell_3\) free, choose
\(\xi\) in its full short window, then determine \(T\)
and the mask values from \(t,U\); at least \(1/u\)
remains. Count \(O(A^\epsilon(S/u)W_z^2 W_\xi)\),
both clearly within the preceding generic budget.
Mirror for a right exact zero. This argument uses
a different recovery of \(\ell_1\) than generic,
and never credits its generic bucket saving as well.
All remaining pure locks are genuinely nonzero.

## 4. Actual and inserted lift-zero coordinates

If the selected atoms do not vanish at their own lift zero
(for example principal-heavy vertical pieces), count the
actual zero case. For the nonzero domain use exact finite
inclusion-exclusion of the inserted lift zeros with the
same bounds. At an own zero never credit its \(1/B_i\).
Restore the full \(H_i\) grid first before any complete
\(d_i\) high-pass identity; the Fourier tails of a moving
arch are not restrictions on that identity.

The even angle collapses as above. Before odd saving and
any static payment the raw estimate is \(S^3 H\).
If the other odd slot has no retained \(Z\)-gate, orient
the dependent static as \(p_i\) with read \(H_i\).
All pure phases are 1 at the zero lift. The other odd
factor now has no \(d_i\) dependence, and collapse its
full odd angle as well. Keep the intrinsic static gate:
a nonzero \(Z_s\) pays one nonzero divisor, giving \(SH^2\);
if \(Z_s=0\), the fixed \(h_i\) instead gives \(SH^3\)
on the genuine \(U=0\) or \(t=0\) layer. If the other
odd slot does have a retained \(Z\)-gate, use both actual
reads without a \(d\) collapse. When both nonzero, recover
their two distinct primes and obtain \(SH\); if one is
zero, fix its \(h_i\) and recover the other nonzero
divisor, obtaining \(SH^2\). Both cannot be zero since
the true \(d_i\ne0\). These are alternative counts, not
two payments for the same prime.

If one lift is zero, the other lies in its zero \(uB_i\)
class. All \(u\) phases are 1 there, and use its full
pure frequency window with the actual \(1/(uB_i)\).
No further common class saving is claimed. For this
single remaining cluster the dependent static can be
recovered from its actual \(Z\) after choosing \(t,j,H_i\)
and the nonzero prime choices: no unknown \(P_i\) appears
in a shared choice anymore. Ordinary pair count is
\(\ll S^2H^2/H_0\); a static \(Z=0\) can cost \(H\)
only in its true \(U=0\) or \(t=0\) layer. If a pure
matching zero occurs, its ordinary nonzero-\(RZ\) even
swap applies (pure zero \(Z\) is not possible together with
the dependent static). Both possible \(H\) losses on
the two clusters use at least one entire removed \(t,j\)
layer including the \(u^{-e}\) mask coefficients.
Thus single zero costs relative \(N/(SH_0)(1+H^2/N)\)
and double zero \(N/S^2(1+H^2/N)\).
All artificial zero corrections and actual zero sectors fit.
The worst exponent remains \(2h-z\le .015420\), with strict
positive margin. There is no application of this estimate
to an even-pure dependent sector.

[Exact checker](check_first_box_physical_schatten_full_u_dependent_odd_static_x.py) verifies the dependent recovery and exceptional locks.
