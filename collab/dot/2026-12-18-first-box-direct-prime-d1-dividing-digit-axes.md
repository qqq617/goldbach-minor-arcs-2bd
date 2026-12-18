# Direct true-prime first-box comparison: sparse Fourier axes when \(D_1\mid J\)

**Scope.** Use the direct true-prime sufficient comparator of [direct], \(D_1,D_2=p\) true distinct primes, \(v=dq,\ c=vp,\ r=p_X,\ R=rD_1\). Retain both actual active gates, distinct amps \(a,b\), distinct marks \(s,t\), the exact original nonzero digits and physical weights. Treat the actual \(e=(R,J)=D_1\) sector, so \(k=J/D_1\) is an integer unit at \(r\). It has an exact two-digit Fourier expansion. The both-zero and exactly-one-zero Fourier terms are strictly paid; this holds after any of the actual local principal projections at \(r,s,t\), and hence also on the all-nonprincipal role by exact inclusion-exclusion. No bound for both nonzero modes is asserted.

## 1. Two digit Fourier coordinates and the true integer equality

Write \(J=aht-bh's\), \(S=Y,\ D_1\asymp D,\ H\) the actual signed digit scale. For the Gevrey tails one may first restrict smoothly to \(|h|,|h'|\ll H A^\varepsilon\) with arbitrary-power total error; the true original smooth cap with its original real phase is retained. At each fixed physical outside position the two digit weights are smooth in \(h/H,h'/H\) with the uniform normalized derivative bounds of [440](12) and [cusp] §1. No separation across \(v,p,r,D_1\) is needed in the following absolute sums of modes.

Set \(K\asymp_* PHS/D\) with the small fixed-power tail allowance, and take a smooth compact cutoff in \(k/K\) equal to one on the actual possible quotients. On the closed frame \(P H/S\ll A^{-.069}\) and \(K/S\ll A^{-.009}\), so both \(|J|,|D_1 k|<st/4\) on these supports. For every nonzero \(k\) in this cutoff,
\[
    h\equiv D_1 k\,\overline{at}\pmod s,\qquad
    h'\equiv-D_1 k\,\overline{bs}\pmod t
 \tag{1}
\]
give exactly \(J=D_1k\), not just its residue, when both digits are in the true supports. Neither digit class is zero, since \(0<|k|<\min(s,t)\) and the other factors are units. Hence the missing \(h=0\) or \(h'=0\) values are absent before the finite expansions. The unit condition at \(r\) is implemented exactly by full \(k\)-sum minus the same algebraic summand on \(r\mid k\); this also cancels the artificially included \(k=0\) in both sums.

Expand the two residue-class smooth weights via Poisson on \(s\) and on \(t\) separately. Use integer modes \(j_s,j_t\), with factors
\[
             e_s(j_sD_1 k\overline{at})\,
                 e_t(-j_tD_1 k\overline{bs}).
 \tag{2}
\]
Their coefficient amplitudes are \(O_*(H^2/S^2)\) with arbitrary rapid decay once either \(|j|\) exceeds \(V=S/H\); truncate at \(O_*(V)\) with arbitrarily negative absolute tails after a small fixed-power allowance. The original wave/harmonic weights and active gates are unchanged. The coefficients of (2) do not depend on \(k\), which is the only next Poisson variable.

## 2. Exact principal-pullback identity and the four \(r\)-cases

Let \(Q=rst\) and let \(M\mid Q\) be the product of any selected **local reciprocal multiplicative-principal** roles, \(T=Q/M\). On actual unit \(k\), reciprocity \(e_c(Ag k\bar Q)=e_Q(-Ag k\bar c)e(Ag k/(cQ))\) and the exact unit principal means at primes in \(M\) leave
\[
 C_M e_T(-Ag k\,\overline{cM})\,e(Ag k/(cQ))
       = C_M e_{cM}(Ag k\,\bar T),\qquad
 C_M=\prod_{\ell\mid M}\frac{-1}{\ell-1}.
 \tag{3}
\]
This includes the real reciprocity factor with its exact sign; it has not been omitted from the principal projection. Use the right side of (3) as the chosen algebraic extension off the true unit \(k\)-support, and subtract exactly that extension at \(r\mid k\). We do not identify the extension itself with an original principal projector on nonunit \(k\).

Put \(M_0=(M,st)\) and \(\eta=1_{r\mid M}\). For the full \(k\)-sum take \(I=1\); for its subtractive subseries use \(k=I u,\ I=r\). In the last case when \(r\mid M\), cancel \(r\) from \(e_{cM}\) **before** combining moduli. Let \(r^{\eta'}\) denote the \(r\)-part of the remaining physical denominator and \(L=cst\,r^{\eta'}\) the full common additive modulus with (2). If \(\Xi\bmod L\) is the resulting additive numerator, \(k\)-Poisson (or \(u\)-Poisson when \(I=r\)) with scale \(K/I\) imposes \(n\equiv-\Xi\pmod L\), \(|n|\ll_* L I/K\). The complete table for the \(c\)-coordinate is
\[
\begin{array}{c|c|c|c|c|c}
 r\mid M&I& r^{\eta'} &\Xi\bmod c & \kappa &\text{amplitude replacing }K\\ \hline
 \text{no}&1&1&Ag\bar r&r&K\\
 \text{no}&r&1&Ag&1&K/r\\
 \text{yes}&1&r&Ag&1&K\\
 \text{yes}&r&1&Ag&1&K/r
\end{array}
\]
In all cases \(n\) is unit at \(c\), \(\kappa n+Ag=c m\) for an integer \(m\), and \(\kappa r^{\eta'} I=r\). Thus
\[
        |m|\ll_* X S^2/K+ A G/C\ll_* C/(PH)
 \tag{4}
\]
using \(G\ll F/P,\ C^2\asymp AFH,\ C=XSD\). In particular \(cm-Ag\ne0\), so when \(\kappa=r\) the true \(r\) is recovered as a divisor; when \(\kappa=1\) the integer \(n\) is known and \(r\) can range over its actual prime interval. In those latter rows this free \(X\)-count is paid exactly once, by the factor \(K/r\) in a divided subseries or by \(1/(r-1)\) in the projected row with \(I=1\). In the row with both gains one may discard the extra. The Poisson tails can be taken arbitrarily small powered; all counts preceding the caps are polynomially bounded.

At an unprojected mark \(s\nmid M\), the physical phase in (3) has no \(s\)-part in its modulus; (2) therefore gives
\[
                  s\mid a n+c r^{\eta'} I D_1 j_s.
 \tag{5}
\]
For \(t\nmid M\) the analogous true integer is \(b n-c r^{\eta'} I D_1 j_t\). Both are nonzero by reduction modulo \(c\): \(a,b\) are units and \(n\) is unit. If the mode is zero the unprojected mark divides \(n\ne0\). A projected mark may simply be summed freely over its \(S\)-scale with its own \(1/(\ell-1)\) from (3); this costs \(O(1)\), once. In fact at an \(s\)-projected mark the congruence is \(s\mid a m+r^{\eta'} I D_1 j_s\kappa\) (and similarly \(t\mid b m-r^{\eta'} I D_1 j_t\kappa\)), by combining \(p_X\)-local or reduced-c numerator with \(\kappa n+Ag=c m\); **no nonzero assertion on \(m\) or that projected carrier is needed**. The proof always uses the harmonic weight for projected marks and never asks them to be divisors of a possibly zero integer.

## 3. Right counting and exact budgets

At fixed actual \(g,c,m\), recover the factorization of \(c=v p\) at divisor level and handle \(r,n\) as in the table. All active amplifier choices are divisor-level once the corresponding mark is known, since \(a\mid v-rs,\ b\mid v-rt\); the host prime \(r\) is unit at \(v\), so neither difference is zero even before using its compact sign cap. Do not count a second amplifier density.

* If both modes are zero, both unprojected marks are recovered by \(n\), and each projected mark is summed with its own harmonic weight. Count \(D_1\) by \(D\) and both amps by their active divisor conditions. Thus with \(O(G C\cdot C/(PH))\) outside \(g,c,m\) positions after the stated harmonic or \(K/r\) compensations, the raw amplitude \(K D H^2/S^2\) gives relative
\[
  \frac{G C^2}{P H}\frac{K D H^2}{S^2}
                       \big/\frac{C^2 S}{G}
          \ll_* G^2 H^2/S^2
          \ll_* F^2 H^2/(P^2 S^2).
\]
* If only \(j_s\ne0\), first handle \(t\) in exactly the preceding zero-mode fashion and recover \(b\) by its active condition (or do that after fixing a projected \(t\)). If \(s\) is unprojected, choose \(a,D_1,j_s\), at cost \(O_*(P D V)\), and recover \(s\) from (5). If \(s\) is projected, it is a free harmonic mark, with \(a\) then recovered as a divisor; this is no worse. Thus the extra cost over both zero is at most \(PV\); the reflected case uses the \(b\)-carrier. Relative to the original units this is
\[
             O_*(G^2 P H/S)\ll_* F^2H/(P S).
\]

These worst exact frame exponents are \(-.115460\) and \(-.009970\) respectively. A direct absolute use of the same argument with both modes nonzero and neither mark projected would instead have cost \((PV)^2\), with top exponent \(+.095520\); we do not infer a cancellation there. The estimates hold on the physical \(e=D_1\) sector itself, and in every exact \(M\)-projection of that sector. The same Fourier digit test is used throughout. In particular the all-three-nonprincipal projection is the finite alternating sum over these eight \(M\), so removal of the sparse digit axes in that actual prime-role remainder is valid without transferring a prior signed estimate by monotonicity. No digit-Fourier mask here is asserted in another physical or spectral comparison.

[direct]: 2026-12-18-first-box-direct-true-right-primes.md
[440]: ../codex/440-projecting-at-the-entire-right-modulus-before-dilation.md
[cusp]: 2026-12-17-first-box-retained-amp-cusp.md
[Integer, projector, and correlated-corner check](check-first-box-direct-prime-d1-dividing-digit-axes.py).
