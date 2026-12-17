# One reduced R-hit corner: a strictly scoped all-dynamic bound

Use the same all-n, unamplified full-grid additive \(u\)
projection and its combined signed masks as
[two reduced](2026-12-16-first-box-physical-schatten-full-u-two-reduced-x.md).
Keep eight distinct right primes and four nonzero lifts.
Select five pure additive local atoms and one vertical
atom, with no H/d-dependent vertical \(Z\) gate. Assume
that the very prime removed by the vertical atom is
**required to divide the returned \(R\)**. This happens
either through a selected Gaussian \(R,V\) intersection,
or through the exact \(\kappa\) omission of this slot
(when it is an eligible omitted principal slot). Then
this selected one-reduced block is
\[
                     \ll A^\epsilon\sqrt{H/N}\,\mathcal V_4,
                     \qquad\mathcal V_4=N^2S^7H^4.
\]
This is not a bound for an ordinary one-reduced atom
without this returned prime factor, or for PPP/PPP.

## Exact return and its true R support

The general odd h resummation of two reduced applies
unchanged with one vertical prime: every cluster has
a pure odd factor, and the actual even pure phases
are exactly restored. The only reduced corner cancels
its vertical prime to leave a short prime-denominator
table; the three others remain the genuine nonzero-angle
tables. All local weights, real hats and the combined
Fourier masks are the same. This uses the complete
\(PQ/(Df)=\kappa\) cancellation and only then the
actual returned \(R=\kappa j\asymp S\).
Retain the required vertical prime \(q_v\mid R\)
on its own slot before factoring a colored trace.
There is no assumption that this gate was present
in the original true coprime source rather than a
selected returned Gaussian correction/omission.

Since \(R\le C S\) on the fixed support and \(q_v\gg S\),
\(u\mid R\) is impossible in this sector, and a different
right prime cannot also divide \(R\). Thus all the
retained denominators are units at \(R,u\), and no
artificial nonunit inverse is needed. In particular if
the chosen \(\kappa\) omits a different prime or omits \(u\)
the support is empty when the explicit \(R,V\) gate
is present. In the omission-only case \(\kappa=q_v\)
by definition. This ensures the **unreduced** three
corner caps in every nonempty case remain fixed
independently of the level, apart from the usual
unit condition; no omission mask filters an unreduced
slot. At each returned level there are \(O(1)\) eligible
values of \(q_v\mid R\). The other right slot of this
corner is a free retained prime, as in two reduced.
The ordinary unit-\(R\) u-projector recombination is exact,
and a zero lift is killed as before by the combined
projector on the two short rational numerators.
Use the same exact common ordered eight-color expectation.

## Mixed operator/Frobenius count

The reduced table coefficients are now \(O(H/S)\)
rather than \(O(H)\), by their actual \(O(1)\) removed
prime choices at each level. Its uniform op bound
is consequently
\[
          \|B_{\rm red}\|_{\rm op}
                       \ll A^\epsilon \sqrt C\,H^2/\sqrt{u S},
                \qquad C=NS .
\]
The row/column degrees and all shift-free true
prime labels are those of two reduced. Use a
Frobenius upper norm also for the operator norm
of one of the three unreduced corners; its
uniform per-level bound is \(A^\epsilon\sqrt{C S^3H}\).
These use the true \(d\ne0\) cancellation at \(X=0\)
before off-zero estimates, with the same physically
signed tables. For the other two unreduced corners
use the aggregate Frobenius squares and Cauchy
over levels, costing \(A^\epsilon(1+S/N)C^2(SH)^2\)
by #585 and the actual same-lift term as in the
two-reduced proof. This is Schatten exponents
\((\infty,\infty,2,2)\) on the four actual (possibly
different) matrices, before color expectation.
Multiplying the two uniform bounds and this
aggregate, and dividing by \(\mathcal V_4\), gives
\[
        A^\epsilon{N\sqrt H\over\sqrt u\,S}(1+S/N)
                   \ll A^\epsilon\sqrt{H/N}.
\]
The exact exponent is at most \(-.0686575\).
No cap with an arbitrary level-dependent unreduced
prime filter was passed into an aggregate moment.

[Exact checker](check_first_box_physical_schatten_full_u_one_reduced_r_hit_x.py) verifies the retained support and exponent corner.
