# First-box Type I: a longer numerator-ratio cut on the exact left axis

Status: in the **same independent** 0968df85/ecff2cf2 smoothly enlarged physical right Gram, and on the complement of the already-paid masks, remove the part of the **zero left frequency** where the primitive ratio of the two raw numerators has height at most \(T_0=A^{.159}\). There is no congruence hypothesis on the two raw denominator products in this step. The entire zero left frequency and the generic nonzero signed term are not asserted to be small here.

## 1. Full determinant, exact right lock and order

Use the original caps, common modes, smooth \(\ell\)-majorant, and unit \(s_i\) at \(uR\) as in the earlier physical right Gram. Absorb the fixed color signs and write
\[
 Q_1=s_1s_2,\quad Q_2=s_3s_4,\qquad
 k=h_1s_2-h_2s_1,\quad k'=h_3s_4-h_4s_3,\qquad
 B=kQ_2-k'Q_1 .
\]
These are raw integer labels with no required factor reduction. Exact rational zero was removed already, so \(B\ne0\). The true right \(\lambda\) match is precisely \(R\mid B\). At that lock, the short left phase is
\[
 e_u\!\left(-A(B/R)\,\overline{\ell\delta\rho Q_1Q_2}\right).
\]
Thus the zero left frequency of the current term is \(uR\mid B\), regardless of which prime factors divide either raw numerator. In this sector both numerators are nonzero. Indeed if \(k=0\), then \(uR\mid k'Q_1\); the original denominator unit conditions and \(|k'|\ll_* HV<uR\) give \(k'=0\), contradicting \(B\ne0\). The other case is symmetric. The inequality uses \(H\rho\ll_*N\) with fixed slack on the same correlated frame.

Write \(g=(|k|,|k'|)\), and define the **additional** mask
\[
                   \max(|k|,|k'|)/g\le T_0 .
\]
Take this mask, and the full \(uR\mid B\) condition, on the complement of all the earlier removed classes: the 0968df85 repetitions and exact rational zero, the ecff2cf2 small nonzero determinant and then large raw product gcd, the ac9967c8 simultaneous exact product class, and the 7813ce5a short rational product class. No earlier signed submask is enlarged. These conditions are independent of \(\ell\), and on the zero-left axis the actual \(\ell\) integral costs \(O_*(P)\). Drop the additional previous-complement restrictions only inside the resulting **absolute upper count**.

## 2. Count with the full determinant kept nonzero

The unique coprime signed ratio labels
\[
       d=\frac{|k|}{g}>0,\qquad a=\frac{\operatorname{sgn}(k) k'}{g}
\]
have \(0<|a|,d\le T_0\) and \(ak=dk'\). Thus \(d\mid k\), and after choosing \(d\) divisor-level, \(\tau=k/d\ne0\) is fixed. It is necessary that \(\tau\mid k'\); then \(a=k'/\tau\) is fixed, not another variable to be counted. We do **not** require \(aQ_1\equiv dQ_2\pmod {uR}\), which may fail if the common numerator gcd meets \(uR\).

For each fixed first pair and \(d\), the same last-row arithmetic as in 7813ce5a gives
\[
 \#\{s_3,s_4,h_3,h_4:\tau\mid h_3s_4-h_4s_3\}
                  \ll_* VH^2(1+V/|\tau|).
\]
Indeed at fixed \(h_3,h_4,s_3\) the fourth denominator is in at most one class modulo \(|\tau|/(|h_3|,|\tau|)\), and summing over nonzero \(h_3\) uses the divisor-summed average of this gcd. The first-row bound
\[
                    \sum_{\text{first rows},\,k\ne0}\frac1{|k|}
                              \ll_* VH
\]
is the rank-one denominator count at fixed signed \(h_1,h_2,k\) from that note. Sum the last-row count over the \(O_*(V^2H^2)\) first rows and divisor-level choices, using \(V/|\tau|\le VT_0/|k|\) on the harmonic term. This gives \(O_*(V^3H^4(1+T_0/H))\) four-slot records. For each retained record recover \(u,R\) from the **full nonzero \(B\)** as divisors; no division by \(g\) is made in this recovery. This remains valid for composite \(R\), even when \(g\) shares any of its primes. The true scale and colored/right-unit gates can only suppress this absolute count.

The total weighted contribution is \(O_*(PV^3H^4(1+T_0/H))\). Relative to \(\mathfrak B=NP(V/\rho)(VH)^2\) the two ratios are \(\rho H^2/N\) and \(\rho T_0 H/N\). Substituting their square roots into the original \(W_\rho\) comparison gives exact worst exponents \(-.003465\) and \(-.0003575\) on the same enclosing frame, with both decreasing in \(\log_A\rho\). The cutoff \(T_0=A^{.159}\) is fixed before the arbitrarily small mode and divisor losses; do not widen by a fixed positive power. No inference is made for a different \(\ell\), right completion, or Selberg chart.

[Exact arithmetic checker](check_first_box_type_i_left_axis_numerator_ratio.py): nonzero full determinant including common numerator gcds meeting the modulus, signed ratio uniqueness, and correlated endpoints.
