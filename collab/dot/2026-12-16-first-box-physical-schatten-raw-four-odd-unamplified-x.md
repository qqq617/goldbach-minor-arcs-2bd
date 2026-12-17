# Unamplified all-n four-odd Kummer block, including long \(t\)

Use the unamplified raw four-delta grid: true prime \(u\asymp N\),
integer \(R\asymp S\) under the same positive smooth broadening as
[shared zero mode](2026-12-16-first-box-physical-schatten-raw-shared-zero-mode.md).
Take eight distinct right primes, four nonzero integer lifts \(d_i\),
and \(v,w\ne0\) (the two \(R\) lift integers). In the **all-n summand**
defined below, both even \(q_2,q_4\) select their principal-light
pieces and all four odd \(p_1,q_1,p_3,q_3\) their full nonprincipal
Kummer factors. Then the selected complete four-odd block is
\[
                  \ll A^\epsilon (1+H^2/N)\mathcal V_4,
               \qquad \mathcal V_4=N^2S^7H^4 .
\]
There is **no \(t\)-cutoff**, no \(R=m r\) thickening, and no
equivalence between this signed subseries and one in the older
amplified expansions. The exact four-odd block below belongs to
a decomposition with additional all-n terms, original numerator
corrections and (if one chooses the projected comparison) separate
rank-one kernels. It does not estimate those other terms.

## 1. Exact original-numerator inclusion-exclusion and its scope

On the true coprime raw sum \(R\) is a unit at \(u\) and all right
primes. Insert a common smooth \(|n_i|\ll SH A^\epsilon\ll D_i\)
cutoff independent of \(d_i\), at arbitrary Schwartz accuracy.
Write
\[
 D_2n_1-D_1n_2=Rv,\qquad D_4n_3-D_3n_4=Rw .
\]
If all \(n_i\ne0\), then both \(v,w\ne0\): a zero cluster lift
would force its two numerators to be multiples of their respective
coprime denominators, hence zero. The converse is **not** assumed
on this unamplified range. On the two nonzero lift domains perform
the exact finite inclusion-exclusion
\(\prod_{j=1}^4(1-\mathbf1_{n_j=0})\) **before** any \(n\)-Poisson.
The unrestricted term in this inclusion-exclusion is what
“all-n” denotes; the other terms are separate.

