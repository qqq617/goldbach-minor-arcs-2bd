# Z-only odd gate: a sparse true even Gram with its surviving lift diagonal

Work in the unchanged unamplified, full-grid additive \(u\)
comparison with eight distinct right primes and the four
original \(d_i\ne0\) angles. Use the exact
[whole-wave return](2026-12-16-first-box-physical-schatten-full-u-true-return-one-reduced.md)
**before** splitting its local atoms, so \(c=uR\), \((R,u)=1\),
and every right prime is a genuine unit at \(c\).
In one cluster select one odd **Z-only** gate
(\(p\mid H_i\) or \(q\mid H_i+u d_i\)) with **no**
divisibility condition on the lift \(V\) in that atom,
and let the other odd factor and even factor be pure additives.
This is the \(1_{\ell\mid Z}\) term of the exact
\(1_{\ell\mid VZ}=1_{\ell\mid V}+1_{\ell\mid Z}
                 -1_{\ell\mid V}1_{\ell\mid Z}\)
expansion at true unit \(R\). The \(V\cap Z\) atom and
the independent V-only atom are different.
Any sign and bounded local scalar from (3) of true-return
are kept on the associated prime.

With the opposite cluster selecting all three pure additives,
the exact selected block is
\[
       \ll L+\sqrt{L M_{\rm nat}},\qquad
       L=A^\epsilon N^2 S^7 H^4(1+H^2/S)(1+S/N).              \tag{1}
\]
With both clusters of the stated Z-only type, it is
\(\ll L\) independently of \(M_{\rm nat}\).
Here \(M_{\rm nat}\) is the same original-weight positive
one-axis auxiliary fourth sum as in true-return.
This is an actual distinct-eight mixed Gram gain, not an estimate
of fully pure D8 or a transfer from a sector with \(V\cap Z\).

## 1. Exact Z-only reconstruction

Put the Z-only cluster first and write \(D=pq\),
\(D_e=p_e q_e\), even angle \(d_e\) and odd angle \(d\).
Use \(H_1=u h-U\) and maintain both projector rank masks.
First take the odd Z gate at \(q\), the pure odd prime
at \(p\). Open the former by
\[
      \frac1q\sum_{\gamma\bmod q}
         e_q\bigl(\gamma(h+d-U\bar u)\bigr).
\]
The odd pure phase is
\(e_p(R V H_1\overline{u D_e q})\), and the even pure
phase is \(e_{q_e}(R V d_e\overline{p q p_e})\).
Here \(V\) is the actual signed lift integer; unlike
the \(V\cap Z\) chart it has **not** been set equal
to a multiple of \(q\).
Exact \(h\)-Poisson in the usual \(n_1\)-integral samples
\[
 n_1=q a+p\gamma,\qquad
 D_e q a\equiv R V\bmod p,\qquad
 m=\frac{D_e q a-R V}{p}\in\mathbb Z,\qquad
 n_e=\frac{m+D_e\gamma}{q}.
 \tag{2}
\]
The sampling Jacobian \(D\) cancels the old \(1/D\)
exactly. The odd \(d\)-phase is \(e_q(\gamma d)\),
equal to the native \(e_q(n_1 d\bar p)\).
The residual \(U\) phase is the native
\(e_u(U(\gamma/q+a/p))\) by additive reciprocity on both
summands of \(n_1\) (the real factor is \(e(U n_1/(u D))\)).
The even phase is \(e_{q_e}(-m d_e\overline{q p_e})\),
since \(p m=-R V\bmod q_e\).
Now write \(m=q b+D_e\delta\) with \(\delta\bmod q\)
and choose \(\eta=\gamma+\delta\bmod q\) in signed
representatives; the integer carry is absorbed in \(b\)
by multiples of \(D_e\). Thus
\[
  \lambda_1=\gamma/q+a/p,\quad
  \lambda_e=\eta/q+b/D_e,\quad
  n_e=b+D_e\eta/q,\quad
  \lambda_1-\lambda_e=RV/(D D_e).
 \tag{3}
\]
The even phase reads **integer \(b\)** as
\(e_{q_e}(-b d_e\overline{p_e})\), unchanged by the carry.
In particular its real cap remains at the generally
noninteger argument \(b+D_e\eta/q\), not at a rounded digit.

If the Z gate is at \(p\) instead, open
\(p^{-1}\sum_\gamma e_p(\gamma(h-U\bar u))\);
the remaining odd pure is at \(q\) with read \(H_1+u d\).
Then \(n_1=p a+q\gamma\), \(m=(D_e p a-R V)/q\),
\(n_e=(m+D_e\gamma)/p\).
The same \(m=p b+D_e\delta\) split gives (3) with
the shared prime \(p\) in place of \(q\) and the
other odd denominator interchanged. The native odd
\(d\)-phase now comes from the pure \(q\) phase:
\(e_q(a d)=e_q(n_1 d\bar p)\), even phase still reads \(b\).
This proves the alternate placement directly, not by
changing only one local phase. At cluster 3 the same
completions use \(H_3=u h+t\) and the prescribed
conjugations; the old \(u\)-phase \(T\) is unaltered.

