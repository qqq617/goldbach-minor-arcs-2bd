# Exact sole-even pure annihilation in the additive-u trace

Use the unamplified full-grid \(\widetilde\Pi_u\) comparison
of [full-u four active](2026-12-16-first-box-physical-schatten-full-u-projected-four-active-x.md),
before tracing or counting any of its four signed Fourier pieces
individually. In a designated cluster choose the pure additive
**even** \(q_{i+1}\) atom and both odd vertical gates, with
neither vertical intersection carrying an \(H_i\)-dependent
constraint. Extra true \(R\)-gates in these intersections are
allowed. In the other cluster allow any atom whose read and
arch do not depend on \(H_i\) of the designated cluster.
This selected all-n atomic contribution vanishes at arbitrary
Schwartz accuracy on the genuine short arch. It is not a claim
for fully active even Kummer factors before separating atoms,
for odd vertical gates with retained \(Z=H_i\) or \(H_i+u d_i\),
or for the original unit projection termwise.

Put the designated cluster first by swapping the clusters
before opening the additive masks. This only exchanges their
two \(u\) endpoints and mask names, and is the exact reorientation
in the full-u note. Then \(H_1=u h-U\), \(U=t+j_1+j_2\)
and \(T=t+j_2\). The other cluster always has \(H_3\equiv t\);
its read, real cap and right phases have no dependence on
\(j_1\) at fixed \(t,j_2\). The old \(s\)-alignment, the
residual \(e_u(R T w/(D_3D_4))\), the complete omitted-wave
coefficient \(\kappa\) and the chosen \(R=\kappa j\) support
likewise do not depend on \(j_1\). This holds uniformly at
artificial nonunit \(R\); no inverse of returned \(R\) is used.
The \(j_1\) Fourier factor for its one selected rank
subtraction has its original \(-1/u\) coefficient.

Both odd gates now impose \(D_1\mid v\), with their possible
additional \(R\) gates but no \(H_1\) coefficient. The only
remaining local pure phase in this cluster belongs to the
even slot, \(e_{q_2}(R v d_2\overline{D_1p_2})\), independent
of \(h\) or \(U\). Its real integral is, exactly,
\[
             {1\over D_1}\int
   W_{d_1}(z)\overline{W_{d_2}((D_2 z-Rv)/D_1)}\,
                         e(-h z/D_1+U z/(uD_1))\,dz .
\]
The real hats and full nonzero angle masks are retained;
no high-pass angle collapse is needed. Sum **all** integer
\(h\) before absolute values or a selected Fourier window.
Poisson/Fourier inversion samples \(z=D_1 k\) with coefficient
1, since its Jacobian \(D_1\) cancels the displayed factor.
There is no local \(h\) twist to shift that lattice:
in particular this cannot be inferred for an odd vertical
\(Z\)-intersection even if its other gate is \(D_1\mid v\).

The actual common smooth \(n_1\) cutoff (independent of angles
and \(j\)'s) has support \(|z|\ll S H A^\epsilon\ll D_1\).
Only \(z=0\) remains. If working without the compact cutoff,
all terms \(k\ne0\) are arbitrary Schwartz tails and the
same conclusion holds at that accuracy. At \(z=0\) the
factor \(e(U z/(uD_1))=1\), and no part of this entire
cluster contribution depends on \(j_1\). The neighboring
phase, all omitted-prime choices, alignment and actual
weights stay precisely as above: they are **not** evaluated
at a different \(t\) or at a different \(H_3\).
Consequently the two \(j_1\) subtractions cancel exactly:
for any fixed remaining \(t,j_2\), an unselected \(j_1=0\)
and the selected term \(-u^{-1}\sum_{j_1\bmod u}\) multiply
the identical coefficient. This proves the assertion for
either cluster after its exact initial relabeling. It also
applies to an \(H_1\)-independent cluster with no pure factor
at all if that atom has no other \(h\)-dependent gate.

[Exact checker](check_first_box_physical_schatten_full_u_sole_even_annihilation_x.py).
