# Type I: the exact affine left-frequency axis

Status: an **independent pre-Selberg option** inside the smooth-long true-unit **output** comparison of 643c98cf. Make a new ordinary affine \(s,h\) expansion before the Kloosterman/Selberg splitting. The dual axis \(u\mid v_y\), where \(v_y\) is the Fourier digit in the affine numerator coordinate, is exactly the complete **additive** left mean, which includes the artificial \(z=0\bmod u\) row as well as the familiar complete *unit* mean. The artificial row is small even with the exact raw coprime pair gate. This does not pay \(u\nmid v_y\), arbitrary further signed predicates, or a component in the later Selberg/Frobenius comparisons.

## 1. True periodic weight and exact affine Poisson axis

Use a fixed common smooth mode of the ordinary direct table from eac18ca2 §2 and 643c98cf §1:
\[
 T(uR,X)=\sum_{\substack{s\asymp S\\(s,uR)=1}}
 W_S(s/S)\sum_{h\ne0} W_H(h/H)e_{uR}(hX\bar s),
 \qquad S=V/b,\quad R\asymp V/\rho .
\]
The parameter \(b\) is the already separated original unitizing Möbius profile; these are the true smooth columns before any \(D\)-splitting. The notation allows the original integrable common modes and their uniform smooth derivative bounds. Use the positive \(R\)- and \(\ell\)-majorants at the same legitimate stage as 643c98cf; they are independent of the complete right output and no later signed set is enlarged. Assume \(u\) is a true prime, \((u,R)=1\), and \(X_u=z=-A\overline{\ell b\delta_0\rho}\bmod u\) is a true unit, with \(0\le z<u\). Choose a smooth compactly supported nonnegative \(\Omega\) with \(\sum_{j\in\mathbb Z}\Omega(y+j)=1\). For the right sum extend \(X=z+ut\) over all integer \(t\), multiply by \(\Omega((t+z/u)/R)\), keep \((X,R)=1\), and divide by \(R\) as in the actual right mean. This gives the exact weighted right mean because \(t\mapsto t+jR\) does not change \(X\bmod uR\). One can also use a factor \(1/M\) and \(\Omega((t+z/u)/(MR))\) for a positive integer \(M\); no loss or incomplete right period is being used.

For each quadruple of ordinary \(s,h\) labels in the fourth, additive reciprocity writes the local phases as
\[
 e_{uR}(hX\bar s)
  =e_s(-h(t+z\bar u)\bar R)\,e\!\left(\frac{h(t+z/u)}{R s}\right).
\]
Thus the finite periodic table is translated in the second variable by \(z\bar u\bmod q\), where \(q\) is the **actual least common multiple** of these right denominators (or any common modulus coprime to \(u\) on that term). The zero padding for \((s,R)=1\) is part of that periodic table. The real weight, including the real part of this reciprocity, is a function \(W(R,t+z/u)\) of the actual affine point. The same reasoning applies to a raw gate depending only on the \(s\)-labels, such as \((s_1s_2,s_3s_4)=1\).

Retain the true right units **before** Poisson. Apply \(1_{(X,R)=1}=\sum_{e\mid (X,R)}\mu(e)\); at a fixed \(e\) write \(R=eR'\),
\[
  t=e t'+t_0,\qquad t_0\in[0,e),\qquad z+u t_0\equiv0\pmod e,
  \qquad z_e=(z+u t_0)/e\equiv \bar e z\pmod u.
\]
Here \(z_e\in[0,u)\), \((u,e)=1\) and terms with \((e,q)>1\) are zero by the original \(s\)-unit gate. The local finite ratio becomes \((t'+z_e\bar u)/R'\) modulo \(q\), and the real weight is \(W(eR',e(t'+z_e/u))\). The independent gate \(u\nmid R'\) can be kept as \(1-1_{u\mid R'}\), scaling the first variable in the second term; this does not change the affine translation in the other variable. Unit restrictions on \(s\) remain exact. All sums here are finite before smooth Poisson (or absolutely convergent with the same Schwartz bounds).

In the convention \(\widehat W(\xi)=\int W(y)e(-y\cdot\xi)\,dy\), translating the numerator coordinate by \(\beta=z_e\bar u\bmod q\) in the periodic table and by \(a=z_e/u\) in the real weight multiplies the Poisson term at \(v/q\) by
\[
       e\big((a-\beta)v_y/q\big)
                       =e_u(z_e v_y\bar q).
\]
This follows from \(u\beta\equiv z_e\bmod q\). **There is no remaining real phase:** the real affine weight supplies the matching factor. This elementary statement uses ordinary periodic two-dimensional Poisson; it does not invoke projective #571 on a shifted projective function. The finite Fourier coefficient of the periodic table and the real Fourier mode are otherwise independent of \(z\) on each fixed profile. Inverting frequency signs changes both sides of the displayed formula in the same way.

