# Exact vertical cancellation of one isolated active even slot

In the amplified positive raw-grid comparison of
[Full 2+1 odd](2026-12-16-first-box-physical-schatten-raw-three-odd-kummer-x.md),
work with the four-delta, eight-distinct, four-nonzero-lift,
four-nonzero-source-numerator term. For example, take even
\(q_2=\ell\) active and take the two odd right slots in its own
cluster to be principal, with their coefficient pieces
independent of \(v\): these may be principal light pieces or the
piece \(1_{p\mid Z_p}\) in the exact expansion
\[
  1_{p\mid vZ_p}
   =1_{p\mid Z_p}+1_{p\mid v}-1_{p\mid Z_p}1_{p\mid v}.
\]
The last two pieces of this expansion are **not** part of this
claim. The other cluster may have any of its three local factors
active or principal (even active too), because its lift \(w\)
is held fixed throughout the following completion. The full
Kummer contribution of the isolated even slot, not just its pure
additive part, is negligible to arbitrary power in this amplified
block. The mirror case follows by exchanging the clusters.
This is not a termwise comparison to original projected D8 or a
claim about repeated patterns in the enlarged norm.

## Exact gates before extending the progression

Use the same shared-\(X\) completion and finite tag sum, including
the \(PQ/(D f)=\kappa\) which cancels the omission coefficient.
For every omission choice the active prime \(\ell\) is outside
\(\kappa\), because omissions occur only among principal/outer
waves. Return to \(R=\kappa j\) with \(R\asymp MS\), so \(R\)
and \(j\) are simultaneously units or nonunits modulo \(\ell\).
The same \(\ell\)-unit \(c\), depending on the right labels,
gives the full local Gaussian reconstruction
\[
 G_\ell(v)
   =1_{\ell\nmid R d_2 v}
       \left(e_\ell(c R d_2 v)+{1\over \ell-1}\right).
\]
No inverse of \(R,d_2,v\) was taken here. The scalar \(c\) is made
from the other distinct right primes (at the even slot the
\(u d_2\) read cancels the local \(u\) factor). In particular:
* if \(\ell\mid R d_2\), this is identically zero, including all
  artificial nonunit \(R\) terms and all \(d_2\) divisible by \(\ell\);
* otherwise it vanishes at \(v=0\) and has exact mean zero over
  a full \(\ell\) period: the exponential sum is \(-1\) on the
  nonzero residues and the scalar sum is \(+1\).

On the true coprime source, first restrict the \(n_i\) to
\(|n_i|\ll SH A^\epsilon\) at arbitrary Schwartz accuracy. As
before \(R\gg SH A^\epsilon\), and then both original numerators
in a cluster are nonzero iff its own lift is nonzero.
The proof is valid for the entire source with this substitution,
extending it through the same exact inclusion-exclusion even in
artificial nonunit terms. For fixed \(w\ne0\), opening or
completing the \(v\) progression involves **only** the first
cluster's source exclusion \(v=0\). If that point lies in the
progression it has \(G_\ell(0)=0\), regardless of the other
cluster's original numerators; otherwise it is not inserted.
No requirement on those other numerators is relaxed. The
negligible tails may equivalently be removed before the analytic
completion without retaining a sharp \(v\) window.
The cuts \(d_2\ne0\) and the precise even slot arch stay as they
are: no full \(d_2\) sum and no assumed absence of a \(d_2\)
oscillation are used.

## Completion with the actual mixed even cap

Fix all parameters except \(v\), including \(R,H_i,d_i,w\).
The constraint from the \(s\) sum is exactly one \(u\)-class
of \(v\) by the left alignment. Any \(u\) phase depending on
\(v\) is constant on this class. Under the above gates there
is no other \(v\)-dependent local right factor. Expand \(G_\ell\)
in additive modes modulo \(\ell\); its zero coefficient is
exactly zero and the remaining coefficients have at most
polynomial total mass (even \(O(1)\) follows from the explicit
formula). Since \((u,\ell)=1\), Poisson over the \(u\)-progression
in a nonzero mode has real frequencies \(\lambda\) with
\(|\lambda|\ge 1/(u\ell)\).

For completeness, use the actual shifted even cap rather than
an arbitrary smooth majorant. The first-cluster arch is
\[
 I(R,v)={1\over D_1}\int_{\mathbb R}
 W_{d_1}(z)\overline{W_{d_2}((D_2 z-Rv)/D_1)}
 e(-H_1 z/(uD_1))\,dz .
\]
Writing \(\widehat W(s)=\int W(z)e(-sz)\,dz\), the \(v\)-Fourier
transform with \(e(-\lambda v)\) factors exactly as
\[
 {1\over R}\,
 \widehat W_{d_1}\!\left({H_1\over uD_1}+{D_2\lambda\over R}\right)
 \overline{\widehat W_{d_2}\!\left({D_1\lambda\over R}\right)} .
\]
The even coefficient \(\widehat W_{d_2}(\rho)\) contains the
unshifted Schwartz \(p_2\)-cap at \(L_{p_2}q_2\rho\) (sign does
not matter), times the other \(q_2\)-cap with its **actual**
\(d_2\) translation. This follows by taking the Fourier transform
of the two-cap product in the free coordinate
\(a=h_{p_2}/(c q_2)\) at \(a\) and \(a-d_2/D_2\).
The shifted factor is uniformly bounded; hence the unshifted one
gives arbitrary power decay when \(S M_2|\rho|\) is large, for
every \(d_2\). If retaining the smooth \(n_2\) cutoff, convolution
with its much narrower Schwartz transform preserves this bound.
This argument is valid in **both** mixed orientations,
including when the \(q_2\) cap is larger and the real phase
is visibly modulated in the \(n_2\) chart.

At the smallest surviving nonzero \(|\lambda|\),
\[
 S M_2\,{D_1\over R}\,|\lambda|
      \gg {S^2 M_2\over M\,u\ell}
      \gg A^{.00709}.
\]
Here \(M_2\ge H_0\), \(M=H A^{.00005}\), \(S/N\ge A^{.00984}\).
The higher completion frequencies can be summed with extra
Schwartz decay. Therefore each fixed choice of the other
parameters is arbitrarily small relative to any polynomial
budget. The remaining labels have only polynomial volume with
uniform Schwartz tails; the finitely many tag and principal
pieces do not alter the claim. No \(t=0\) or \(d_2=0\) count
is required for this exact zero-mean mechanism.

The [finite checker](check_first_box_physical_schatten_raw_isolated_even_x.py) covers the exact local mean/unit cases, all
nonzero harmonic progressions and the minimum mixed-scale gap.
