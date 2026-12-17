# Four odd active slots: two saturated pure/vertical clusters

In the same amplified raw grid as
[Full 2+1 odd](2026-12-16-first-box-physical-schatten-raw-three-odd-kummer-x.md), keep
four delta edges, eight distinct right primes, all four \(d_i\ne0\),
all four source numerators nonzero. The four odd slots are active,
the two even \(q_2,q_4\) are principal lights. Expand each Gaussian
factor by its exact pure/scalar/heavy-union formula, with true finite
inclusion-exclusion signs. Here each cluster has **one pure slot and
one vertical slot** (a heavy intersection containing \(\ell\mid v\)
or \(\ell\mid w\)). Additional \(R,Z\) constraints in those
intersections are included, not silently omitted from the expansion.
Then this sum of \(\mathrm{PV/PV}\) terms is bounded by
\[
 \ll A^\epsilon (M/H)^2 {N H^2\over S^2}\,(1+H^2/N)\mathcal V_4,
 \qquad M=H A^{.00005},\quad \mathcal V_4=N^2 S^7 H^4 .
\]
Its worst exponent is .010670 versus the .016 budget. This is
neither a bound on \(\mathrm{PP/PV}\) or \(\mathrm{PP/PP}\) nor on
any original projected term or the repeated amplified terms.

## 1. Exact orientation and the three legitimate vertical types

