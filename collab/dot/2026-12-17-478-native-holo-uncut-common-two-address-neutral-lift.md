# #478 balanced address energy: the lifted neutral progression and its genuine zero mode

This extends [the balanced finite-projective neutral-zero calculation](2026-12-17-478-native-holo-uncut-common-two-address-neutral-zero.md), at its same actual smooth arch and address dyads, to the other true inverse/forward Hecke labels \(\delta,b\) with \(\delta b<A^{.002000}\), adjacent J gcds, and k sharing \(A_b=A/(\delta b)\). Keep the original weight-two unit-physical-b, formal physical \(d=E=1\), original Hecke-divisor-one and trivial-terminal/no-auxiliary scope, same widened projective finite-root integer-h expansion, both actual neutral prime tags and all unchanged real modes. In the following canonical lifted Fourier chart, the **neutral zero mode** is small:
* if the genuine projective lift factor \(\delta(J,J')>1\), this holds for the whole actual nonzero digit h aperture;
* if \(\delta(J,J')=1\), it holds for \(0<|h|\le A^{.006000}\) by the same signed Kloosterman-fraction argument as before, now with all true b and k.

The statement does not pay the shifted neutral nonzero modes, and zero mode always refers to the exact canonical lift defined below, not to a relabeling of the earlier untwisted progression.

## 1. Exact finite-root lift, including signed J and common divisors

Write \(g_0=(|J|,|J'|)\), \(J=g_0J_1\), \(J'=g_0J_1'\) with both signs allowed. The exact address equation \(J W'-J' W=k A_b\) gives \(g_0\mid kA_b\). Because each true digit/neutral prime is coprime to \(A\), and \(0<|k|\ll G\ll S\), they are all coprime to \(g_0\). Set \(D_\chi=\delta g_0\), also a unit at each true prime. For digit primes \(r,s\) keep finite roots \(-b W/(\delta J)\pmod r,\ -b W'/(\delta J')\pmod s\), so \((J,r)=(J',s)=1\). Let \(v\) be any integral lift of the true \(h x_0\pmod{rs}\). Then
\[
 z=(v\delta J+h b W)/r,\quad z'=(v\delta J'+h b W')/s,\qquad
 sJ_1 z'-rJ_1' z=h b k A_b/g_0 .
\]
Thus \(z\equiv z_0\pmod{sJ_1}\) for the unique inverse class
\(z_0\equiv-(h b k A_b/g_0)\overline{rJ_1'}\pmod{s|J_1|}\). The inverse exists because \((J_1,J_1')=1\) and the true finite-root conditions. Also \(J_1\mid (h b W-rz_0)\) exactly, by the determinant reduced modulo \(J_1\) and \(J_1 W'-J_1'W=kA_b/g_0\).

Use the unique centred residue \(\beta\in[-D_\chi/2,D_\chi/2)\) inverse to \(rs\bmod D_\chi\), with \(\beta=0\) at \(D_\chi=1\), and \(L_\beta=(1-rs\beta)/D_\chi\in\mathbb Z\). Writing \(z=z_0+sJ_1 t\), the actual integer-v constraint is
\(t\equiv \beta(hb W-rz_0)/J_1\bmod D_\chi\).
This yields the exact phase, with signed moduli interpreted as \(e(x/m)\):
\[
 e_{rs}(v)=
 e_{sJ_1}(L_\beta z_0)\,
 e\!\left(\frac{h b W}{\delta J}
                    \left(\beta-\frac1{rs}\right)\right).
\]
The first factor is independent of W. This uses neither \((g_0,J_1)=1\) nor invertibility of a denominator sharing J; changing the representative \(z_0\) does not change the phase.

## 2. Exact neutral one-class progression at possibly nonunit k

The original common gcd satisfies \((h_2,W)\mid A_b\). Open it directly as \(\sum_{d\mid A_b,\ d\mid h_2,\ d\mid W}\mu(d)\), with no condition \((d,k)=1\); this d is an internal arithmetic divisor, not physical d. Set \(W=d t_1 f\) and \(h_2=d h_{20}\). Then \(h_{20}=(A_b/d+\varkappa t_1 f)/J\). The exact original h₂ integrality and second neutral \(t_2\mid W'\) are equivalent to
\[
 A_b/d+\varkappa t_1 f\equiv0\pmod{|J|},\qquad
 J't_1 f+k A_b/d\equiv0\pmod{t_2|J|}.
\]
Indeed \(W'=d(t_1 f+k h_{20})\) and d is a true neutral-prime unit; one multiplies the second condition by J without dividing modulo \(t_2\). All J′ and \(\varkappa\) labels still satisfy \(J'-J=k\varkappa\). Conversely these two congruences reconstruct exactly the genuine h₂ and integer \(W'\), so they include the actual strong k condition even when \((k,A_b)>1\).

The true neutral tags impose \(t_1\nmid J,t_2\nmid J'\) (reduce \(h_2J-\varkappa W=A_b\) at the prime of that address); \(t_1,t_2\) are distinct via the same optional exact neutral coloring. Thus the solution is empty or one progression \(f_0\bmod Q\),
\[
 Q=\operatorname{lcm}\!\left(
       |J|/(|J|,|\varkappa|),\ t_2|J|/g_0
       \right).
\]
This follows by solving each genuine linear congruence then using the ordinary compatibility of their two residue classes. In particular \(Q\ge t_2|J|/g_0\). This is the actual smooth neutral f progression; no Poisson parameter is postulated on a vanished or enlarged residue class.

## 3. Nonstationary neutral zero when \(D_\chi>1\)

The remaining dimensionless real test in the same balanced dyads has all fixed normalized derivatives as in the parent calculation, now with \(W_0^2\asymp A_bGS\) from the true \(Z\asymp1,X_1\asymp S^3,X_2\asymp GS^2\). The formulas \(W'=(J'W+kA_b)/J\), \(h_2=A_b/J+\varkappa W/J\) give the same derivative scales. Keep the explicit extra linear phase of §1 outside these real derivatives. For \(D_\chi>1\) the exact \(|\beta|\ge1\) and \(|J|\asymp W_0/S\) give, on the f integration scale \(W_0/(dt_1)\),
\[
 \left|\frac{h b W_0}{\delta J}
                 \left(\beta-\frac1{rs}\right)\right|
              \gg |h| b S/\delta .
\]
Poisson in the simultaneous f class, with this genuine phase inside the real Fourier transform, makes its \(\ell=0\) integral nonstationary. Repeated integration by parts gives
\[
 \big|I_0\big|\ll_j \frac{W_0}{d\,t_1 Q}
                 (1+|h|bS/\delta)^{-j}.
\]
The actual prefactor is \(\ll_* g_0/(d S)\), but even a crude raw polynomial envelope suffices. To be explicit, \(S\le A^{.148}\), \(W_0\ll_* A^{.589}\), \(J_0=W_0/S\ll_* A^{.442}\), and \(|h|\ll S\). The four actual prime choices, two J labels, h, and the zero prefactor (even bounded just by \(W_0\)) together cost at most \(A^{.592+.884+.148+.589+o(1)}\); d, the true Hecke tags and all ordinary divisor multiplicities are subpower, and the actual k average has bounded harmonic mass. The digit Fourier \(S/(rs)\) is no larger than 1 here. Thus \(A^{3+o(1)}\) is a conservative raw bound before the decay. Since \(h\ne0\), \(b\ge1,\ \delta<A^{.002000}\), the true \(bS/\delta\ge A^{.145645+o(1)}\). Forty integrations give \(O_*(A^{-2.8})\) raw, more than sufficient even Cauchy-paired with the other full trivial energy. This pays the genuine zero arm with the canonical \(\beta\) **throughout** its whole nonzero digit h aperture.

In contrast the actual neutral nonzero frequencies see their centre shifted by
\[
       Q\, d t_1\,\frac{h b}{\delta J}
                              \left(\beta-\frac1{rs}\right)
\]
with the actual Fourier width \(Q\,d t_1/W_0\) (up to the usual Schwartz allowances). Capturing modes near this shifted value is not a consequence of the zero-mode estimate. In particular the zero statement is not asserted for a different representative of \(\beta\) followed by a compensating relabel of \(\ell\).

## 4. \(D_\chi=1\), all true b and arbitrary k gcd with A

Now \(\delta=1,\ g_0=1\). Since \(J'\equiv J(k)\), \((J,J')=1\) implies \((J,k)=1\); reducing the second neutral congruence modulo J gives the first one automatically. Thus one recovers precisely the single progression modulo \(t_2|J|\) as in the parent, without requiring \((k,A_b)=1\). Moreover the canonical digit formula is
\[
        e_{sJ}(-h b k A_b\,\overline{rJ'})
                 e(-h b W/(rsJ)),
\]
with multiplier \(\pm h b k A_b=\pm hk A\) after the signed J conventions. On the intended \(0<|h|\le A^{.006000}\), even with all true \(b<A^{.002000}\), the latter real phase is smooth with bounded normalized derivatives, as \(|h|b/S\ll1\). The same independent true mode separation, exact neutral colors, divisor weight \(1/d\), and residue-class Cauchy therefore give the signed [Pascadi Corollary 4.9](https://arxiv.org/html/2611.34917#S4) bound from the parent on \(n=s|J|,m=r|J'|\). No hard root-mask or f-arch change is used.

Here \(N_*=O(W_0)\) with \(\omega=\log_A W_0=(1-\log_A b+\log_A G+\sigma)/2+o(1)\) and actual scale \(S W_0 B_\varkappa\asymp S A_b\). Compared with the parent's three relative exponent tests, the upper \(\log_A b\le .002000\) adds at most \(2000/24,\ 2000/16,\ 1000\), respectively, in millionth units. The exact maxima are \(-175941/12,\ -217529/32,\ -71153/2\) in those units. Even paired with the other full trivial norm and the conservative .001492 debt this leaves \(-122041/(64\cdot10^6)\). Thus this is the same genuinely signed small-digit-h neutral-zero proof on this extended arithmetic subfamily. Larger h or nonzero neutral modes in this case remain open here.

[Exact signed CRT, simultaneous progression, and exponent checks](check_478_uncut_common_two_address_neutral_lift.py).
