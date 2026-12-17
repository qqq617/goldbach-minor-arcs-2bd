# Full 2+1 odd Kummer sector in the amplified raw grid

Use the same positive full-grid thickening \(M=H A^{.00005}\) as
[the same-cluster two-odd calculation](2026-12-16-first-box-physical-schatten-raw-two-odd-oscillatory-x.md)
and the complete shared-\(X\) return of
[the opposite-odd calculation](2026-12-16-first-box-physical-schatten-raw-opposite-odd-kummer-x.md).
Take four delta edges, eight distinct right primes, all \(d_i\ne0\), and
all four source numerators nonzero. In cluster 1 both odd slots \(p_1,q_1\)
are active; in cluster 3 exactly one odd slot
\(\ell_3\in\{p_3,q_3\}\) is active. The other **three** principal right
slots are light. The whole signed contribution of this block is
\[
 \ll_\epsilon A^\epsilon (M/H)(1+H^2/N)\mathcal V_4,\qquad
 \mathcal V_4=N^2 S^7 H^4.
\]
Here and below arbitrarily small scale losses are chosen within the
specified .00005 amplification gap. The mirror result is the same.
This is a block of the **enlarged** norm; no comparison between its
signed terms and the original projected D8 is inferred. Repeated
patterns after thickening and the other active-slot arrangements
are not estimated here.

## 1. Gates and simultaneous progressions

Keep the full \(PQ/(Df)=\kappa\) prefactor, cancelled by the omitted
coefficients before returning to \(R=\kappa j\asymp MS\). All estimates
are uniform for each of the finitely many omission choices (at most
one nonempty omission). The progression computations never invert
\(R\), even in artificial r-inclusion-exclusion terms.

On the true coprime source \(|n_i|\ll SH A^\epsilon\ll R\),
one cluster numerator vanishes iff both do, iff its lift variable
\(v\) or \(w\) is zero. The latter equivalence uses the coprime
denominators and \(SH A^\epsilon\ll D_i\). Also
\(|v|,|w|\ll S^2 H A^\epsilon/M\ll S^2\), with \(\epsilon\) chosen
smaller than the thickening exponent. The smooth \(n_i\) cutoff
is independent of \(d_i\), with negligible Schwartz error.
The two even \(q\) slots are light, so first replace each full
\(d_{2,4}\ne0\) sum by the exact high-pass value \(-W_0\), then split
mixed hats. This precedes any absolute values.

At each active slot use its exact Gaussian decomposition into
the pure additive phase, the scalar \(1/(\ell-1)\), and
\(-\ell 1_{\ell\mid R V Z_\ell}/(\ell-1)\), where \(V=v\) or \(w\),
and \(Z_\ell=H_i\) for \(p_i\), \(H_i+u d_i\) for \(q_i\).
Expand the union of the three divisibility gates by finite inclusion-
exclusion, with the actual signs. In cluster \(i\), write \(B_i\) for
the product of those slots whose intersection includes the \(V\) gate,
and \(f_i\) for the product of pure slots. They are disjoint divisors
of \(D_i\). Other gates and light scalars are independent of \(V\).
In a \(V\)-intersection retain its other gates through completion,
then bound them by 1 after the exact frequency calculation.
If \(B_1=D_1\), the genuine \(v\ne0\) term is empty after the above
short smooth cutoff; with tails one can drop it at arbitrary power.
In the second cluster \((B_3,f_3)\) is one of
\((1,1),(\ell_3,1),(1,\ell_3)\).