A marked cluster can have only one original zero: if \(n_1=0\)
then \(n_2=Rk,\ v=-D_1 k\), with \(0<|k|\ll H A^\epsilon\);
if \(n_2=0\) then \(n_1=Rk,\ v=D_2 k\). These identities use
true coprimality, and only the resulting parametrized polynomial
phases are extended by \(R\)-inclusion-exclusion. In a marked
cluster there is no \(n\)-Poisson; among its four right primes
only the \(q\) of the unmarked corner has a nonconstant local
read, from \(e_q(\pm R k d\bar p)\). Center waves at the other
three right primes have shift zero. Such a wave has no
nonprincipal part in the complete \(X\)-Kummer decomposition.
Thus a correction with a marked cluster never has two
nonprincipal odd factors in that cluster, and none belongs
to the four-odd block in this **chosen exact decomposition**.
With two marked clusters, their marks can survive only on a
common \(u\) edge, \(\{1,4\}\) or \(\{2,3\}\): otherwise a
\(u\) edge pairs a zero with a nonzero \(Rk\), forcing \(u\mid k\),
impossible on the true unit short range. In the two surviving
layouts the nonzeros obey their exact remaining \(u\) congruence
\(k/D_i\equiv k'/D_j\pmod u\).
A correction cannot be resurrected by an artificial nonunit
\(R\); this true-source restriction was imposed before
copying the fixed formulas to the artificial terms.
The full mixed-character numerator corrections, and other
rank-one and repeated-prime blocks of a total norm, are **not**
bounded here.

## 2. Shared-X return, exact two-progressions, classification

For the all-n term use the complete shared-\(X\) identity of
[all-principal X](2026-12-16-first-box-physical-schatten-raw-all-principal-x.md)
(rather than its zero-frequency subset), with the same actual
Fourier-integral arches. Selecting a set of omitted center
waves with product \(\kappa\), the \(X\)-Poisson coefficient
\(PQ/(Df)=\kappa\) cancels their coefficients, and gives a
returned \(R=\kappa j\asymp S\); multiple omissions outside
this range give zero. Active prime factors are units at the
omission product \(\kappa\). All estimates below keep that
restriction until after the exact transformation, then may
discard it in a positive bound. They never invert an artificial
nonunit \(R\). The old \(s\) sum leaves \(u\) times
\(v/(D_1D_2)+w/(D_3D_4)=0\bmod u\).

Because \(q_2,q_4\) are principal lights, their full true
\(d_{2,4}\ne0\) sums equal \(-W_0\), prior to splitting mixed
caps. For the four active odd factors use their exact expansion
into pure additive, scalar, and negative unit exclusion, and
expand each exclusion by finite inclusion-exclusion over its
three \(R,V,Z\) divisibility gates as in
[2+1](2026-12-16-first-box-physical-schatten-raw-three-odd-kummer-x.md).
Write \(B_i\) for the product of odd slots whose chosen heavy
intersection includes \(V=v\) or \(w\), \(f_i\) for the product
of pure slots. Both divide \(D_i\) and are coprime. A slot not
in \(B_i f_i\) is static: scalar, or a heavy \(R\)- or \(Z\)-gate
independent of \(V\). Now \(|V|\ll S^2 H A^\epsilon\), so
\(B_i=D_i\) (two vertical gates) is **not** dropped.
All static gates and additional \(R,Z\) intersections are kept
through the exact completions.

Set \(v=B_1 b\), assign the entire \(u\) phase to this first
cluster on the alignment, and complete \(b\) in the true
\(u\)-class. As in 2+1 with \(K=D_1/f_1\), one gets
\[
 \lambda_v=\nu/(u B_1 f_1),\quad
 e_u\!\left(-w Q_0\overline{D_3D_4}\right),\quad
 Q_0=(K/B_1)D_2\nu+RH_1,\quad
 \ell\mid K D_2\nu+R B_1 Z_\ell\ (\ell\mid f_1),
\]
and prefactor \(1/(uB_1)\). Here \(Z_{p_i}=H_i\),
\(Z_{q_i}=H_i+u d_i\), \(H_1\equiv-t,\ H_3\equiv t\bmod u\).
The \(v\)-Fourier support is
\(|\nu|\ll A^\epsilon u B_1 f_1/(S^2M_2)\).
When \(B_1 f_1\ll S\) only zero contributes, since
\(u/(SM_2)\ll1\) by a fixed power. When \(B_1 f_1=D_1\) it
is the short centered window
\[
                       |\nu|\ll A^\epsilon u/M_2\ll u .
\]
The same bound for \(w\) has \(M_4\). These are **centered at
zero** because the even caps are the genuine \(d=0\) caps:
in the exact Fourier product the even factor is at
\(D_i\lambda_V/R\), without a translated cap. The odd support
then restricts \(H_i\) to \(u S/L_{-,i}\) about a possible
translation by \(-u d_i\). This is independent of the prime
recovery order: the actual product formula gives
\(D_i\rho_{\rm odd}=H_i/u+O(A^\epsilon S/M_{\rm even})\),
and using the larger even cap gives \(L_{\rm even}\) in
place of \(M_{\rm even}\) in this error (both even reads
are centered zero), hence the stated mixed \(L_-\) width.
The caps are smooth, with negligible tails; no sharp truncation
of this translated \(H_i\) window is used to justify a later
full \(d_i\)-sum.

If \(B_3 f_3\ll S\), completing \(w=B_3 c\) imposes
\(u\mid Q_0\) and \(\ell\mid RZ_\ell\) for each pure second
slot, with factor \(1/B_3\), because its smooth width
\(S^2 M_4\gg uB_3f_3\) by a fixed power. If \(B_1 f_1=D_1\),
then \(K/B_1=1\), so this \(u\)-lock selects one \(\nu\) class
independently of the odd recoveries. If both \(B_i f_i=D_i\),
the second completion instead gives
\[
 D_4\xi\equiv D_2\nu+R H_1\pmod u,\qquad
 \ell\mid D_4\xi+R Z_\ell\quad(\ell\mid f_3),\qquad
 |\xi|\ll A^\epsilon u/M_4\ll u .
\]
Indeed the phase in \(c\) has CRT read \(-Q_0\bar D_4\) at
\(u\) and \(RZ_\ell\bar D_4\) at each pure \(\ell\). This
also holds when \(f_i=1, B_i=D_i\), since no odd pure lock
is then imposed and \(1/B_i\) still pays both vertical
choices. In a VV cluster the exact substitution is \(V=D_i b\)
with no pure right factor. The density \(1/D_i\) is the full
progression coefficient from that substitution, independently of
whether the other cluster is PP, PV or VV. It is applied to the
nonzero bulk through exact insertion/removal, never credited to the
raw inserted zero. The bounded dyadic hats and all two-progressions
amplitudes are those in 2+1 and [PV/PV](2026-12-16-first-box-physical-schatten-raw-four-odd-pvpv-x.md)
with \(M=1\), not with \(M/H\) treated as greater than 1.

## 3. Nonsaturated and saturated counts at their actual widths

If one cluster is nonsaturated \(B_i f_i\ll S\), orient it
second by exchanging clusters and replacing \(t\) with \(-t\).
The second completion is narrow. The \(1/B_i\)'s pay the
vertical choices. A static slot is paid by its scalar or its nonzero
\(R,Z\) divisor; each remaining pure slot recovered from
its matching integer. At a nonzero \(RZ\) exact-zero lock,
recover the matching \(p_{i+1}\mid RZ\) before selecting
the frequency and exchange it for that one pure slot.
At \(Z=0\), \(t=0\) and one \(h_i,d_i\) relation is fixed,
with loss \(\le H\) per cluster. The two possible \(Z\)'s
differ by \(u d_i\ne0\).
The class of \(\nu\) leaves **at most one** frequency, not
\(O(1/M_2)\), in the saturated first cluster; a nonsaturated
first cluster has only \(\nu=0\).
Thus the first cluster costs \(S^2 H^2/u\), the second
\(S^2H^2\), after the ordinary prime recoveries and before the
possible \(t=0\) penalty. Multiplying \(N^2,u,S^3\)
for \(u,t\), the old \(s\) factor and the \(R^2\)-weighted
\(R\) sum gives the asserted budget. At most two \(H\)
losses happen only on the same \(t=0\) layer, costing \(H^2/N\).

If both clusters are saturated, put \(C_1=D_2,\ C_3=D_4\).
There are no static slots. Fix the two even denominators first
(including their light slots), with one free even \(p\) per
cluster, unless swapped below. The leading factor **before**
counting \(t,\nu,\xi\), after ordinary prime recoveries, is
\[
 {M_2\over S}{M_4\over S}\,S^2
       {S^2 L_{+,1}\over u}\, S^2 L_{+,3}
          \ \ll\ {M_2M_4 S^4 H^2\over u}.
\]
It contains the two \(H_i,d_i\) window counts, for any given
\(t,\nu,\xi\). After fixing \(d_i\) their centered \(h_i\)
windows are uniformly \(O(A^\epsilon S/L_{-,i})\) as above.
All pure nonzero matching numbers depend only on these
already fixed variables, so recover their prime divisors
after selecting \(H_i,d_i\). Additional vertical \(Z,R\)
masks may be bounded by 1 in this main count.

**Generic, \(u\nmid R\).** The crucial use of the actual short
dual ranges is to select **both** frequencies first:
\[
                     D_4\xi-D_2\nu+Rt\equiv0\pmod u
\]
selects a unique \(t\), independent of every odd prime.
There are \(O(A^\epsilon u^2/(M_2M_4))\) choices of the
triple, not \(O(N u/\max(M_2,M_4))\). Multiply the displayed
factor and the outside \(N,u,S^3\) (there is no other \(t\)
factor): relative bound \(N/H^2\).

**Exact-zero matching integers.** At most one per cluster
because two such locks differ by \(Ru d_i\ne0\). If there is
a first-cluster zero then \(D_2\nu+R H_1\equiv0\bmod u\);
the linked class forces \(\xi=0\), by the genuine short
window. In the mirror case it forces \(\nu=0\).
If the zero has \(RZ_\ell\ne0\), count \(t\) first,
then choose \(H_i,d_i\) and swap the matching even
\(p_{i+1}\mid RZ_\ell\), letting that pure odd prime be free.
The zero equation determines the remaining frequency **exactly**,
not only modulo \(u\). Count \(O(N)\) instead of the preceding
\(u^2/(M_2M_4)\) and keep the original number of free primes,
giving relative \(O(M_2 M_4/H^2)\le O(1)\).
This handles either cluster, and does not determine \(t\)
through a prime whose recovery itself depends on \(t\).
If a zero has \(Z_\ell=0\), it sets \(t=0\) and both
frequencies zero, at a loss \(\le H\) for one fixed \(h_i\).
If there are zeros in both clusters, one zero first pins
the other frequency, so the other zero has \(Z_\ell=0\);
then \(t=0\) and both are zero. At most two fixed-\(h_i\)
losses give \(H^2\), and the triple count is 1. Relative
budget at most \(H^2/N\). This includes all simultaneous
zero-lock permutations, and never counts divisors of zero.

**Artificial \(u\mid R\).** The \(R^2\)-weighted sum
saves \(1/u\) by the actual shorter \(R\)-progression.
Do not solve the linked class for \(t\). Instead choose a
frequency, and the other lies in a unique class and has at
most one representative; over arbitrary \(t\) this is
\(O(A^\epsilon N u/\max(M_2,M_4))\) choices. Relative main
bound \(\min(M_2,M_4)/H^2\le1/H\).
A matching integer zero then forces that frequency to be
\(0\bmod u\) and hence zero; an exact-zero with \(Z\ne0\)
cannot occur. Any zero \(Z\) requires \(t=0\) and fixed
\(h_i\), with loss at most \(H^2/N\) on this smaller budget.
This argument applies both to explicitly omitted \(u\)
terms and nonunit returned \(R\) on other omission choices.

## 4. The inserted lift zero pair

Use exact finite inclusion-exclusion for the artificially
inserted lift zeros in the progressions, **after** the
original \(n\)-inclusion-exclusion of §1. A zero lift is not
a single-zero numerator. In the all-n Kummer product every
active slot has exact reconstructed value zero at its own
\(V=0\); individual expanded terms need not, so we bound
each inserted zero as follows. At own zero do not credit
\(1/B_i\), and do not use a nonzero divisor bound on \(V\).

In the saturated case (PP, PV or VV), the raw pair bound at
own zero is \(S^2H\) before using the following saving.
Pure phases become 1. If there are no retained vertical
\(Z\) gates, the entire odd \(d_i\ne0\) sum is now
\(-W_0\), giving \(M_i/S\). First restore the full
\(H_i\equiv\pm t\) grid from the actual Schwartz tail;
there is no restriction to a moving translated window
inside this high-pass identity. If there is a retained
nonzero \(Z\)-gate, recover that vertical prime from \(Z\),
saving \(1/S\) in this raw bound; if there is only a retained
\(Z=0\) use the fixed \(h_i\) saving \(L_-/S\).
Thus \(SH^2\) is valid at its own zero in **all** saturated
modes, including two verticals and their true intersections.
If only the first lift is zero, the other sum is on the zero
\(uB_i\) class, with no \(u\) oscillation there. Complete its
full pure part and count the entire short range \(u/M_{\rm even}\).
Its pair bound is \(S^2H\) normally; on an exact zero \(Z\)
the frequency is pinned to zero, and the possible left
overcharge is at most \(H^2/N\) relative even without using
the missing \(t\) layer (one \(H\) and frequency gain \(M_{\rm
even}/u\)). Exact zero with nonzero \(RZ\) just swaps the
matching even prime. By symmetry the other single-zero
case is the same. Relative total is \(\ll N/(S H)\)
times \(1+H^2/N\), before any further improvements.
Double zero uses the two raw \(SH^2\) bounds and no
progression savings, relative \(N/S^2\).

For a nonsaturated other cluster the earlier 2+1/nonsaturated
zero treatment applies with \(M=1\): a static gate must
be retained at the nonsaturated cluster's own zero to keep
its raw \(SH\) bound (possible fixed-\(h_i\) loss only at
\(t=0\)); its counterpart may simply use \(S^2H\)
at own zero. The nonzero narrow completion on the zero
\(uB_i\) class retains the usual \(1/u\). If the narrow
cluster is itself zero, the first completion has at most \(u\)
times as many frequencies after losing the linked class.
Replacing the narrow pair factor \(S^2H^2\) by \(SH\)
more than pays this loss. Both-zero and artificial nonunit
terms are smaller as well. These are bounds on the separate
inserted-zero estimates, not statements about fixed original
\(n\)'s in a mask depending on \(H_i\).

The worst exponent is \(2h-z\le .015420\), with a strict
.000580 margin. All cap losses and Schwartz tails can be
chosen within this margin. The accompanying checker tests
the linked class, recovery exceptional cases, same-edge
numerator zero support and the scale inequalities.

[Exact checker](check_first_box_physical_schatten_raw_four_odd_unamplified_x.py) verifies the progression, short linked classes and original zero support.
