# Independent static atoms in the unamplified full-u trace

Use the same legitimate positive one-axis comparison and its
four signed additive-\(u\) kernels as
[full-u four active](2026-12-16-first-box-physical-schatten-full-u-projected-four-active-x.md).
Fix the all-n, eight-distinct-right-prime part with four genuinely
nonzero lifts \(d_i\). In either cluster each of its three right
local waveforms (\(p_i,q_i,q_{i+1}\)) may select any principal
or nonprincipal component. Expand the full \(X\) return into
its actual Gaussian and principal indicator atoms. We bound the
terms satisfying:
* each cluster has at least one **independent static** atom:
  a scalar \(O(1/S)\) (principal light or Gaussian scalar),
  or a selected nonzero \(R\)-only divisor gate with its actual
  coefficient \(O(1)\);
* the other atoms may be pure additive or an intersection
  carrying cluster-lift divisibility \(V_i\) (further \(Z,R\)
  constraints are allowed), or another static atom, including
  a \(Z\)-dependent gate.

Thus \(a_i\le2\) always; if \(a_i=2\), its only static slot
is the independent one. A \(Z\)-dependent extra static can occur
only when \(a_i\le1\). Here “static” does not mean that the
original slot was principal. This result includes
signed correction atoms in which all six original right slots
were nonprincipal. The bound is
\[
              \ll A^\epsilon(1+H^2/N)\mathcal V_4,\qquad
                        \mathcal V_4=N^2 S^7H^4 .
\]
This is not the full six-active component, an \(n=0\) correction
estimate for a different raw norm, or a closing estimate of
the original projected trace.

## 1. Full local reconstruction and one angle replacement

The \(PQ/(Df)=\kappa\) \(X\)-Poisson factor cancels the true
omission factor as before. An active slot reconstructs as
pure additive plus its scalar minus the unit-failure indicator
\(1_{\ell\mid R V Z}\) times the fixed local coefficient.
A principal local wave contributes its light scalar or a heavy
union \(1_{\ell\mid V Z}\) on the corresponding \(D_\ell\) waveform;
retain all finite intersection signs. The displayed assumptions
refer to these exact atoms, not independent restrictions
inserted into the original weights. At even \(q_{i+1}\) use
\(Z=u d_{i+1}\): its nonzero short angle is a unit there,
and all exceptions have arbitrary Schwartz decay. An even
nonpure gate (principal or Gaussian) is therefore independent
of that even \(d\), and the actual full nonzero even angle
sum equals \(-W_0\), restoring the negligible tails in the
complete identity. If the even slot is pure, an independent
static slot is necessarily odd; orient one such slot as \(q_i\).
Use the exact entire Fourier \(p/q\) swap of PV/PV (including
\(H_i\) reindexing and the true cap transport). The other odd
atom reads \(H_i\) at its \(p_i\) slot, even if it is a pure
factor or a vertical intersection including that \(Z\)-gate.
No factor except the cap now depends on the odd \(d_i\), so
its complete nonzero sum equals \(-W_0\). These replacements
take place before the two mixed cap modes are split, and
before any moving angular Fourier window is truncated.
They use the real orientation of the full high-pass cap,
not a presumed equality after arbitrary modulation.