Assign the entire \(u\) phase to cluster 1 using
\(v/(D_1D_2)+w/(D_3D_4)\equiv0\pmod u\).
Set \(v=B_1 b\), \(K=D_1/f_1\), so \(B_1\mid K\), and choose
\(Z\bmod u f_1\) to be \(H_1\bmod u\), and \(Z_\ell\bmod\ell\)
in the pure slots. The first-cluster phase is exactly
\(e_{u f_1}(R B_1 b Z\overline{K D_2})\), also if \(u\mid R\).
For fixed \(w\) complete \(b\) in the class
\(b_0=-w D_1 D_2\overline{B_1D_3D_4}\bmod u\). Put
\[
 \nu=f_1 a-RB_1 Z\overline{K D_2},\qquad
 Q_0=(K/B_1)D_2\nu+R H_1 .
\]
With a fixed integer inverse modulo \(u f_1\), the residual
phase is precisely \(e_u(a b_0)=e_u(-w Q_0\overline{D_3D_4})\).
The pure right locks are
\[
                   \ell\mid K D_2\nu+R B_1 Z_\ell
                       \qquad(\ell\mid f_1).                    \tag{1}
\]
The \(v\)-Fourier integral has prefactor \(1/(uB_1)\), frequency
\(\nu/(uB_1 f_1)\), amplitude bounded by its original length
\(\ll S^2 L_{+,1}/M\) times the original \(n\)-integral bound.
The even zero cap gives
\(|\nu|\ll A^\epsilon u B_1 f_1 M/(S^2M_2)\).
When \(B_1 f_1\ll S\), keep only \(\nu=0\) by the \(S/N\)
gap (including the \(M/M_2\) mixed-cap loss).

Now set \(w=B_3 c\) and complete \(c\) on the full line. The remaining
phase consists of the displayed \(u\) phase and a pure right phase
only if \(f_3=\ell_3\). Its \(w\)-scale period is respectively
\(u,u\ell_3,u\ell_3\) in the three \((B_3,f_3)\) cases.
The smooth \(w\)-width \(\gg S^2 M_4/M\) exceeds each by
\(A^{.00709}\) even for \(M_4=H_0\). This remains true for the
first Fourier integral as a coefficient of \(w\): it is independent
of \(w\) except for the **displayed** residual phase (the first
residue has already gone into that phase). Only zero frequency
survives, and it requires \(u\mid Q_0\) and, if \(f_3=\ell_3\),
\(\ell_3\mid R Z_3\). Its prefactor is \(1/B_3\) times the
original \(w\)-integral. If \(B_1 f_1=D_1\), \(K/B_1=1\);
the first lock now selects one class of \(\nu\bmod u\)
**independent of both first-cluster odd primes** (given \(D_2\)).
It leaves \(O(A^\epsilon M/M_2)\) choices. If \(B_1 f_1\ll S\),
our \(\nu=0\) argument made no independence assumption.
All nonzero frequencies beyond the described windows are Schwartz
tails; choose a fixed sufficiently high derivative count. Gates
independent of the current progression variable multiply it unchanged.

## 2. Prime recovery and scale count by mode

The \(1/B_i\) factor pays the choices in the \(V\) gates, not an
additional \(V\)-divisor count. A scalar light pays its own prime.
An \(R\) gate recovers it from \(R\ne0\); a \(Z\) gate does the same
if \(Z\ne0\). The second-cluster pure gate has the identical
nonzero divisor recovery via \(\ell_3\mid R Z_3\).
If \(Z=0\), then \(t=0\) and one \(h_i,d_i\) relation is fixed.
The resulting gain/loss comparison is at most \(H\) per cluster:
the two possible \(Z\)'s in one cluster differ by \(ud_i\ne0\).
Here \(H_i\bmod u\) is \(-t\) or \(t\), and the available
\(h_i\) window after fixing \(d_i\) has size \(S/L_{-,i}\);
releasing one unpaid prime costs \(S\), so the ratio is
\(L_{-,i}\le H\). Dropping any surplus intersection conditions after
completion does not create a second unpaid prime.

