# Composite left modulus: induced conductors in the genuine physical Q spike

This extends [the prime-d physical Q-spike proof](FirstBoxFactoredEllLowH1CleanLinkedRestoredPhysicalQPrimeD.md) to **arbitrary genuine composite \(d=q_0=w\)** in the same original \(A^{.2899}\le B\le A^{.2903}\) clean additive, unit-eta, high \(E\asymp hS^3/U\), dominant \(U,C\), Dirichlet-GRH comparison. Work on the **whole one-fixed-zero restoration term** at \(J_1\ge L A^{-.0100}\) and its whole smooth linked n, no angular or content cut. The two large conductor/divisor-tag pieces have original linear maximum \(-.00849\); the worst remaining sieve exponent is \(-.0086175\). Together with the same whole harmonic-Q and real errors this gives a strict whole one-fixed-zero estimate. No all-four-active claim follows.

The exact physical \(Q\mid Z\) branch, its genuine three independent angular sums on the all-angle input, the \(Z/Q\)-Poisson, the true integer \(\mathcal B_*=\sum_i k_i(P/p_i)=vy\ne0\), and the smooth separation in the missing role \(Q/S\) and the real \(T'/d\) are precisely those of §§1–2 of the prime-d proof, before any d specialization. These steps require only that d be a unit at every right prime (true since all right primes exceed d) and the individual \(U_d\) FFTs, not that d be prime. Retain both \((v,dP)=1\) and \((y,d)=1\) in the actual packet. Its left phase is
\[
             e_d(\nu x),\qquad x=v A'h\,\overline{be z_{\rm L} P Q}\in U_d,
\]
with the same actual smooth nonzero \(\nu\) profile \(w_d(\nu)\) of width \(J_0\), the usual real modes, and genuine left units. In particular \(\nu\) need **not** be a d-unit here. The inherited physical absolute scale after \(\mathcal B_*\) divisor compression is \(W S^4 K_{\rm act} J_0\) before the other common left factors, and its original linear comparison allowance is
\[
                      B_*=\frac{\sqrt{SK}}{b^{3/2}g^2\sqrt B}\sqrt{\frac L{J_1}} .
 \tag{1}
\]
In formulas below the original \(b\) is not a character conductor tag.

## 1. Exact conductor projectors and a large-divisor payment before Gauss expansion

For \(f\mid d\) write \(c=d/f\), and project the additive function \(e_d(\nu x)\) on \(U_d\) onto the characters whose exact primitive conductor is f. Denote this true finite coefficient by \(\mathfrak P_{f,d}(\nu,x)\). It has the uniform pointwise bound
\[
                  |\mathfrak P_{f,d}(\nu,x)|\ll_* (\nu,c)/c.
 \tag{2}
\]
In fact CRT factors the projector over \(p^e\Vert d\); the unit scaling in the local additive input does not change its p-adic valuation. If the local conductor is \(p^a\) with \(a\ge1\), the projection is the difference between the means onto the quotient levels \(p^a\) and \(p^{a-1}\). For \(a\ge1\) the mean at level \(p^a\) is the original \(e_{p^e}(\nu x)\) times \(1_{p^{e-a}\mid\nu}\), by summing \(x+p^a j\). If \(a=1\) the lower mean is the full unit Ramanujan \(c_{p^e}(\nu)/\varphi(p^e)\), also supported on \(p^{e-1}\mid\nu\); if \(a\ge2\) its support is a subset of the upper one's. Thus for \(a\ge1\) the bound is \(2\,1_{p^{e-a}\mid\nu}\). For \(a=0\) the unit mean is bounded by \(\frac{p}{p-1}(\nu,p^e)/p^e\), including the case \(\nu\) is a true multiple of \(p^e\). Multiplying gives (2) at every \(x\in U_d\), without a squarefree assumption. At the prime 2 with trivial first quotient, the corresponding difference is zero, still obeying the bound.

Since \(\nu\ne0\), the actual smooth signed \(\nu\) list gives \(\sum_\nu |w_d(\nu)|(\nu,c)/c\ll_*J_0/c\) by the divisor sum and the ordinary nonzero-integer endpoint. For fixed c the number of genuine d multiples is \(O_*(W/c)\), with no assumption on the factorization of f. Therefore summing \(c\ge C_*:=A^{.1900}\) by (2) costs raw \(O_*(1/C_*)\) against (1), before any extension in the v or y arithmetic. This includes the global principal \(f=1\), since \(d\asymp W>C_*\); we do not apply a no-pole Mellin argument to that character.

For \(c<C_*\) open the actual y-unit condition by the precise disjoint allocation
\[
 1_{(y,d)=1}=\sum_{\substack{s_c\mid c,\ s_f\mid f\\(s_f,c)=1\\s_c s_f\mid y}}
                      \mu(s_c)\mu(s_f).
 \tag{3}
\]
All squarefree divisors of \(cf\) are covered exactly once even with common primes of c and f, since any prime in c is assigned to \(s_c\). For large \(s_f\ge S_*:=A^{.1900}\) keep the actual v-unit support and apply the same pointwise projector (2), now on the exact terms of (3). At fixed genuine \(P,\mathbf k\), the nonzero \(\mathcal B_*\) gives divisor-many \(y,v\); hence \(s_c,s_f\) are divisor-many choices inside the nonzero y. At fixed c and \(s_f\mid y\) the number of f with \(s_f\mid f\) at \(W/c\) is \(O(W/(c s_f))\) with its true nonzero-multiple endpoint; if the effective window admits no such integer there is no term. The \(\nu\) mean bound above costs \(O_*(J_0/c)\). Summing \(c<C_*\) thus gives raw \(O_*(1/S_*)\). In neither large case was a d-dependent y or v gate dropped inside a character norm. Since the allowance (1) has worst exponent \(+.08651\), both direct bounds are at most \(-.00849\) after the original final square root and original b summation.

## 2. Small exact conductors, actual imprimitive Gauss factors and both sieves

Now \(c<C_*,s_f<S_*\), and \(f\asymp W/c>1\). For a character \(\chi\bmod d\) induced by \(\chi^*\) primitive modulo f, the CRT Gauss identity for the actual additive numerator is
\[
 \tau_d(\bar\chi;\nu)=\tau_f(\bar\chi^*)\!
 \sum_{\substack{b_0\mid c,\ (b_0,f)=1\\t=c/b_0,\ t\mid\nu}}
               \mu(b_0)\bar\chi^*(b_0)\, t\,\chi^*(\nu/t).
 \tag{4}
\]
Indeed extend \(\bar\chi^*\) by zero on its own nonunits, open the remaining unit gate by \(b_0\mid(x,c)\), write \(x=b_0 z\) and \(z=z_0+f j\bmod ft\). The j-sum gives \(t\mid\nu\) with factor t, and primitive Gauss at f gives (4), including a genuine \(\nu/t\) nonunit by vanishing of the primitive character. The unit x itself separates out as \(\chi(x)=\chi^*(x)\) on the actual original x input. Thus there is no need to pretend \(c\) and f are coprime.

Each fixed \(c,b_0\) term now has \(\nu=t \nu_1\) on the actual signed nonzero line, and \(\nu_1\) length \(\ll_*J_0/t\) (any super-effective t tail is negligible). The ordinary smooth GRH Mellin argument from the prime-d note, now at the true primitive f, bounds this actual character sum by \(O_*(\sqrt{J_0/t})\). The matched normalization is \(\sqrt f\,t/\varphi(d)\), where the \(t\) is from (4), not an Euler factor or a count of characters. Thus the full coefficient is at most
\[
           O_*(\sqrt{J_0/W}\,b_0^{-1/2})
          \ll_* O_*(\sqrt{J_0/W}\,\min(1,\sqrt{J_0/c})).
 \tag{5}
\]
The various \(b_0|c\) choices are divisor-many. The fixed left arithmetic unit factor in x is harmless; the original d-specific left gates can stay on this coefficient. Apart from (5), no right sequence is allowed to depend on the varying f.

The original v-unit at d becomes the \(\chi^*(v)\) support at f times \(1_{(v,c)=1}\), which is opened by \(r\mid c,\ r\mid v\). At fixed r use \(v=r v_1\) with its original sign; if \((r,f)>1\) that character term is exactly zero, otherwise \(\chi^*(r)\) is a bounded scalar on (5). There is thus no additional moving unit constraint in the v-sequence, and no extension of v to a nonunit inside an unexpanded inverse phase. Keep the other fixed genuine \((v,P)=1,\ y\ne0,\ s_c s_f\mid y,\ \mathcal B_*=vy\) conditions. The same real Fourier separation at actual \(Q/S,T'/d\) as in the prime-d proof gives one common Q sequence and one common \(v_1\) sequence in both character sums, with the same real \(Z_*=1+L/J_1\) cost, independent of f. It is legitimate to drop the \(r\)-restriction in a positive estimate of that sequence's energy; \(|v_1|\ll_*\mathcal L/r\le\mathcal L\), not a new integer aperture.

For each fixed \(c,b_0,r,s_c,s_f\) take Cauchy over the **same primitive f and character \(\chi^*\)** in the two expressions. The moduli \(f\asymp W/c\) are actual multiples of \(s_f\) by (3). The restricted primitive multiplicative large sieve at lengths \(N\) has
\[
                       N+\frac{W^2}{c^2 s_f}
 \tag{6}
\]
as its factor. To verify (6), use primitive Gauss expansion for the character sum and Bessel over the full multiplicative unit group at fixed f: with the usual \(f/\varphi(f)\) weight, the primitive sum of squares is at most the sum of the additive squares at \(x/f,\ x\in U_f\). Distinct such reduced fractions with denominators multiples of \(s_f\) have circle separation at least \(\gg c^2s_f/W^2\), since the difference denominator divides \(\operatorname{lcm}(f,f')\le O(W^2/(c^2s_f))\). Ordinary additive large sieve gives (6). The optional larger set of all moduli in this class is used only inside these two positive squares. Their actual \(N\)'s are \(O(S)\) for Q, and \(O_*(\mathcal L/r)\le O_*(\mathcal L)\) for \(v_1\). The usual weighted normalization from primitive Gauss is already sufficient; no extra local density of primitive chars is assumed. All restrictions such as \((b_0,f)=1\), true \(v/P\) units, and \((s_f,c)=1\) have either been placed on the fixed common coefficient or are safely weakened only in (6).

## 3. Refined true digit energy under the fixed y-divisor

For \(s=s_c s_f\) the positive energy estimate of the original \(D_P(v)\) with \(s\mid y\) satisfies
\[
 \sum_{P,v}|D_{P,s}(v)|^2
 \ll_* S^3 K_{\rm act}\left(\frac1s+\frac1K\right)
     +\frac{S Y K_{\rm act}H_1^2}{s}(1+Y/S)^3.
 \tag{7}
\]
Here \(s\) is held fixed before either sieve; any r or smaller v mask can be omitted in the positive coefficient-square bound. To verify the off-diagonal part of (7), use the exact \(t_i=(u'k_i-u k_i')/p_i,\ \sum_i t_i=0\) argument of the prime-d note. Now \(g_y=(y,y')\) is a nonzero multiple of s. In the all-nonzero t case the same \(\sum_{g_y}Y/g_y\) loses only a logarithm and gains exactly \(1/s\); in the one-zero and two-nonzero t case the original upper limit \(g_y\ll_*Y H_1/S\) has \(O_*(Y H_1/(S s))\) genuine nonzero multiples, with no +1 when its effective interval is subunit. The prime count when the zero slot also has both digits zero is unchanged: that true prime divides \(g_y\) and is recovered divisor-wise. The off-diagonal bound thus holds without an independence approximation.

For the proportional case all \(t_i=0\), choose the genuine active tuple and \(\mathbf k\) with \(\mathcal B_*\ne0\), then use the signed divisor readback of v and y. The other \(\mathbf k'\) is proportional, with multiplicity bounded by the actual gcd as in the prime-d proof. If all three original digits are nonzero, control that gcd by a pair outside one fixed slot whose width is maximal. At fixed other two primal digits, \(s\mid y\) implies \(s\mid\mathcal B_*\), hence the digit in the remaining slot lies in **one residue class modulo s**, as \((s,P)=1\). This last condition is automatic on the actual family since \(s\mid d\) and the prime factors of P all exceed d. Its count is \(O(1+K_{\max}/s)\). The same gcd sum on the two other dyadic nonzero digit sizes absorbs the proportional multiplicity, giving \(O_*(K_{\rm act}(1/K+1/s))\). With an original zero digit there can be only one, from \(|y|\ll_*Y\ll S^2\) and the true \((v,P)=1\); the slot held zero already saves \(1/K\) in the unconditional proportional bound. This proves (7), including the two endpoints and signed labels.

## 4. Tag summation, ordinary sieve floors, and original normalization

Write \(\alpha=S/W^2,\ \beta_0=\mathcal L/W^2\) (so \(\alpha\le\beta_0\)), \(D_0=\mathcal L/K_{\rm act}\), and \(E_0=Z_*^2(1+Y/S)^3\). Dividing (7) by its common \(S^3 K_{\rm act}^2/\mathcal L\) scale gives \(O_*(E_0/s_f+D_0(1/s_f+1/K))\), using \(s\ge s_f\) and \(\mathcal L Y\asymp S^3/J_1\). The large-sieve product in (6), relative to the old two \(W\) factors, has upper bound
\[
 F_{c,s_f}
 =\sqrt{\left(\alpha+\frac1{c^2s_f}\right)
        \left(\beta_0+\frac1{c^2s_f}\right)}
 \ll \frac1{c^2s_f}+\frac{\sqrt{\beta_0}}{c\sqrt{s_f}}+\sqrt{\alpha\beta_0}.
\]
The number of divisor tags \(b_0,r,s_c\mid c\) costs only subpower at each c. The coefficient in (5) relative to the old \(\sqrt{J_0/W}\) is at most \(w(c)=\min(1,\sqrt{J_0/c})\), with effective subpower tail losses. In the first two terms of \(F_{c,s_f}\) use \(w(c)\le1\) and the convergent or harmonic c sums. In its constant floor use \(\sum_{c<C_*}w(c)\ll_*\sqrt{C_* J_0}\), since the actual \(J_0\ll_*N/(PG)\) is of exponent at most .027835. The s sums are ordinary \(\sum s^{-3/2},\sum s^{-1},\sum_{s<S_*}s^{-1/2}\) (and \(S_*\) for the constant part of the diagonal). Thus the total raw result relative to the old (1) absolute marked mass is at most
\[
 O_*\!\left(Z_*\sqrt{\frac{W}{S J_0\mathcal L}}\right)
 \left[
 \sqrt{E_0+D_0}\left(1+\sqrt{\alpha\beta_0}\sqrt{C_* S_* J_0}\right)
   +\sqrt{\frac{D_0}{K}}\left(
          1+\sqrt{\beta_0 S_*}+\sqrt{\alpha\beta_0}\sqrt{C_* J_0}\,S_*
                        \right)
 \right].
 \tag{8}
\]
In particular the finite interval sieve floors remain; they have not been discarded at small \(W/c\). This formula uses the original z/ν left profiles and the same energy after summation in active tuples, as in (3) of the prime-d proof. All multiplicative decompositions and the \(b_0,c,r,s\) sums have been taken in the marked mass before the final original square root. The exterior original harmonic b weight is unchanged. The \(J_0^{1/2}\) in the last c sum is accompanied by the genuine \(J_0^{-1/2}\) raw factor already present in (8); for other terms one may conservatively use \(J_0\ge1\) in the effective nonzero-\(\nu\) problem.

Here are the exact worst **linear** logarithmic exponents after taking that last square root and multiplying by \(B_*\), with \(C_*=S_*=A^{.1900}\), \(\lambda\le .0100\):
\[
\begin{array}{c|r}
 \text{ordinary nonzero-t energy}&-.0086175\\
 \text{ordinary proportional energy}&-.027414375\\
 \text{constant sieve floor, nonzero-t}&-.01636625\\
 \text{constant sieve floor, proportional }s_f^{-1/2}&-.0297025\\
 \text{constant sieve floor, proportional }K^{-1/2}&-.019725625\\
 \text{mixed sieve floor, proportional }K^{-1/2}&-.044796875 .
\end{array}
\]
A baseline proportional \(D_0/K\) term is bounded by the earlier \(D_0\) term. These are computed over the original corners for \(S,N,PS,K,B,b,g,h,J_1/L\), using \(Z_*^2\) in \(E_0\) and the full \(Z_*\) real-mode loss in raw mass. All are strict against \(-.0054\), as are the two large-divisor bounds \(-.00849\). Thus the physical Q spike for the **whole** one-fixed-zero reconstruction is paid at every admissible composite d, including nonsquarefree overlap in f and c. Adding the already checked all-angle harmonic arm and small j/arch errors (which did not assume prime d) proves the stated whole component in this clean near-W comparison. It does not bound arbitrary selected angular or physical cross terms inherited from other comparisons.
