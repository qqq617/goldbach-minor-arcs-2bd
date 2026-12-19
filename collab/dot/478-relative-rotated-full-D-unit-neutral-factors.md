# #478 primitive double return with original D-units: exact matched neutral factors

This is a **structural identity, with no signed estimate**. Start at the clean unraised, primitive additive z and divisor-one good-Hecke holomorphic double-return input of [5d9699c3](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5d9699c3), but **keep the original \(1_{(D,T)=1}\)** from the initial count coefficient. Use the exact first two same-test restorations in [d1dc5c97, §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/d1dc5c97), namely proper old and \(\nu\)-axes on the original D-unit list; do not add the D axes. We identify the primitive-z piece in that full-basis expression, not any post-return projection of those restorations. The original signed h support, signed k, holomorphic orientation, \(A\) and true primes are unchanged.

Write \(Q=rp,\ T=t_1t_2,\ R'=rt_1,\ P'=pt_2,\ N=QT\). All four primes are distinct and \(Ak\)-units. Use the complete dyadic partition in the matched real coordinates specified below; for this note take its tight ordinary positive \(m\asymp W,\ v/b\asymp V_D,\ C\asymp C_*\) pieces. In particular this is not a transferred hard cutoff on the previously D-restored v variable.

## 1. Actual four additive denominators and the arch

Expand the genuine unit test into additive fractions in lowest terms, before the second Voronoi:
\[
 1_{(D,T)=1}=
 \sum_{b\mid T}\frac{\mu(b)}{b}
        \prod_{t\mid T/b}(1-1/t)
        \sum_{\ell\bmod b}^{*}e_b(\ell D).
\]
At \(b=1\) the sum is the single trivial class. This follows by grouping the original complete terms \(\sum_{J\mid T}\mu(J)J^{-1}\sum_{\psi\bmod J} e_J(\psi D)\) by reduced denominator. At primitive \(z\bmod Q\), the two D phases combine at denominator \(Qb\), primitive numerator \(zb+\ell Q\). Let \(T'=T/b\), and put \(U=T'(zb+\ell Q)\bmod Qb\). Its reduction at Q is the same \(u=Tz\bmod Q\) as in the original h comb. Every \(\ell\) slot at \(t\mid b\) maps bijectively to the units \(U\bmod t\).