As in the mixed four-active proof, write \(B_i\) for the
vertical gate product, \(f_i\) for the pure product and
\(P_i=D_iD_{i+1}/(B_i f_i)\).
The number \(a_i=\omega(B_i f_i)\) is at most two. Each
cluster's corner factors and retained \(H,d\) windows give
\(\eta_i/S\), with \(\eta_i=M_{i+1}\) after the even
collapse or \(M_i\) after the odd one. An independent
scalar pays its prime choice, and an \(R\)-only gate fixes
its prime to a nonzero divisor of the **returned** \(R\),
before any \((t,j)\) or pure-prime decision. This also
works for artificial \(u\mid R\). At \(a_i=2\) there is
exactly one independent static prime, and
\(P_i=p_{i+1}\) times this fixed right prime. Thus it is
known before selecting the frequency centre or the \(t\)
class. There is no hidden choice of a prime after using
an inverse involving that prime. If a matching zero swaps
the free \(p_{i+1}\), it is recovered instead from the
nonzero \(RZ_\ell\) by the exact-zero order below. Any static
prime fixed by \(R\) is different from that swapped prime
by eight-distinctness.
A \(Z\)-dependent extra static slot occurs only in a cluster
with \(a_i\le1\), whose frequency is zero after completion.
Recover it from \(Z\ne0\) after \(H_i,d_i\) are fixed,
or take the fixed-\(h_i\), \(U=0\)/\(t=0\) case if \(Z=0\).
There is no dependence cycle using its prime to set a
frequency class: its own frequency was zero and, if the
opposite cluster is saturated, the opposite \(P_i\) was already
independent. If both are nonsaturated, both frequencies are 0.
When a cluster has two static \(Z\)-gates, both cannot be zero
because the two odd reads differ by \(u d_i\ne0\). If the odd
angle was collapsed because the even is pure, that cluster
has at most one extra static.

## 2. Two-progressions and additive-u budget

Use the generalized completion and true mixed arch product of
the unamplified mixed proof. After selecting the two additive
rank subtractions, with \(e\) masks and factor \(u^{-e}\), let
\(T=t+j_2,\ U=T+j_1\) as in the projected proof. Then
\(H_1\equiv-U,\ H_3\equiv t\), and the exact locks are
\[
 P_3\xi-P_1\nu+R T=0\bmod u,\qquad
   \ell\mid P_i\nu_i+R Z_\ell\quad(\ell\mid f_i).
\]
The prefactors are \(1/(uB_1),1/B_3\). Each pays the corresponding
lift progression choices (even when both dynamic slots are
vertical). All retained additional vertical gates are kept
through completion and then bounded by 1, rather than mixed
with the independent static payment. For \(a_i\le1\) the
actual window including its real centre is \(o(1)\), giving
only frequency zero. For \(a_i=2\) its possible even-cap
shift is \(-uR d_{\rm even}/P_i\), and the entire window,
including this centre, is \(o(u)\); width \(O(A^\epsilon
u/L_{\rm even})\). If the even cap is zero the centre is 0.
\(\eta_i/S\) and these widths are just as in the mixed
proof because there is always one actual angle replaced.

If either cluster is nonsaturated, place it second using the
exact \(t,T,U,j\) swap in the projected proof. It imposes a
single \(u\)-class in the first short window or both windows
are zero. The \(u^e\) optional Fourier \(j\)'s cancel their
rank coefficient, and the two ordinary pair counts are
\(\eta_1 S^2H/u,\ \eta_3 S^2H\). An unpaid odd \(Z=0\), whether static or pure, fixes
an \(h_i\) and deletes a layer through \(U=0\) or \(t=0\).
There cannot be two such losses in the same cluster:
if both odd slots remain their reads differ by the nonzero
\(u d_i\); after collapsing the odd angle while even is pure,
one odd slot is the independent static, and the other is
the only candidate. This gives at most \(H^2/N\) extra.