In particular, the exact component \(u\mid v_y\), on the same table and with the same raw gates, equals the \(u^{-1}\sum_{z\bmod u}\) additive left average of the primal expression. In the \(e\)-th cell \(z\mapsto z_e\) permutes all left residues; add the exact Möbius expansion back to restore the original right-unit gate. When summing the actual \(\ell\) on this axis, the coefficient is exactly \(L_u/u\), where \(L_u\) is the sum of the original smooth \(\ell\) mode over eligible \(\ell\) and \(|L_u|\ll_*P\). No multiplication by a guessed \(P/\varphi(u)\) or any nonunit right completion is used. The \(z=0\) row is not silently identified with the complete unit mean.

## 2. A positive envelope for the exact raw gate

Let \(T_s\) be the single denominator summand above, extended by zero when \(s\) is not a unit. For a positive integer \(d\) put \(T_d=\sum_{s:d\mid s}T_s\) in this section (so the whole column is \(T_1\)). The raw coprime pair gate in the signed fourfold expansion is exactly
\[
 \sum_{b_*\ge1}\mu(b_*)\,|U_{b_*}|^2,\qquad
 U_{b_*}=\sum_{s_1,s_2:b_*\mid s_1s_2}T_{s_1}T_{s_2}.
\]
Indeed this is the Möbius expansion of \({\bf1}_{(s_1s_2,s_3s_4)=1}\). For squarefree \(b_*\),
\[
 U_{b_*}=\sum_{\substack{d_1,d_2\mid b_*\\[d_1,d_2]=b_*}}
        \mu((d_1,d_2))T_{d_1}T_{d_2}.
\]
At each prime this is the Boolean OR of its first and second divisibility. Take the absolute value only **after** this exact organization. Cauchy over the divisor-many assignments and uniqueness of \(b_*=[d_1,d_2]\) give the positive envelope
\[
    \sum_{b_*\ {\rm squarefree}} |U_{b_*}|^2
              \ll_*\left(\sum_{d\ll S}|T_d|^2\right)^2 .           \tag{A}
\]
The same bound covers the whole fourth and the complementary raw shared-prime term. This is not pointwise monotonicity under a signed \((s_1s_2,s_3s_4)\)-submask, nor is the raw condition reinterpreted as coprimality *after* different primitive projections.

The large \(d>S/H\) part of (A) has the pointwise bound
\[
                  \sum_{d>S/H}|T_d|^2\ll_* S H .                \tag{B}
\]
To see it, Poisson in \(h\) with the **actual smooth** digit cap, initially including \(h=0\) and then subtracting that term. In a dyadic dual \(n\)-shell \(|n|\ll 2^j c/H,\ c=uR\), the peak condition is \(s n\equiv X\bmod c\), with a rapidly decaying weight in \(2^j\) (fixed smooth modes have the same summable bounds). For \(s=d t_s\) with \(d>S/H\), \(|t_s|\ll H\), and \(t_s n=X\bar d+k c\) has \(O(1+2^j)\) integer \(k\)'s. They are nonzero integers, because \(X\) has a true unit right coordinate and \(R>1\); this remains true in the artificial \(z=0\) row. Divisor-level recovery gives \(O_*(1+2^j)\) peaks per fixed \(d\). The total number over \(d\), counted with multiplicity, is \(O_*((1+2^j)S/H)\): \(s n=X+k c\) ranges over \(O((1+2^j)S/H)\) nonzero integers, and both \(s\) and each actual \(d\mid s\) have divisor-level multiplicity. Hence the sum over \(d\) of squared peak counts is \(O_*((1+2^j)^2 S/H)\). Multiply by \(H^2\), sum the uniformly rapid tails in the positive square norm, and bound the \(h=0\) corrections by \(\sum_{d>S/H}O((S/d)^2)\ll SH\). This proves (B), with the usual polynomial-height divisor bounds before treating the arbitrarily small Schwartz tails.

## 3. Complete unit mean and the new artificial-origin allowance

Use \(\ll_*\) for the original fixed smooth modes, divisor-level losses, and arbitrarily small powers. Set \(S_d=S/d\), \(C=NV/\rho\); scale \(R\) below means \(V/\rho\) up to fixed dyadic constants. In the full unit \(z\)-mean and for \(d\le S/H\), write \(s=d t_s\) and dilate the true unit \(X\) by \(\bar d\) where the subtable is nonempty. #573(1), followed by Cauchy/Minkowski for \(\sum_d |T_d|^2\), gives
\[
 \sum_{d\le S/H}
   \left(\sum_{u,R}\frac{W_R}{R}\sum_{X\bmod uR}^{*}
                            |T_d(X)|^4\right)^{1/2}
      \ll_* \frac{S H}{\sqrt R}
                   (C+S^{3/2}\sqrt H).
\]
Indeed its fixed \(d\) bound has \(S_dH\) and \(C+S_d^{3/2}\sqrt H\) instead, so the two \(d\)-sums are harmonic or convergent. The multiplicity of \(uR\) is divisor level. By (B) the large \(d\) part in the same \(L^2\) norm is at most \(O_*(S H N\sqrt R)\), within this bound. Multiplying the squared result by \(P/N\) and dividing by \(\mathfrak B=NP(V/\rho)(VH)^2\) gives the same two complete-unit-mode costs
\[
                           b^{-2},\qquad VH\rho^2/(N^2 b^5).
\]
In \(W_\rho/(N^2 V^3)\) their worst respective powers are \(-.011225\), \(-.074765\). The raw signed gate was bounded by (A) on this full mean, not replaced by a pointwise restriction of a signed subset.