Since the four denominator slots are coprime to \(R\),
the equality modulo \(R\) of the displayed fractions
is exactly the requirement that \(V\) reconstructed
from (3) be integral. The old \(u\) alignment and
\(t,j_1,j_2\) phase are identical to the true-return
two-edge formula because the two cluster differences
are still exactly \(R\) times their lifts divided by
the original denominator products. Since \(R\) is a
unit at \(u\), combining the rank masks gives the
same two actual left projectors, not an extra projector
on a shifted cap. The genuine nonzero \(V\) is imposed
by subtracting the exact equality branch described in
§3 below. No cap or phase is completed with that branch
silently missing.

Fix the shared prime, called \(q\) below, and a common
eight-color assignment. In the upper Gram **with**
\(V=0\) inserted, the two labels \(\gamma,\eta\bmod q\)
are now independent (given them and \(a,b\), (3) and
the right match decide \(V\)). The \(\gamma\)-sum on the
odd corner is its genuine full \(d\ne0\) matrix
\(A_q\) with fixed q and its other singleton color
summed. The normalized \(\eta\)-sum on the even corner
is \(B_q\), the following physical sparse modification.
At fixed q both include the native full left projection.
The one-cluster left Gram is therefore
\[
                    Q=\sum_q A_q B_q^*                 \tag{4}
\]
(or its transposed/conjugate orientation), with the
bounded gate weight on its q slot. This is a native
signed pairing of two actual shared-prime matrices.

## 2. Bq has a genuine q band, not a fake frequency cap

At fixed \(\theta=\eta/q\), the even shifted real cap
\(W_{d_e}(b+D_e\theta)\) has the usual physical Poisson
representatives \(p_e h_{p_e}\equiv q_e h_{q_e}\equiv X
\bmod c\), with the original \(d_e\) partition.
For the un-conjugated corner its only additional
representative factor is \(e(-\theta p_e h_{p_e}/c)\),
by Fourier translation in its real free coordinate
\(\alpha=h_{p_e}/(c q_e)\); see the
[even-pure physical calculation](2026-12-16-first-box-physical-schatten-full-u-even-pure-z-hybrid-x.md).
The shared frequency \(\eta/q\) multiplies by
\(e_c(X\eta\bar q)\). Writing \(p_e h_{p_e}=X+c k\),
reciprocity gives the exact total factor
\[
 e_c(X\eta\bar q)e(-\eta p_e h_{p_e}/(cq))
     =e_q(-\eta(X\bar c+k)).
\]
Thus the normalized complete \(\eta\)-average imposes
**exactly** \(q\mid p_e h_{p_e}\) on the actual
representatives, for full \(d\ne0\) and its genuine
same-lift subtraction. The conjugated corner has
the conjugate calculation and the same selector.
No hard angle window has been moved through this
average.

At physical \(X=0\) the actual nonzero-\(d\) corner
is negligible before and after this averaging,
because both actual short representatives are zero.
Work off zero in each of its full-angle and B0
pieces; \(X=0\) is never bounded by a divisor of zero.
The full-angle product here is the p_e single-table
with the representative condition \(q\mid h_{p_e}\),
times the unchanged actual one-color \(T_{q_e}\).
At the actual p_e cap length \(J\), the short
\(k\)'s have scale \(S/J\); \(q\mid X+c k\)
puts k into one q class, and the nonzero integer
\(X+c k\) determines only divisor-level many
\((p_e,h_{p_e})\). Thus the summed p_e factor is
bounded by
\[
            A^\epsilon J(1+J\|\theta_q(X)\|)^{-B},
          \qquad \theta_q(X)=X\bar q/c\bmod1 .
 \tag{5}
\]
Indeed \(\theta_q(X)=(X+c k)/(cq)\bmod1\)
at every contributing k, and the true p_e Poisson
representative has Schwartz scale \(c/J\).
With the two even caps at \(J_1,J_2\), the actual
same-lift term has additional
\(p_e q_e n=X+c k\ne0\) and \(q\mid n\), so the
same argument recovers both prime factors from k.
It gives a band at \(J=\max(J_1,J_2)\) of
amplitude \(\ll A^\epsilon J_1J_2\le A^\epsilon J H\).
This is a separate band times a constant H, not
factoring out the ordinary \(T_{q_e}\) from B0.
Any short range used to see a single k class is
extended by the same dyadic Schwartz tails;
the resulting fixed powers of dyadic width are
summable.

The odd matrix \(A_q\) has its ordinary native
q-band times its other true singleton cap, or its
native B0 q-band with the same H surrogate,
and scalar ordinary q-digit pieces when a real
cap is split. These are exactly the allowed
ingredients of the
[two disjoint edge bound](2026-12-16-first-box-physical-schatten-full-u-repeated-two-edges.md),
off zero before projection. The Bq ingredients (5)
include the true actual cap amplitude \(J\), hence
cancel their own angular width, not a uniform
\(H\) at the \(H_0\)-scale.