In two saturated clusters, first fix both \(P_i\)'s and
the real angle windows in the generic nonzero-lock branch.
For \(u\nmid R\), the two short frequencies determine
\(T\), before choosing H residues and recovering the pure
primes. This leaves the mixed generic estimate
\((N/H^2)(H/H_0)^2\), since optional \(j\)'s cost exactly
\(u^e\). For an exact-zero odd lock apply the **same**
casewise \(T,U,t\) and \(j\) counting of full-u four active:
left zero yields \(P_3\xi=Rj_1\), right zero
\(P_1\nu=Rj_2\bmod u\).
An absent mask pins the corresponding short frequency;
a present mask is recovered before the matching even-prime
swap, using the opposite fixed \(P\) in a single-zero case.
Both exact-zero swaps, when \(Z\ne0\), recover only their
own matching even prime from \(RZ\); the independent
static prime has already been paid and need not be
recovered through a different mode. Both zero equations
give \(j_1=-t,\ j_2=T-t\); both nonzero \(Z\)'s then require
two present \(j\)'s and the \(u^2\) choices of \(t,T\)
exactly cancel \(u^{-2}\). If one \(Z=0\) its own frequency
and one \(h_i\) are fixed, and the remaining \(t\) degree
is paid by the necessary opposite mask. Two \(Z=0\)
locks fix \(t,T,\nu,\xi,j_1,j_2\); the upper cost is
\(H^2/N\). An even pure exact-zero is impossible on its
true nonzero \(d\) (it would force frequency \(0\bmod u\),
then 0 exactly, then \(d=0\)). If both odd pure slots are
present in a cluster, the even one must have been the
static slot, so their original odd \(d_i\ne0\) was kept
and their matching integers cannot both vanish.
For artificial \(u\mid R\), count the actual \(R\)
multiples at \(1/u\) density; optional \(j\)'s still
cancel their \(u^{-e}\). The shared class leaves a
single frequency per other window and arbitrary \(t\).
Any zero \(Z\) still cuts at least one layer via \(U=0\)
or \(t=0\) and no pure exact-zero with \(RZ\ne0\) is
possible there. These are all exactly the two projected
short-window budgets; no activity tuple changes their
widths or introduces another recovering prime.

## 3. Actual and inserted zero lifts

Unlike a block with nonprincipal activity in every cluster,
a selected principal-heavy atom need not vanish at \(V=0\).
So treat actual zero coordinates separately, and use exact
finite inclusion-exclusion of inserted lift zeros for the
nonzero computation. The same estimate below can be used
in both places. No credit is taken for \(1/B_i\) at a
zero coordinate, and its independent static slot is kept
to pay one prime.

At own zero every pure phase has become 1. First restore
the full class \(H_i\equiv-U\) or \(t\) of the actual
\(n\)-completion with its uniform Schwartz tail, then
collapse even \(d_{i+1}\) (all even gates are independent
of it, or the pure phase is now 1). Before an odd
saving the raw cap factor \(M_{i+1}/S\) times three
right choices gives \(S^2H\). If no retained odd \(Z\)
gate appears, collapse the full odd \(d_i\) also,
saving \(M_i/S\). If at least one retained nonzero odd
\(Z\) gate appears, recover that gate's prime from the
fixed nonzero \(H_i\) or \(H_i+u d_i\), saving \(1/S\);
it is a **different** prime from the independent static
one paid before this saving. In this raw bound an extra static
\(Z\) prime was originally counted freely; if used here to
save a factor it is not also paid separately. If all its retained \(Z\)
gates are exact zero, there can be only one within the
nonzero \(d_i\) domain and its fixed \(h_i\) saves \(L_-/S\).
These are alternative payments, not multiplied together
on the same raw zero, and give \(SH^2\) uniformly.

If just one lift is zero, its partner lies in the exact
zero \(u B_i\) class. All \(u\) phases are 1 on that
progression, including the new \(j_2\) phase; its odd/even
pure completion keeps the full true frequency window and
does not use a shared class to save. The nonzero partner
has raw bound \(\eta_i S^2 H/u\) times its possibly wide
\(O(A^\epsilon(1+u/L_{\rm even}))\), at most \(S^2H^2/H_0\),
and pure exact-zero swaps or fixed-\(h\) costs as above.
An odd \(Z=0\) is confined to its genuine \(U=0\) or
\(t=0\) layer. Optional \(j\)'s cost \(u^e\) which cancels
\(u^{-e}\). Single zero has relative budget
\(N/(S H_0)(1+H^2/N)\), and double zero with two
\(SH^2\) raw bounds, no progression savings, is \(N/S^2\).
These are smaller than required. Uniform tails preserve
the strict .000580 margin from \(2h-z\le .015420\).

This independent-static family leaves all-dynamic \(a_i=3\)
and clusters lacking any independent static outside its
scope. In particular the case \(a_i=2\) with its sole static
\(Z\)-dependent cannot be inferred: its recovery is not
fixed before the shared mode determines \(T\).

[Exact checker](check_first_box_physical_schatten_full_u_independent_static_x.py) checks atomic layouts and scale corners.
