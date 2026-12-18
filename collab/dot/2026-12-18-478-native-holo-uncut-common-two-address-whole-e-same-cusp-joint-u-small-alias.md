# #478 clean same-cusp natural dyad: joint geometric-u Poisson and its small true alias

Start from the clean natural-dual geometric sum and the exact **two integer Poissons** in \(n'\) and \(\ell\) of [the h-only chart](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-h-square-lambda-matched.md), but **before** its positive h-square. Keep the original weight \(\widehat{\mathcal W}(hS/C)\) on literal \(h\ne0\) and all original prime factors and signed real modes. Work on an actual \(u\asymp U_0=U/X\) dyad with \(0<X\ll1\) or bounded transition, \(U=J_0/G\), in the original clean \(e=d=\delta=b=1\) holomorphic natural dual. The proof below applies on polynomial original dyads, in particular the live \(A^{-.083}\ll X\ll1\). No Fourier mask from the h-squares is transferred.

We restrict the exact two-Poisson source by
\[
 (A,u)=1,\qquad |J|\asymp S U_0,\qquad
 (J,C)=1,\qquad (N_0N_1,C)=1,\qquad (N_0,N_1)=1,
 \tag{1}
\]
where \(D=rt_1,\ P=st_2,\ C=rs,\ B=t_1t_2,\ L=BC\), \(H_1=H_0+u k\), and \(N_i=(H_iJ-A)/u\). These are real or arithmetic restrictions in this exact source **prior to the new u-Poisson**; no estimate is asserted here for the complementary source. The two neutral prime gates \(t_1\mid N_0,\ t_2\mid N_1\) and every actual prime weight remain in place. The result is a strict signed bound for the **new** small aliases \(|\xi|\le A^{.070000}\) after the exact u completion, with the four terms of its local r/s unit expansion combined or estimated separately. Larger aliases are not estimated.

## 1. Exact u row with both true neutral weights

Use \(N_0,N_1,k\) as labels, with
\[
 kJ=N_1-N_0,\qquad H_0=(A+uN_0)/J,\qquad H_1=H_0+u k.
\]
Here \(k\ne0\) is the original signed \(O_*(G)\) digit. The two neutral gates separate exactly on \(N_0,N_1\); there is no smooth replacement of either prime weight. The integrality condition on \(H_0\) is \(u\equiv u_0=-A\overline{N_0}\pmod{|J|}\), since \((N_0,N_1)=1\) gives \((N_0,J)=1\). On the original \((A,u)=1\) gate, this integrality implies both \(H_0,J\) units at u, using \(H_0J\equiv A\bmod u\), and \(H_1\equiv H_0\bmod u\). At the neutral primes the actual \(H_iJ\equiv A\bmod t_i\) gives local units. Thus, with \((u,L)=1\) and the passing digit units at r,s, reverse CRT gives the same unique original \(y\bmod Lu\). This is an exact relabelling of (1), not a broadened arithmetic rectangle.

At p=r for i=0, p=s for i=1, the true digit address \(b=(J-A\bar y)/u\bmod C\) obeys
\[
 b_p=N_i\bar H_i=\frac{J}{u+A\overline{N_i}}\pmod p.
\]
The pole \(u=-A\overline{N_i}\bmod p\) is excluded by the original unit \(H_i\); the local residue \(u=0\bmod p\) is also excluded. These are distinct under (1) and \((A,L)=1\).

Extract \(S/(G^2 U U_0)\) from the original \(U^{-1}\cdot S/(G^2 u)\); the smooth test \(W(u/U_0)\) includes the exact factor \(U_0/u\) and all other actual real factors except the common h weight. For fixed exterior labels substitution for \(H_0\) does not create a rapidly varying u test: \(H_0/(Gu)=A/(G u J)+N_0/(GJ)\), the first term is \(O_*(X^2)\) on (1), and \(J/(S u)=O_*(1)\) on this dyad. The actual arch and its fixed-order derivatives have the bound \(O_*(\min(1,X))\) inherited from the two-Poisson chart. The corresponding rapid original tails in k and in \(N_i/(G S U_0)\) may be summed in the \(\xi\)-bounded comparison by arbitrary fixed decay in the real Fourier hats. In particular the true \(N_i\) length for the endpoint count below is \(O_*(G S U_0)\). Any auxiliary real-mode amplitude remains bounded in these uniform estimates.

Handle \((u,A t_1t_2)=1\) by the exact detector
\[
 \sum_{d\mid A t_1t_2}\frac{\mu(d)}{d}\sum_{a\bmod d}e(a u/d).
 \tag{2}
\]
This changes only the real dual hat and explicitly keeps prime powers in \(A\); it does not replace an inverse modulo \(C\) by one depending on \(d\). At r,s keep the exact local exclusion of \(u=0\) in the local sums.

For each arm \((d,a)\) in (2), Poisson in u at the true period \(|J|C\), with \(\xi\) the **signed** Fourier alias in the convention \(e(\xi u/(JC))\). Equivalently use the positive period and replace its integer frequency by \(\operatorname{sgn}(J)\xi\). This gives scalar \(U_0/(|J|C)\), real hat at \(U_0(\xi/(JC)-a/d)\), and J-phase \(e_J(-\xi A\overline{C N_0})\). At \(p\mid C\) the local sum is
\[
 \mathcal K_p
 =\sum_{\substack{w\bmod p\\ w\ne0,-\alpha_p}}
 e_p\left(d_p w+\frac{h c_p J}{w+\alpha_p}\right)
 =e_p(-d_p\alpha_p)S_p\left(\xi c_p,h c_p\right)
                 -e_p(h c_p J/\alpha_p),
 \tag{3}
\]
with \(c_p=\overline{C/p}\), \(d_p=\xi\overline{J(C/p)}\), \(\alpha_p=A\overline{N_i}\). Here \(S_p(a,b)=\sum_{v\ne0}e_p(a v+b/v)\). Indeed shift \(w+\alpha_p\), then dilate it by the p-unit J; removed \(w=0\) contributes exactly the second term with negative sign. The actual two local unit subtractions give the product of these two-term expressions. This proof uses (1), so does not apply when N_i or J is a nonunit at a digit prime.

In the both-complete arm the product of the two Kloosterman factors is \(S_C(\xi,h)\), independent of \(N_0,N_1,J\). The three remaining modular phases are exactly
\[
 e_J(-\xi A\overline{C N_0})\,
 e_r(-\xi A\overline{s J N_0})\,
 e_s(-\xi A\overline{r J N_1})
 = e_{sN_0}(\xi A k\,\overline{r N_1})\,
    e\!\left(-\frac{\xi A}{J C N_0}\right).
 \tag{4}
\]
For the identity combine J and r first, then apply ordinary reciprocity to the inverse of \(sN_0\) at \(Jr\). Split the new modulus \(s N_0\); at s use \(\bar N_0-\bar N_1=kJ\overline{N_0N_1}\). At \(N_0\) use \(\bar J=k\bar N_1\) from \(N_1-N_0=kJ\). All inverses exist under (1). Signed J,N_0 are allowed by \(e_q(x)=e(x/q)\) and the signed reciprocity identity. The bound below does not need to estimate the oscillation of (4), but that phase is retained in the exact completed formula. In particular the real Fourier shift in (2) does not alter (3) or (4).

## 2. An actual prime-average bound for the complete local h-column

Let \(\mathcal I_C(\xi)=\sum_{h\ne0}\widehat{\mathcal W}(hS/C)\,S_C(\xi,h)\). The literal common \(\mathcal W\) is the original fixed Schwartz band-limited construction. By exact h-Poisson
\[
 \mathcal I_C(\xi)=\frac CS\!
 \sum_{\substack{t\in\mathbb Z\\(t,C)=1}}\mathcal W(t/S)e_C(\xi\bar t)
                   -\widehat{\mathcal W}(0)c_C(\xi),
 \tag{5}
\]
where \(c_C\) is the Ramanujan sum. The minus term is the originally excluded literal \(h=0\), not an artificial p-axis deletion. For nonzero \(|\xi|\le A^{.070000}\ll r,s\) it is \(O_*(1)\); at \(\xi=0\) the original \(h\ne0\) expression is better, see below.

For any fixed nonzero \(\xi\) in this band, put \(T_c(\xi)=\sum_{(t,c)=1}\mathcal W(t/S)e_c(\xi\bar t)\). Then
\[
                  \sum_{c\asymp S^2}|T_c(\xi)|^2\ll_*S^3.
 \tag{6}
\]
Here c is **all** positive integers in a common smooth enlargement. To check (6), truncate the two Schwartz t weights after retaining an arbitrarily small subpower enlargement \(1\le |t|,|t'|\ll_*S\). For \(t=t'\) the contribution is \(O_*(S^3)\). For \(t\ne t'\), put \(g_0=(|t|,|t'|)\), \(q=|tt'|/g_0\), \(\eta=\operatorname{sgn}(tt')(t-t')/g_0\). Reciprocal phases are
\[
 e_c(\xi(\bar t-\bar t')) =
 e_q(\xi\eta\,\bar c)\,e\!\left(\frac{\xi(1/t-1/t')}{c}\right)
 \quad ((c,tt')=1).
\]
The last phase is smooth on the c dyad with bounded fixed derivatives in \(c/S^2\), uniformly for the claimed \(\xi\) range and signed nonzero t,t'. Complete the smooth c sum modulo q. By Weil, \((\eta,|t/g_0|\,|t'/g_0|)=1\), and the real length \(S^2\), its absolute value is
\[
 \ll_* (S^2/q+1)\sqrt{qg_0}\sqrt{(\xi,q)}
 \ll_* \frac{S^2 g_0}{\sqrt{|tt'|}}\sqrt{(\xi,q)}.
\]
Writing \(|t|=g_0 x,\ |t'|=g_0 y\), one has
\(\sqrt{(\xi,q)}\le(\xi,g_0)(\xi,x)^{1/2}(\xi,y)^{1/2}\).
The elementary divisor sum
\(\sum_{1\le x\le Z}(\xi,x)^{1/2}/\sqrt{x}\ll_*\sqrt Z\)
and \(\sum_{g_0\ll_* S}(\xi,g_0)/g_0\ll_*1\) follow by splitting divisors of the fixed nonzero \(\xi\) and keeping the harmonic sums. Their insertion gives \(O_*(S^3)\) off diagonal. Signed and opposite t,t' use the same proof; no divisor of their zero difference is taken. This establishes (6) with arbitrary small fixed power losses.

The actual prime pair r,s may now be summed in the **positive** \(|T_C|^2\): each \(C=rs\) has at most two ordered true pairs, so the all-c majorant is legitimate even with bounded original tuple weights. Cauchy and \(C/S\asymp S\) give
\[
              S^{-2}\sum_{\text{true }r,s}|\mathcal I_C(\xi)|
                       \ll_* S^{3/2}.
 \tag{7}
\]
In each local subtraction arm of (3) with at least one deleted \(u=0\) residue, use the original \(h\) sum (\(O_*(S)\) terms). Each subtraction has modulus one and at most one Kl remains, of size \(O(\sqrt S)\) since literal \(h\ne0\) is a unit at both primes and \(0<|\xi|\ll r,s\). So that same \(S^{3/2}\) bound holds pointwise for all three such arms. For \(\xi=0\), the complete Kl factors of (3) are Ramanujan sums of a nonzero h at their own prime, hence absolute value one, as is each subtraction. All four \(\xi=0\) h sums are \(O_*(S)\). This accounts for both genuine local exclusions and the actual zero alias, without estimating a generic nonunit digit-prime frequency.

## 3. Exact scales and strict bound

For each fixed k, t1,t2, count actual \(|N_0|,|N_1|\ll_*G S U_0\), \(N_i\equiv0\bmod t_i\), \(N_1\equiv N_0\bmod k\). There are \(O_*(G U_0)\) \(N_0\) values; given one, \(t_2\) is a unit at the genuine \(|k|\ll_*G\) and there are at most \(O_*(1+G U_0/|k|)\) \(N_1\) values. Here \(G U_0\gg |k|\), so the \(+1\) is absorbed uniformly. Thus the total over nonzero k is \(O_*(G^2U_0^2)\), with the harmonic k sum included. All actual arithmetic restrictions in (1) may be kept, or dropped **for this absolute endpoint upper bound only**. No assumption on distribution of prime divisor carriers is used.

The exact joint prefactor from Section 1 is \(S/(G^2 U U_0)\cdot U_0/(|J|C)\ll 1/(G^2 U U_0 S^2)\), before the actual two-neutral and two-digit prime averages. This is a linear comparison; there is no additional h-Cauchy or old u-square factor. The \((d,a)\) sum is bounded absolutely with its actual \(1/d\) in (2), costing only \(\tau(A t_1t_2)\ll_*\!1\). The original/Poisson arch bound \(\min(1,X)\) yields \(\min(1,X)U_0/U\le1\); no assumption \(X\asymp1\) is required for this conversion. Apply (7) to the both-complete arm and the above pointwise bounds to the other three arms. Together the new true signed band \(0\le|\xi|\le A^{.070000}\) costs
\[
                   O_*\left(S^{-1}+A^{.070000} S^{-1/2}\right).
\]
The worst native exponent is \(-.0038225\) before small common losses, from \(\sigma\ge .147645\). This is a signed alias component only after the exact new Poisson and additive unit detection. The center of the real hat can depend on \(a/d\) in (2); the assertion selects the actual integer alias \(\xi\), not a shifted-frequency or physical-u region. The ordinary large aliases, the initial nonunit/small-J configurations excluded in (1), and generic signed natural transition remain open.

[Finite joint CRT, both-unit detector, reciprocity and exact scale checks](check_478_uncut_common_two_address_whole_e_same_cusp_joint_u_small_alias.py).
