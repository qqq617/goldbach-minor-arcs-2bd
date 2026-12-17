# Low right dual frequencies in a positive contraction of the \(k\)-inside norm

This is a subnorm deletion by a triangle inequality, in an alternate positive contraction of the genuine \(k\)-inside \(\mathcal Q_K\) of 91e84842. The right Fourier projection below is **not** a mask on the previously expanded signed \(\lambda\ne\lambda'\) term. No commutation with that term, the Haar split, or any literal physical cut is asserted.

Write \(V=S/K\) and \(C_0=A^{.0523}\). There is a smooth right Fourier projector, equal to 1 at every centered \(|u\nu|_r\le C_0\) and supported at \(|u\nu|_r\le 2C_0\), whose contribution to the relevant positive subnorm has a strict power saving. Here \(\nu\bmod r\) is the Fourier frequency on the physical \(t\)-coordinate **at the actual right prime \(r\)**, defined below. It is not the common additive lift or the left frequency of the earlier tables.

## 1. The positive comparison receiving the deletion

Start with the whole \(k\)-inside packet, then use positive Cauchy in \(d\) (cost \(F\)) and set \(t=dp\), as in the singleton-projective note bbc8f9a9. At fixed \(u,g,t\), the original \(d,p\) are divisor-many and \(\ell=(u-d)/g\) is recovered. The true \(u\) remain prime, \(u\nmid A,t\), \(0<|g|\ll F<u,r\), and right primes \(r\asymp S\) are original \(A\)-units. The original \(r\nmid p\) is exactly \(r\nmid t\) because \(d<r\). In the resulting positive norm enlarge \(t\) to \(t\asymp NS\) with its unit condition at \(u\).

The inherited real arch and the exact \(e(Ak/(u\ell pr))\) admit the same common bounded-derivative mode separation as in 91e84842; the latter arch scale is \(AK/(NPS^2)\ll_{\log}1\). Work per such fixed mode with the right coefficients and the genuine \(b=k\) cap, supported in a fixed compact nonzero \(b/K\)-band. This leads to the sufficient positive norm
\[
 F \sum_{u,g}\sum_{\substack{t\asymp NS\\(t,u)=1}}
 \left| U_{u,g}(t)\right|^2,\qquad
 U_{u,g}(t)=\sum_{r\asymp S}\beta_r \sum_{b\in\mathbb Z}
       \phi_r(b/K)\,1_{r\nmid t}\,e_{ur}(A g b\,\overline t).
\]
Here \(F\) denotes the Cauchy cost and \(O(F)\) is separately the number of signed \(g\). Bounds are up to divisor/mode losses; a literal interval restriction in \(r\) can be retained with the interval maximum in the regular second/fourth moment input. In particular the fixed right cap family is independent of the moving projective rows after permissible smooth separation. No hard right selection depending on \(b\) is added. The normalization of this sufficient norm is \(P^2F^3S^3=N^2F S^3\). The original inverse phase in this formula is exactly \(e_{ur}(Ag k\overline{dp})\); all positional real phases were separated before this positive contraction.

## 2. Exact local right Fourier projection and the \(b\)-Poisson identity

Split the \(ur\)-phase at \(u\) and \(r\). Expand only the local right function \(1_{r\nmid t}e_r(Agb\overline{u t})\) in the additive Fourier variable \(\nu\bmod r\) of \(t\):
\[
 1_{r\nmid t}e_r(Agb\overline{u t})
       =\frac1r\sum_{\nu\bmod r} S_r(-\nu,Agb\overline u)\,e_r(\nu t),
 \qquad S_r(m,n)=\sum_{y\bmod r}^{*}e_r(my+n\overline y).
\]
Take a fixed smooth \(\chi(s)\), supported in \(|s|\le2\) and equal to 1 in \(|s|\le1\). Multiply this Fourier array by \(\chi(c/C_0)\) where \(c\) is the centered representative of \(u\nu\bmod r\). On the selected support it is unambiguous, since \(2C_0\ll r\). In particular \(\nu\equiv c\overline u\pmod r\). The complementary table has the exact multiplier \(1-\chi(c/C_0)\). Both are well-defined on the full \(t\) sample even when \(r\mid t\), since the projection acts on the Fourier expansion of the unit-padded right function. The left phase always has \(t\) unit modulo \(u\).

The literal \(c=0\) term has \(S_r(0,Agb\overline u)=-1\), since \(b\ne0\) and \(|b|\ll K<r\). Its entire packet has pointwise size \(O(A^\epsilon K)\) by summing \(1/r\) over the prime table. It costs the ratio \(F K^2/S^2\ll A^{-.267165+o(1)}\).

For every nonzero selected \(c\), open \(S_r(-c\overline u,Agb\overline u)\) in \(y\). The two \(b\)-phases at \(u,r\) combine into \(e_{ur}(b X)\) with
\[
 X\equiv Ag\overline t\pmod u,\qquad
 X\equiv Ag\overline y\pmod r .
\]
Poisson over the entire genuine \(b\) cap gives
\(K\sum_{z\equiv X\, (ur)}\widehat\phi_r(-Kz/(ur))\).
Thus the new integer lift has precisely the class
\(z\equiv Ag\overline t\pmod u\) and the gate \(r\nmid z\). For each such \(z\), the original \(y\) is uniquely \(Ag\overline z\pmod r\). Also \(u\nmid z\), so in particular \(z\ne0\). By reciprocity at the additive factor,
\[
 e_r(c\overline u\,t)=e(ct/(ur))e_u(-c t\overline r).
\]
Its local \(u\)-factor times the original local \(y\)-factor \(e_r(-c\overline u\,y)\) is \(e_{ur}(-Ag c\overline z)\): the \(u\) coordinate uses \(Ag\overline z\equiv t\pmod u\). This proves the exact nonzero projected formula
\[
 \sum_r\beta_r\frac K r
 \sum_{\substack{z\equiv Ag\overline t\ (u)\\r\nmid z}}
    \widehat\phi_r(-K z/(u r))
 \sum_{\substack{c\in\mathbb Z\\c\ne0}}\chi(c/C_0)
     e_{ur}\big(c(t-Ag\overline z)\big).
\]
The \(z\)-sum has effective scale \(NV\), with rapid Schwartz tails. The formula has no sharp nearest-lift approximation in \(z\).

## 3. Small \(z\): sum \(c\) before the prime divisor count

Divide the preceding formula at \(Z_0=NV A^{-.014}\). On \(|z|\le Z_0\) first include the **artificial** \(c=0\) in the innermost sum. Poisson on \(c\) then yields amplitude \(O(C_0)\) at the effective integers \(|j|\ll A^\epsilon S/C_0\) with
\[
 r\mid (t z-Ag)/u-j z .
\]
Indeed \(t z-Ag\) is divisible by \(u\) on the actual \(z\)-class; reducing the additive frequency at \(r\) and multiplying by the right unit \(z\) gives this precise divisor. Each nonzero integer here yields divisor-many \(r\); multiplying \(C_0\) by the effective \(S/C_0\) possible \(j\), and by \(K/r\), gives \(O_\epsilon(A^\epsilon K)\) for each \(z\). All larger \(|j|\) are paid with the Schwartz tail of \(\widehat\chi\). If the divisor integer is zero, then \(z(t-u j)=Ag\); there are divisor-many such nonzero \(z\) for fixed \(u,g,t\), and at most one \(j\) per such \(z\). Their pointwise premium is \(O_\epsilon(A^\epsilon K C_0)\). The **artificial** zero included to perform c-Poisson is now subtracted, costing \(O_\epsilon(A^\epsilon K)\) per \(z\) directly; this is not identified with the literal \(c=0\) already paid in §2.

There are \(O(1+Z_0/N)\) such \(z\) in the actual progression. The small-\(z\) normalized squared bound is therefore
\[
 \ll_\epsilon A^\epsilon \left( F A^{-.028}
             + F K^2 C_0^2/S^2\right).
\]
In the enclosing box these exponents are at most \(-.000165\) and \(-.162565\). No real phase separation is needed in this small-\(z\) count.

## 4. Large \(z\): joint singleton moment

Work on a signed dyadic \(z\) scale \(Z\ge Z_0\) and retain only effective Schwartz ranges, so \(Z\ll A^\epsilon NV\). Reciprocity for the exact nonzero \(c\) term gives
\[
e_{ur}\big(c(t-Ag\overline z)\big)
 =e\!\left(\frac{c(t-Ag/z)}{u r}\right)
    e_z(A g c\,\overline{u r}).
\]
There is no assumption that the real number \(t-Ag/z\) is bounded away from zero. For separation of the first factor let \(R\asymp C_0(1+NV/Z)\) and write it as \(e(R v (S/r))\), where \(|v|\ll1\) and \(v\) depends on all indicated variables **except \(r\)**. Cut \(v\) into its two signs and dyadic absolute scales, plus the small region \(|v|\lesssim 1/R\). On each sign and scale, the phase is a smooth function of the sum of the logs of \(|v|\) normalized by its dyad and \(S/r\). A compact log model \(f(s)=\chi_0(s)e(R_{\rm dyad} e^s)\) has Fourier \(L^1\) norm \(O((1+|R_{\rm dyad}|)^{1/2})\) by Plancherel and weighted Cauchy, since \(\|f\|_2\ll1\), \(\|f'\|_2\ll1+|R_{\rm dyad}|\); the negative sign is identical. At the innermost \(|v|\lesssim1/R\) ordinary compact smooth separation costs \(O(1)\). Thus the total squared mode cost is \(O_\epsilon(A^\epsilon R)\). The multiplier on the non-right variables may depend jointly on \(t,z,u,g,c\) and is bounded; no derivative in these variables is assumed after separation. The factor \(\widehat\phi_r(-Kz/(u r))\) has the usual uniform smooth separation, retaining the same \(Z\)-scale. This is why the **combined** real \(t-Ag/z\) arch is separated as one phase, not as two independent large phases.

Use Cauchy jointly in \(c\) and the \(O(A^\epsilon V)\) representatives \(z\) for fixed \(t\); this costs \(C_0 V A^\epsilon\). After that, at fixed \(u,g,z\), the \(t\)-gate pins one unit residue mod \(u\), hence \(O(S)\) possible \(t\) in the original \(NS\) interval. These are positive squared sums, so shifting and broadening \(t\) require no signed coefficient transfer. The factor \((K/S)^2 C_0 V S=C_0 K\) results, before \(F\) and the mode cost. The remaining projective prime sum is the true H=1 table \(e_z(Agc\,\overline{ur})\) over \(r\nmid z\). For negative \(z\) use modulus \(|z|\) and change the sign of the numerator.

Write \(a=(|z|,A)\), \(b=(|z|/a,|c|)\), \(q=|z|/(ab)\), \(c=b c_1\) with signed \(c_1\). Then \(a\mid A\), \(b\mid c\), \(ab=(|z|,A c)\), and the phase reduces exactly to modulus \(q\) and projective coordinate
\[
           x=\pm(A/a)c_1 g\,\overline u\pmod q .
\]
The coefficient \(A/a\) is a unit modulo \(q\), and the right primes divide neither \(a\) nor \(b\) (original \(A\)-units and \(|c|\ll S\)); thus \(r\nmid q\) is their exact native gate. If a fixed factor is explicitly excluded in the table it is removed before invoking a full-period bound. When \(q\gtrsim S\) with the constant dyadic seam chosen so that \(S\le q\le S^3\) for the relevant right intervals, \(x\ne0\): the rational numerator \(|c_1 g|< S\le q\). The #516 multiplicative nonprimitive points are allowed.

For fixed \(a,b\), the joint sample \((u,g,c,z)\) has size \(O(NF(C_0/b)Z/(ab))\). At fixed \(q,x\), its rational vector \((u,c_1 g)\) lies in the index-\(q\) lattice
\(x u\mp (A/a)c_1 g\equiv0\pmod q\), and is primitive since \(u\) is prime exceeding both \(|c_1|\) and \(|g|\). Rank one contributes at most the ambient primitive pair of signs; rank two in the \(N\) by \(F C_0/b\) box contributes \(O(1+N F C_0 a/Z)\) by the usual successive-minima bound. Split the nonzero \(c_1 g\) by divisors, recovering \(c,g,z\) exactly once the factors are fixed. This is a genuine joint sample bound over \(c\), not a multiplication of independent fixed-\(c\) row estimates.

Apply [pinned #516(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/516-simultaneous-multiples-in-the-fourth-moment.md) on modulus \(Z/(ab)\), with \(H_{\rm test}=1\) and one common \(h=1\) cap. Right amplitudes are fixed after separation; the permitted interval maximum can be carried. Since \(Z/(ab)\ll NV\ll S^2\), the root fourth-moment bound is \(O_\epsilon(A^\epsilon S^2\sqrt{Z/(ab)})\). The resulting square sum over the joint sample is
\[
 \ll_\epsilon A^\epsilon\,\sqrt{NF C_0}\,
       \frac{Z S^2}{a b^{3/2}}\sqrt{1+NF C_0 a/Z}.
\]
Sum \(b^{-3/2}\) and divisor-many \(a\mid A\); the \(a\)-factor decreases for \(a\ge1\), and \(NF C_0/Z_0\ll1\) in the box. Multiplying \(F C_0 K R\) and normalizing by \(N^2 F S^3\) gives
\[
 \ll_\epsilon A^\epsilon C_0^{3/2}\sqrt{F/N}\, \frac{K Z}{NS} R
 \ll_\epsilon A^\epsilon C_0^{5/2}\sqrt{F/N}.
\]
The last step uses \(R\ll C_0(1+NV/Z)\), and keeps the \(Z\)-scale until multiplying; taking a separate maximum over small \(Z\) is unnecessary and weaker. This exponent is at most \(-.0003575\).

In the seam \(q\lesssim S\) not meeting the test's scale, use the original pointwise right sum \(O(S)\) **before** the reciprocity-arch separation. For each divisor \(a\mid A\) and \(b\le C_0\) with \(ab\gtrsim Z/S\), there are \(O(Z/(ab))\) nonempty integer \(z\)-choices and \(O(C_0/b)\) choices of signed \(c\); their total is \(O_\epsilon(A^\epsilon C_0 S)\). With the same \(z,c,t\) Cauchy factors this contributes normalized \(F K C_0^2/N\), at most \(A^{-.004980+o(1)}\). This treats the entire seam without a test below its actual lower length condition.

These estimates pay the genuinely projected positive subnorm with the stated strict margins. The norm triangle now leaves the right-frequency complement \(1-\chi(c/C_0)\) **in this contracted positive table only**. It does not bound the generic signed left-\(p\) center, all \(\lambda\ne\lambda'\), or any other previously masked comparison.

[Exact arithmetic checker](check_first_box_k_inside_low_right_dual_frequency.py).