For the first cluster, if \(B_1f_1\ll S\), the \(\nu=0\)
pure lock, if any, is just \(\ell\mid R Z_\ell\).
If \(B_1f_1=D_1\), (1) reduces to
\(\ell\mid D_2\nu+R Z_\ell\). The \(B_1\) prime, if present,
is already paid independently of the remaining pure lock.
Fix \(D_2,H_1,d_1\), choose \(\nu\) in its class, then recover
each pure prime from the corresponding nonzero integer.
If one of those integers is zero and \(R Z_\ell\ne0\), first
recover the otherwise free \(p_2\mid R Z_\ell\), then choose
\(\nu\) and recover any other pure slot. Let the zero-lock prime
be free instead of \(p_2\). Two pure locks cannot both be zero,
since they differ by \(R u d_1\ne0\). If a zero lock has
\(Z_\ell=0\), then \(\nu=0\) and the fixed \(t=0,h_i,d_i\)
relation handles it as above.
These counts never apply a divisor bound to zero.
The even \(q_i\) always carries its light scalar, and the free
even \(p_i\) supplies one factor \(S\) per cluster unless swapped.

The two corner factors, the \(n\)-integral and the \(H_i,d_i\) windows
combine as
\((M_i M_{i+1}/S^2)(L_{-,i}/S)(S^2/(L_{-,i}M_i))=M_{i+1}/S\).
When the odd cap is larger in its \(q_i\) coordinate, the
\(H_i\)-window is translated by \(-u d_i\); its width
\(uS/L_{-,i}\) is unchanged. Thus for cluster 1, after paying
the named primes, the bound is
\[
 (M_2/S) S\, {S^2 L_{+,1}\over u M}
 \begin{cases}
  1 & (B_1f_1\ll S),\\
  O(A^\epsilon M/M_2) & (B_1 f_1=D_1)
 \end{cases}
 \ \ll A^\epsilon S^2 H/u .
\]
Cluster 3 is bounded by
\((M_4/S) S\, S^2 L_{+,3}/M\le S^2 H^2/M\) in **each** of the
three modes. Counting the two possible zero-lock losses together
costs at most \(H^2/N\), because both require the same \(t=0\)
layer. The outer \(u,t\) cost \(N^2\), the old \(s\) contributes
\(u\), and \(R^2\) times the \(R\) sum and amplification contribute
\(O(M^2 S^3)\). This gives the stated budget with worst exponent
\(.00005+\max\log_A(H^2/N)=.015470\) and .000530 strict slack.

## 3. Exact insertion and removal of \(v,w=0\)

Complete both progressions after inserting their zeros. Remove by
two-variable finite inclusion-exclusion. The original excludes both
zeros by the true coprime equivalence of §1. Apply the corrections to
the same analytic formulas of each omission. In particular, do **not**
reconstruct \(n=0\) by a claimed full \(H_i\)-summation with
\(H_i\)-dependent heavy gates. Instead the absolute pair bound
\(M_{i+1}/S\) of §2 applies at zero. At \(v=0\), simply discard all
active gates, retain the genuine principal light \(q_2\), and sum the
remaining right choices: \(S^3 (M_2/S)\le S^2 H\). At \(w=0\) retain
both principal lights, discard its active gates and obtain
\(S^2(M_4/S)\le SH\). These bounds do not use a \(B_i\) discount
where the \(V\) gates may hold at zero.

* \(v=0\) forces \(u\mid w\). Complete the other cluster over
  the zero \(uB_3\) class; its \(u\)-phase is already 1. The same
  width beats \(uB_3f_3\) and pays \(1/u\), keeping the pure
  right lock when present. Its bound is \(S^2 H^2/(M u)\) up to
  the above zero-lock penalty. With \(S^2 H\) from cluster 1
  this is at most the stated budget.
* \(w=0\) leaves cluster 1 over the zero \(uB_1\) class. Its first
  completion is unchanged but loses the final \(\nu\bmod u\)
  restriction, costing at most \(u\). Replacing the other cluster
  bound by \(SH\) thus multiplies the main bound by at most
  \(NM/(S H)\). This does not pretend a surviving right lock
  for the vanished variable.
* Both zero cost \(N^3 M^2S^3\cdot S^3H^2\), relative
  \((M/H)^2 N/S\le A^{-.00974}\). Here there is no \(1/u\)
  density, no nonzero divisor lock and no progression discount.

The [accompanying finite checker](check_first_box_physical_schatten_raw_three_odd_x.py) validates the exact CRT, progression
and heavy-union computations and the exponent corners. It is not a
claim about the other amplified sectors.