At \(z=0\), \(X=ut\) with \((t,R)=1\), so the original left exponential drops out and the phase is \(e_R(h t\bar s)\). Fix \(u\). For \(d\le S/H\), the table in \(s=d t_s\) has the genuine gates \((d,uR)=1,(t_s,uR)=1\). In nonempty rows first subtract the \(u\mid t_s\) contribution, then apply smooth \(t_s\)-Poisson **with the remaining exact** \((t_s,R)=1\) via complete Kloosterman sums. More precisely, the unrestricted-at-u ordinary table after splitting has
\[
 \frac{S_d}{R}\sum_{\nu}\widehat W_S(\nu S_d/R)
                   \sum_{h\ne0}W_H(h/H)\,S_R(\nu,h t\bar d).
\]
The \(\nu=0\) contribution is \(\ll_* S_dH/R\) by the Ramanujan divisor formula and nonzero \(h\). For \(\nu\ne0\), the Weil factor \((\nu,h,R)^{1/2}\) sums over \(h\ne0\) at cost \(O_*(H)\) for each \(\nu\), by dividing through divisors of \(\nu\) (no \(+1\) for an empty nonzero multiple). Thus the pointwise allowance is \(O_*(H(\sqrt R+S_d/\sqrt R))\).

The genuine unit \(t\) mean square of this completed table is \(O_*(H S_d)\). For the nonzero \(\nu\) piece group \(m=\nu h\), which has width \(O_*(R H/S_d)\le O_*(R)\); product multiplicity and the folded residue multiplicity are divisor/small-power costs. The complete Kloosterman matrix \(K_R(m x)\) for \(x\) a unit and arbitrary \(m\bmod R\) has counting operator norm \(\le\sqrt R\): on these rows it is \(R^{-1/2}\sum_{f\in U_R} e_R(x/f)e_R(m f)\), a composition of the two additive Fourier transforms and the unit inversion/restriction. The frequency weight satisfies \(\sum_{\nu\ne0}|\widehat W_S(\nu S_d/R)|^2\ll_* R/S_d\), also when \(R/S_d<1\). With the amplitude \(S_d/\sqrt R\), this gives \(O_*(H S_d)\); the Ramanujan square is smaller because \(H S_d\ll R^2\) on the frame. The subtracted \(u\)-multiples in \(t_s\) have pointwise magnitude bounded by \(H\#\{s\asymp S:d\mid s,\ u\mid s\}\). The sum over \(d\) of the squares of these errors is \(O_*(H^2 (S/u)^2)\): sum the counts using the divisor levels of those \(s\), then use the largest count \(O(1+S/u)\), with \(S/u\gg1\) on the frame. This is a smaller error after summing the right norm.

Combining the pointwise and square bounds over \(R\asymp V/\rho\) at fixed \(u\), and then over small \(d\), gives
\[
 \sum_{d\le S/H}
   \left(\sum_R \frac{W_R}{R}\sum_{t\bmod R}^{*}
                               |T_d(ut)|^4\right)^{1/2}
   \ll_* \sum_{d\le S/H} H^{3/2}\sqrt{S_d}(R+S_d)
   \ll_* H R S+H^{3/2}S^{3/2}\ll_*H R S .
\]
The last inequality uses \(\sqrt{H S}\ll R\) with fixed slack, and absorbs the \(u\)-multiple errors just computed. The large \(d\) contribution (B) is \(\ll_* H S\sqrt R\). Thus (A) bounds the entire artificial-origin piece at fixed \(u\) by \(O_*(H^2R^2S^2)\), also with the exact raw coprime-pair or shared-prime gate.

Multiply by \(L_u/u\) in the exact all-additive mean. Its sum over \(u\asymp N\) is bounded by \(O_*(P H^2R^2 S^2)\), giving ratio \(R S^2/(N V^2)\le V/(N\rho)\) to \(\mathfrak B\). With the same normalization of 643c98cf §1 this contributes
\[
              \frac{H}{\sqrt{F N}\,\rho^{5/2}}
                      \ll A^{-.0061325+o(1)} .
\]
Indeed \(h-(f+n)/2=2q-p/2-1\) on the exact frame of 4c805874. This result pays the \(u\mid v_y\) axis in the stated affine chart, with the unit part subsumed by the familiar complete mean and the artificial origin proved separately. The genuine \(u\nmid v_y\) CRT character \(e_u(z_e v_y\bar q)\) remains. No additive-axis statement here deletes any of the signed terms after the later true-unit Selberg expansion.

[Exact finite checker](check_first_box_type_i_affine_axis.py): ordinary CRT/coset shifts, additive mean support, raw factor assignment, nonzero peak recovery, and rational endpoint powers. Run \(\texttt{python -B collab/dot/check_first_box_type_i_affine_axis.py}\).