Consequently for \(q\ne q'\) the squared Frobenius
expansion of (4) has summed bound
\(\ll A^\epsilon(1+S/N)\mathcal V_4\):
its four vertices are \(A_q,B_q,B_{q'},A_{q'}\),
with two disjoint equal-color edges. The
positive anchored geometric proof of the cited
bound applies to these envelopes verbatim, even
if the two singleton numerical caps happen to be
the same across the squared expression: after
AM-GM only a single cap fourth moment occurs.
All right and left projection connections remain
as there. The distinct q and q' condition can be
retained in the lattice averaging; unit coprime
restrictions can only narrow these positive counts.

If \(q=q'\) all active windows have the same prime.
After fixing an off-zero anchor and expanding the
two left \(I-J_u\) connections, a disconnected
forest pays each width separately; even bounding
all widths by \(1/H_0\) and amplitudes by \(H\)
gives a conditional count
\(\ll A^\epsilon C S(H/H_0)^4\).
For the only intact path, the two free variables
can each be counted from one anchored endpoint at
width \(1/H_0\); the third constraint may be dropped.
If the anchor is active use its \(S/H_0\) prime
lock; otherwise it has no amplitude and use \(S\).
Thus conditional count
\(\ll A^\epsilon C S H(H/H_0)^3\), with harmless
dyadic factors in either case. Multiplying the same
single-cap off-zero fourth energy
\(A^\epsilon(1+S/N)C^2(SH)^2\) yields relative
\((1+S/N)(N/(SH))(H/H_0)^3\) or smaller.
Hence (4) has \(\sum\|Q\|_F^2\ll L\) with the
native smooth positive level weights.

## 3. The actual V=0 correction and pairing

In (3) \(V=0\) means exact rational equality, not
physical origin. Reducing its cross numerator
modulo \(p,D_e\) gives \(a=0\bmod p,\ b=0\bmod D_e\).
The two rational real caps have \(|\lambda_i|\ll
H/S\) at negligible Schwartz tail accuracy, and
\(\gamma/q,\eta/q\) are signed half-period reps.
Therefore \(a=b=0\) and \(\gamma=\eta\).
Now \(\lambda=\gamma/q\) can be nonzero modulo \(u\)
and survive projection. On the odd table at \(a=0\)
its full-angle coefficient is zero, by its own original
zero p digit, \(\Phi_p(0)=0\). On the even shifted
table at \(b=0\) the full-angle coefficient forces
both actual ordinary integer digits to be zero
(\(q_e a_e-p_e b_e=0\) and the true short cap bounds,
also after the real shift); the unchanged q_e digit
has \(\Phi_{q_e}(0)=0\). Thus both nonzero-angle
coefficients here consist only of the actual negative
B0 terms, even for \(\gamma\ne0\).
Each is \(O(A^\epsilon H/S)\) before its other prime
sums. After summing the one free odd prime and the two
free even primes, the coefficient bounds are \(H\)
and \(SH\). Include \(1/q\) and the two counting
Fourier factors \(\sqrt c\) to bound the diagonal
Gram entry from \(q,\gamma\) by \(A^\epsilon C H^2\).
Its support has \(|\gamma|\ll H A^\epsilon\) from the
actual n caps. For \(\lambda_u=\gamma/q\bmod u\ne0\)
there are \(O(A^\epsilon HS/u)\) labels: \(\gamma\)
fixes one q class mod \(u\). The zero left row is
annihilated by the combined additive projector.

Thus the actual diagonal matrix \(Q_0\) in the left
Fourier basis has
\[
 \sum_{u,R}\|Q_0\|_F^2\ll
         A^\epsilon C^3 S^2 H^6/N
       = A^\epsilon(H^2/S^2)\mathcal V_4 .
\]
Subtract \(Q_0\) in (4) on the **same** measure.
The inserted rational diagonal was not discarded
by separately cutting the physical origin.
Therefore the actual \(V\ne0\) Gram \(Q-Q_0\)
has total Frobenius-square bound \(O(L)\).
It is independent of which signed additive rank
piece might have been used in an intermediate
Fourier expansion: the norm was taken only after
their exact recombination.

With a pure opposite cluster the other Gram is the
product of two native unmodified colored corners.
Frobenius Cauchy and the original-weight eight-color
argument of true-return give (1) with the unchanged
\(M_{\rm nat}\). With both clusters of this Z-only
type use the two just-proved Gram energies, giving
\(O(L)\). In either case the shared true \(R\) weight,
two true left projections and nonzero lift correction
are all on the same level measure. No artificial
nonunit R estimate or pairwise bound on the fully
pure case has been used.


[Exact lift, selector, and diagonal checker](check-full-u-z-only-sparse-even-gram.py).
