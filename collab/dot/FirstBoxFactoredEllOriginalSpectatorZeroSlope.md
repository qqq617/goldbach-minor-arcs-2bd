# Exact zero modular slope in the original q-pooled spectator variance

This is the same [q-pooled active variance](FirstBoxFactoredEllOriginalSpectatorQPool.md), with the original q scalar, real cap and centered digit weights. It pays a distinct actual sector: **same genuine w and both left modular arguments zero**. For different active products it works at every \(W=N/g\ge A^{.0621}\), in particular on the entire genuine small-g residue of the sampled physical comparison. There is no common-q-divisor condition, and it is not an estimate of a general equal nonzero slope or any unequal-slope covariance.

## 1. Different active products: recover w before spectator P,s

Use the exact labels \(s\in U_{P_s}\), \(t\in U_{R_s}\), \(t'\in U_{R_s'}\) on live terms, and
\[
 \ell=R_s s+P_s t,\quad \ell'=R_s's+P_s t',
 \qquad h=\ell/q\ne0,\quad h'=\ell'/q'\ne0 .
\]
The q witnesses are actual, \((q,A P_s R_s)=1\), \((q',A P_sR_s')=1\), and those divisions are integer divisions; they are not w-inverses. The w-unit scalars \(A',b,e,P_s,R_s,R_s'\) show that the two original arguments are zero exactly when \(w\mid h\) and \(w\mid h'\).

If \(R_s\ne R_s'\), \(\Delta_t=tR_s'-t'R_s\ne0\) by the exact different reduced denominators of \(t/R_s\) and \(t'/R_s'\). The primitive t labels hold even on the non-spike part of a centered local coefficient, since its zero orbit was removed exactly. The zero conditions imply \(w\mid\ell,\ell'\), hence \(w\mid P_s\Delta_t\); true spectator primes exceed w, so \(w\mid\Delta_t\). Thus for fixed \(R_s,R_s',t,t'\), recover the actual w divisor-wise **before** summing \(P_s,s\). From the first congruence get
\[
                  s\equiv \vartheta P_s\pmod w,\qquad \vartheta=-t\overline{R_s}\bmod w .
\]
Here \(\vartheta\) is independent of the spectator product and s. Apply the [two-prime spectator AP estimate, including all spike/harmonic patterns](FirstBoxFactoredEllOriginalSpectatorLargeQGcd.md#2-both-actual-spectator-primes-averaged-on-one-exact-ap) with modulus w. This is legal because \(1<w\asymp W\ll S\) and both actual spectator primes are w-units. It gives \(O_*(S^2 K^2/W)\) in place of \(S^2K^2\). It is a count at the **actual** recovered w, not an average assumed independent of the slope. After \(P_s,s\), recover q,q′ by their respective nonzero \(\ell,\ell'\); both q gates and the modular-zero choice can only lower the remaining positive bound.

At the exact zero arguments the left kernels are \(S_w(n_0,0)=c_w(n_0)\) and \(S_w(n'_0,0)=c_w(n'_0)\). For signed nonzero \(n_0\) in its original \(J_0=J/G\) envelope,
\[
 \sum_{0<|n_0|\asymp J_0}|c_w(n_0)|\ll_*J_0 .
\]
Indeed \(|c_w(n_0)|\le(n_0,w)\), and \(\sum_{d\mid w}d\,\#\{n_0\ne0: |n_0|\ll J_0,\ d\mid n_0\}\ll J_0\tau(w)\); each nonempty interval has \(d\ll J_0\) and the nonzero count \(O(J_0/d)\), with neither origin nor unrestricted +1. Thus the two original left fronts and actual n caps cost \(P^2J_0^2/(e^2 W^2)\), not the corresponding generic Weil product.

At most \(O(S^4)\) ordered active pairs occur even when no prime is shared. Use \(O_*(K^2)\) active \(\ell^1\) in each t variable, from the exact centered products over their actual \(O_*(R_s)\) and \(O_*(R_s')\) apertures. Therefore the absolute variance estimate for this same-w, both-zero sector with \(R_s\ne R_s'\) is
\[
                  \ll_* \frac{P^2 J_0^2 S^6 K^6}{e^2 W^3}.
\]
The q-pooled comparison front \(QSK\), divided by \(C^2(SK)^2\), gives
\[
                   \ll_* \frac{S K^2}{b N^2\sqrt W}.
\]
At \(W\ge A^{.0621}\) the exponent is at most \(3\sigma+2q_*-2-.0621/2\le-.005495\), strictly below \(-.0054\). In the genuine small-shell \(Dg^2<A^{.0055}\), \(g\le A^{.00275}\) so \(W\ge A^{.28720}\), giving at most \(-.118045\). The \(b^{-1}\) tail is summable logarithmically in the unweighted sample comparison and harmless in its original harmonic linear use.

## 2. Same active product at two zero slopes

A separate argument covers \(R_s=R_s'\), including identical true right addresses with \(n_0\ne n'_0\). Once \(P_s,s,R_s,t,t',q,q'\) are fixed, recover w from the nonzero h by \(w\mid h\); no use of \(\Delta_t\ne0\) is then needed. Use the same nonzero-n Ramanujan bound and the direct \(O_*(S^4 K^6)\) weighted sum over \(P_s,s,R_s,t,t'\), with divisor choices of q and q′ and **no** spectator \(1/W\) gain claimed in this same-R case. This gives \({\cal V}\) contribution \(\ll_*P^2J_0^2 S^4 K^6/(e^2W^2)\), hence relative \(\ll_*K^2/(bN^2)\), at most \(-.274630\). If used jointly with earlier equal-label or same-R modular-equality cuts, use a disjoint ordering; those previous absolute bounds also allow excluding this both-zero subset.

All these statements pertain to the original **zero modular argument**, although both underlying n and h retain their true nonzero signed supports. No vanishing or smallness of a general nonzero modular argument follows.

[Divisor-lock, Ramanujan and exact corner checks](check_first_box_ell_original_spectator_zero_slope.js).