In each odd corner orient its vertical slot as \(q_i\), so the
pure slot is \(p_i\). This can always be done at an odd corner.
Write \(D_i=p_iq_i\). For fixed numerator \(n\) the full
single-corner coefficient, including its outer normalization, is
the Fourier transform in \(a\) of the product of its two actual
Schwartz caps at \(a\) and \(a-d_i/D_i\), with scaled arguments
\(q_i L_{p_i}a,\ p_i L_{q_i}(a-d_i/D_i)\), respectively. Any
conjugation, original prime weights and cap factors travel with their
slot; the Fourier measure \(L_{p_i}L_{q_i}\,da\) is symmetric.
Under \(p_i\leftrightarrow q_i,\ d_i\mapsto -d_i\) the free
coordinate is \(a'=a-d_i/D_i\). The swapped Fourier coefficient
is the old one times \(e(n d_i/D_i)\). This is precisely the
factor needed by the exact reciprocity law
\[
 e_{q_i}(n d_i\bar p_i)=e_{p_i}(-n d_i\bar q_i)\,e(n d_i/D_i).
\]
Thus the physical corner itself is unchanged, and in its
cluster integral reindex \(H_i'=H_i+u d_i\): the arch modulation
and new cap phase cancel. The old local reads \(H_i,H_i+ud_i\)
swap roles; \(H_i'\equiv H_i\pmod u\), also for the alignment phase.
The integer label \(n\), its fixed smooth cutoff, the \(d_i\ne0\)
condition, the even hats, and all \(D_i\) are preserved.
The sets of actual active and omitted primes stay unchanged:
\(P=p_2p_4,\ Q=uD_1D_3q_2q_4\) do not change, and the active
conductor consists of the same actual four primes. In particular
the common \(PQ/(Df)=\kappa\) and omitted coefficient remain
matched (here \(D\) is the chosen progression modulus in the
shared-\(X\) completion, not a corner denominator). Right colours,
if used, are just permuted with the factors.

Now \(B_i=q_i,\ f_i=p_i,\ Z_{p_i}=H_i\).
There are three ways to bound each vertical intersection,
uniformly by a saving of at least \(H/S\) on its ordinary pair
count. The indicators independent of \(v\) or \(w\) are kept
through the two completions.
1. **No \(Z_{q_i}\) gate.** Its extra \(R\) gate, if present,
   is independent of \(d_i\), as are the pure \(p_i\) phase,
   \(u\) phase and chosen omission. Use the full \(\sum_{d_i\ne0}\)
   before splitting the mixed hats and replace it by \(-W_0(n_i)\)
   in the newly oriented formula. This uses the original
   high-pass identity applied to the swapped \(q_i\) cap
   (not an inference that a modulated zero sum stays zero).
   There is no \(d_i\) mask except nonzero; the \(n_i\) cutoff
   is independent of \(d_i\). This loses no progressions and
   saves \(M_i/S\le H/S\) by removing the \(d_i\) window.
2. **\(Z_{q_i}\ne0\) and \(q_i\mid Z_{q_i}\).** Recover
   \(q_i\) from the fixed nonzero \(H_i+ud_i\) independently
   of the progression. Its \(1/q_i\) density then still gives
   an additional \(O(A^\epsilon/S)\) saving. This uses no
   dependence of \(D_2,D_4\) on that recovered prime.
3. **\(Z_{q_i}=0\).** Necessarily \(t=0\) and
   \(H_i=-u d_i\), so the \(H_i\) grid has one point at fixed
   \(d_i\) instead of its \(S/L_{-,i}\) choices.
   This saves \(L_{-,i}/S\le H/S\), even if one does not use
   the extra reduction of the \(t\) sum for this gate.
   Since \(d_i\ne0\), the pure-slot \(H_i\) is nonzero here.

These treatments apply to the original intersections with their
true signs. One estimates the finitely many complete signed terms
after the indicated exact \(d\), \(v\), \(w\) sums, not by bounding
their individual unsummed Kummer values.

## 2. Two genuinely wide Poisson frequencies

Use the true-source equivalence between nonzero original numerators
and \(v,w\ne0\) as in the 2+1 calculation, followed by the same full
omission expansion. Set \(v=q_1 b,\ w=q_3 c\). Complete in \(b\)
over the \(u\) class given by alignment. The shifted integer frequency
\(\nu\) and prefactor \(1/(u q_1)\) give the exact lock
\(p_1\mid D_2\nu+R H_1\) and residual \(w\) phase
\[
                 e_u(-w Q_0\overline{D_3D_4}),
                 \qquad Q_0=D_2\nu+R H_1 .
\]
The latter and the pure \(p_3\) phase combine, upon \(w=q_3 c\),
into \(e_{u p_3}(c J)\), where
\[
 J=-Q_0\overline{D_4}\pmod u,\qquad
 J=R H_3\overline{D_4}\pmod{p_3}.
\]
Thus the \(c\)-Poisson shifted frequency \(\xi\equiv-J\bmod u p_3\)
with prefactor \(1/q_3\) has the two exact conditions
\[
       D_4 \xi\equiv D_2\nu+R H_1\pmod u,\qquad
       p_3\mid D_4\xi+R H_3.
\]
The first and second Fourier cutoffs are respectively
\(|\nu|\ll A^\epsilon u M/M_2,\ |\xi|\ll A^\epsilon u M/M_4\).
They follow from the genuine even zero caps and scaled derivatives,
unchanged by the optional odd zero-cap replacement. In particular,
**do not** assert only zero survives in either wide Poisson.
For fixed \(D_2,D_4\), choose \(\nu\), then choose \(\xi\) in the
one \(u\) class, a total \(O(A^\epsilon u M^2/(M_2M_4))\).
This congruence is independent of all odd right-prime recoveries.

If \(D_2\nu+RH_1\) and \(D_4\xi+RH_3\) are nonzero, recover the
respective \(p_1,p_3\) from them. If one is zero with \(R H_i\ne0\),
recover \(p_2\mid R H_1\) or \(p_4\mid R H_3\) **before** choosing
either frequency; this exchanges the free even prime for its own
matching pure odd prime. The two exchanges, if present, are on
distinct pairs and do not use the other cluster's already recovered
prime. If \(H_i=0\), then \(t=0\), \(h_i\) is fixed, and at most
\(H\) is lost (this cannot occur in vertical type 3 in that cluster).
At most two such losses cost \(H^2/N\), not \(H^2\), since they
occur in the \(t=0\) layer. The \(t=0\) layer already singled out
by a type 3 gate is not counted twice: its \(H_i\ne0\) in that
cluster, and any other pure loss is still counted in the same
single \(N\)-layer deletion. No divisor estimate at zero is used.

Before the two vertical savings, the pair product is at most
\[
 {M_2\over S}{M_4\over S}\, S^2
    {S^2 L_{+,1}\over M u}\,{S^2 L_{+,3}\over M}
    {A^\epsilon u M^2\over M_2 M_4}
 \ \ll A^\epsilon S^4 H^2 .
\]
Here \(S^2\) is the free even-prime pair (or its appropriate
swaps), \(1/q_i\) already pays the two vertical prime choices
unless they were recovered independently. The prefactors and
counts are otherwise exactly those of the 2+1 note. Including
\(N^3 M^2 S^3\) from \(u,t,s,R\), the two savings \(H^2/S^2\),
and the zero-lock factor proves the stated estimate. In
particular, the \(u\) possible surviving frequencies have
actually been paid by the two odd-corner savings, not dropped.

## 3. Zero-coordinate inclusion-exclusion

Temporarily insert only the two zero cluster integers and remove
by exact finite inclusion-exclusion on the same completed
amplitudes. In the true coprime source both zeros were excluded
before extending artificial omissions. At its own zero a cluster
has the raw odd-pure/vertical pair estimate \(S^2H\) before its
vertical saving: keep its even principal light, drop the pure
phase for the bound, and do not use its \(1/q_i\). Its \(Z\)
constraint, when present, is still retained, hence all three
savings of §1 are valid even here. This gives \(SH^2\)
(bounded by summing the actual \(H_i\) windows, not reconstructing
a zero numerator under an \(H_i\) gate).

If the other variable stays to sum, it lies in the zero \(u q_i\)
class. Complete it with the genuine pure \(p_i\) phase.
The \(u\) phase is 1 on that class; the frequency window is
\(O(A^\epsilon u M/M_{\rm even})\), now with **no** final
shared \(\bmod u\) constraint. Counting the full window and
the \(1/(u q_i)\) prefactor gives \(O(A^\epsilon S^2H)\)
before its vertical saving, using the same divisor lock or
zero-lock swap for the pure prime. Thus after saving it is also
\(O(A^\epsilon SH^2)\), with the possible \(t=0\) loss already
allowed. If both are zero, use the two raw \(SH^2\) estimates
directly. In both cases the total relative budget is at most
\((M/H)^2 NH^2/S^2(1+H^2/N)\), as required. There is no
\(u\)-density or \(B_i\)-density credited to a zero coordinate.
The [exact checker](check_first_box_physical_schatten_raw_four_odd_pvpv_x.py) tests the whole swap phase, omission products,
vertical type budget and the two linked frequencies.