The same determinant-normalized Atkin–Lehner Voronoi calculation now uses the complement \(T'\) at Qb; the other column still uses denominator R′ and complement P′. At positive regenerated v the atom is \(e_{Qb}(-v\overline U)\), and the true second scalar and Bessel are
\[
  \frac M{Qb\sqrt{T'}}=\frac1{\sqrt b}\frac M{Q\sqrt T},
 \qquad J_{\kappa-1}\!\left(\frac{4\pi\sqrt{D v}}{Qb\sqrt{T'}}\right).
\]
After the same common \(W_{P'}\) action, the two columns are at \(\infty,W_{T'}\infty\). The normalized coset formula of the rotated chart, with \(Q,T\) replaced by \(Qb,T'\), gives raw modulus \(c=QbC\), \(C>0,(C,T')=1\), geodesic \(c\sqrt{T'}\), and Kloosterman \(S_c(m,A v\overline{T'})\). The original good-Hecke divisor-one term rejoins A exactly as before. For \(b=T\) this is the same-cusp Petersson formula, with a possible diagonal \(m=Av\). The latter is absent on these actual tight dyads: \(W/(A b V_D)\ll_* A^{-.878495}\). For \(b<T\) the cusps are different. No extra character, Atkin–Lehner phase or harmonic degree is introduced under this common normalized slash (trivial character, even weight).

Use \(v/b\) as the matched real coordinate for the new profiles. On \(v\asymp bV_D\), both displayed Bessel arguments (Voronoi and regenerated Petersson) become exactly the \(b=1\) arguments after real scaling, because the geodesic also gains \(\sqrt b\). The m-coordinate and the original integrated compact \(D,|\nu|\) profiles are unaltered. This matches the actual full joint test, not only a Bessel asymptotic. Insert the same smooth C profile in each geometric modulus ladder, first writing the true modulus as \(QbC\). The identities on dyads are compatible with the full piece by summing the matched dyadic partitions; no assertion is made that a pre-existing hard v or modulus cutoff on a different chart moves through this sum.

## 2. Both complete Poissons and the one genuine neutral class

Put \(d=t_1/(t_1,b)\) and \(\zeta=T'/d=t_2/(t_2,b)\). The true m period is \({\cal L}=[c,R']=dc\) and the true v period is \(c\). The two complete Poissons therefore give the **real amplitudes** \(W\) and \(b V_D\): in each case length/period is canceled by the whole finite period, exactly as at \(b=1\). The extra b in the second amplitude cancels once against the two \(b^{-1/2}\)'s from the second Voronoi scalar and the geodesic Petersson scalar. The original \(1/Q\) h comb and harmonic measure remain separate and unchanged.

At original sign \(\epsilon\), let \(\beta,\xi\) be the signed positive-phase lock labels. Opening the Kloosterman root \(w\bmod c\), the literal two locks are
\[
 \beta\equiv d w-\epsilon k({\cal L}/R')\overline{P'}_{R'}\pmod{\cal L},
 \qquad
 \xi+C\overline U\equiv A\overline{T'w}\pmod c.
\]
With \(n=\zeta\beta\), the first lock becomes
\[
 n+\epsilon k C\iota_0\equiv T' w\pmod{\cal L},\qquad
 \iota_0=p t_2\,\overline{P'}_{rt_1}.
\]
Indeed \(\zeta{\cal L}/R'=p t_2 C\). This actual lift is 1 at \(r,t_1\) and 0 at \(p,t_2\). Replacing it by \(p\overline p_{rt_1}\) when \(t_2\mid b\) would be wrong. The two negative Fourier arguments are now
\[
 -W\beta/{\cal L}=-W n/(TQC),\qquad
 -(bV_D)\xi/c=-V_D\xi/(QC).
\]
Consequently even the full joint hats (including signs) are common to all four \(b\)'s. In the outward term no finite \(1/t\) normalization has yet been used other than the explicit original unit-IE coefficients.

The two locks force \((n,C)=1,\ C\mid n\xi-A\). On the resulting common base define
\[
 n_1=n+\epsilon k C,\quad D_0=(n\xi-A)/C,\quad
 D_1=D_0+\epsilon k\xi.
\]
The \(\zeta\) factor in n imposes \(t_2\mid n\) exactly when \(t_2\nmid b\). The requirement that \((n+\epsilon k C\iota_0)/d\) be an integer imposes \(t_1\mid n_1\) exactly when \(t_1\nmid b\). To read the other conditions, multiply the second lock by \(n+\epsilon k C\iota_0\), subtract A, and divide the integer congruence by C, **before** reducing at \(Qb\). It becomes
\[
 D_0+\epsilon k\xi\iota_0+(n+\epsilon k C\iota_0)\overline U\equiv0\pmod{Qb}.
\]
At \(p,r\) these are the original \(p\mid D_0u+n,\ r\mid D_1u+n_1\). At an included \(t\mid b\) the equation is respectively \(D_0U+n=0\bmod t_2\) or \(D_1U+n_1=0\bmod t_1\). By \(\xi n-CD_0=\xi n_1-CD_1=A\), it has precisely one unit \(U\) (thus one \(\ell\)-class) iff both the respective D and n entries are t-units, and none otherwise. It cannot be an identity on the units.

Conversely impose the common C congruence/unit and those four conditions and unique local \(\ell\) choices. The excluded neutral prime gates imply the original \((C,T')=1\), since \(n_1\equiv n\bmod C\). The integer division of the first lock defines one \(w\bmod c\) by multiplying \((n+\epsilon k C\iota_0)/d\) by \(\overline\zeta\bmod c\); indeed \((\zeta,{\cal L})=1\). The common C-unit and the divided product equation show that w is a unit at C and at all primes of Qb (A is a unit at the latter). Hence the raw second lock follows. These are integer divisions and exact inversions; C may share repeated Q primes or repeated primes of \(b\), without any extra lift or inversion of C at them.

## 3. Exact recombination and zeros

At an excluded neutral prime t of T, its part is \((1-1/t)1_{t\mid n_i}\) for \(i=0,1\) with \(n_0=n\). At an included prime its part is \(-t^{-1}1_{t\nmid n_i D_i}\), where \(-1/t\) is from the original IE, not an estimate for the unique \(\ell\)-class. Since t cannot divide both \(n_i,D_i\),
\[
 (1-1/t)1_{t\mid n_i}-t^{-1}1_{t\nmid n_i D_i}
   =1_{t\mid n_i}-1/t+t^{-1}1_{t\mid D_i}.
\]
Thus on the common full-hat base the four neutral denominator choices combine into the exact product
\[
 \left(1_{t_2\mid n}-\frac1{t_2}+\frac{1_{t_2\mid D_0}}{t_2}\right)
 \left(1_{t_1\mid n_1}-\frac1{t_1}+\frac{1_{t_1\mid D_1}}{t_1}\right)
 \,1_{p\mid D_0u+n}\,1_{r\mid D_1u+n_1}.
\]
Keep \((u,Q)=1\), the original \(Q^{-1}K_Q(u)\) and both full real hats. No estimate or removal of either of the final \(D_i\)-defects is part of this identity.

In any active r,p term, \(p\nmid nD_0,\ r\nmid n_1D_1\) by the corresponding root and the same determinant A-unit. In particular \(n,n_1,D_0,D_1\ne0\), and \(n\xi=A\) or \(n_1\xi=A\) contributes nothing, even with a neutral flag absent. These four individual nonzero facts also hold on any nonzero extension using the exact conditional r/p unit means (their factors vanish unless the corresponding root exists). The separate \(\xi=0\) case **can** occur; then \(C\mid A\), \(D_0=D_1=-A/C\), and the proof uses no \(\xi\) inverse. For the fully active r,p graph only, write \(J=C+u\xi\); the two determinant identities \(\xi(D_i u+n_i)-J D_i=A\) imply \(J\) is a Q-unit. If either moving carrier vanishes, the opposite prime divides \(\epsilon kJ\), impossible. This last fact is not transferred onto the artificial r/p means.

For the genuinely coprime base \((A,C)=1\), one may further take the actual common \(0\le n_*<C\) with \(n_*\xi\equiv A\bmod C\) and \(D_*=(n_*\xi-A)/C\). The two integer positions are \(j\) and \(\tau=j+\epsilon k\), with \(n_j=n_*+Cj,\ D_j=D_*+\xi j\). The n hat sees the literal \(n_j\). The second column of \(\bigl(\begin{smallmatrix} n_j&C\\D_j&\xi\end{smallmatrix}\bigr)\) stays fixed under the right lower shear by \(\epsilon k\); the two moving prime carriers are its first entry after left upper shear by u. This follows in the same signed real weight; it is not an estimate for the resulting four-corner term.

[Exact signed four-denominator, raw CRT and recombination checks](check_478_relative_rotated_full_D_unit_neutral_factors.js).