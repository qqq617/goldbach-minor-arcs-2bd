# Primitive smooth-\(p\) comparison: signed Ramanujan weight and removal of local means

This is a different lawful positive enlargement of 3fa120f6. At the first positive \(p\) step keep \((p,k)=1\) as well as \((p,u)=1\); the original true prime \(p\asymp S\) is automatically a unit at every nonzero \(|k|\lesssim H\ll S\). The summand-level \(r\nmid p\) is retained. This does not insert an indicator into an already expanded signed term with old masks. The result below pays the actual nonprimitive and multiplicative-principal terms in this new table; it leaves the all-three-active right covariance open. No high-lift, chirp, content or other masks are imported.

The separate singleton-projective estimate pays the complete positive norm for \(K\le A^{.0966}\), including the literal \(k=\pm1\) cases. In what follows take a smooth band \(K>A^{.0966}\) and \(K\lesssim H\). Then \(KN\gg S\) and no \(k=\pm1\) occurs for sufficiently large \(A\). Here \(N,S,P,F=N/P,H\) have their usual first-box scales. The target of the comparison is \(P^2 F^3 S^3/K\).

## 1. Diagonal and the smooth comparison

Use the fixed outer labels \((\ell,t,u)\) and true AP left primes \(d\ne u\) with \(u-d=\ell g\). The other right label is a true prime \(r\asymp S\). With \(r'\) the second such prime and \(d'\) the corresponding left prime, write \(g'=(u-d')/\ell\). At \(r=r'\), as \(p\bmod r\) runs through units, the inverse-frequency values for \(d\) in the AP are distinct. This gives
\[
\sum_{p\asymp S}\sum_{r\asymp S}
\left|\sum_d \alpha_d e_r(Akg\,\overline{u d p})\right|^2
\ll_\epsilon A^\epsilon S^2F
\]
by complete Parseval, and the extra unit gate can only decrease this nonnegative sum. For distinct \(r,r'\) with \(r\equiv r'\pmod u\), the same bound multiplied by \(O(S/N)\) follows from the two-sided degree of this relation and Cauchy, now dropping only the extra indicator in the resulting positive squared sums. Thus these genuine original pieces have normalized bounds \(K^2/(SF)\) and \(K^2/(NF)\). All other pairs satisfy \(r\ne r'\) and \(r\not\equiv r'\pmod u\).

Retain the exact real factor in the \(p\) sum by writing
\[
\omega_k(s)=w_p(s)\,
e\!\left(\frac{Ak(1/r-1/r')}{u\ell S s}\right)
\]
times any inherited separated real cap for the current mode. These functions are uniformly smooth on a common compact positive \(s\)-interval since \(K\lesssim H\), with rapidly decreasing Fourier transforms and the inherited bounded-derivative mode envelope. When a smooth mode has dependencies on the outer right labels, it stays in \(\omega_k\) at these fixed labels. No smoothness of the arithmetic AP coefficients is needed.

## 2. Exact Ramanujan compression

Put \(c=u r r'\). Before \(p\)-Poisson the three local inverse coefficients, *without* \(k\), are
\[
B_u=-A\overline{\ell}\,(\overline r-\overline{r'})\pmod u,\quad
B_{r,d}=A g\overline{u d}\pmod r,\quad
B_{r',d'}=A g'\overline{u d'}\pmod {r'}.
\]
The sign on the opposite phase is minus. Each coefficient is nonzero at its respective prime: left and right primes are original \(A\)-units, \(r\not\equiv r'\pmod u\), and \(g,g'\) are nonzero and much smaller than either right prime. For a given right prime the AP labels give distinct \(B_{r,d}\) because \(g\overline d=(u\overline d-1)/\ell\) and the genuine \(d\) are distinct in a window shorter than the right prime, up to using the fixed interval convention of the comparison.

Expand \(1_{(p,k)=1}=\sum_{a\mid(p,k)}\mu(a)\), and put \(p=a p_1,\ j=k/a\). Every \(a\mid k\) is a unit modulo \(c\), since \(0<|k|\ll H\ll\min(u,r,r')\). The inverse phases become the same three phases with \(j\) and the inverse of \(p_1\), still on \(c\)-units. Completing \(p_1\) gives the prefactor \(S/(a c)\) and \(\widehat\omega_k(\nu S/(a c))\), using \(\widehat f(y)=\int f(x)e(-xy)\,dx\). The local complete sums are
\[
S_u(\nu\overline{rr'}, jB_u),\quad
S_r(\nu\overline{u r'}, jB_{r,d}),\quad
S_{r'}(\nu\overline{u r},-jB_{r',d'}).
\]
Here \(S_p(v,w)=\sum_{x\bmod p}^*e_p(vx+w\overline x)\). Normalize each by \(\sqrt p\), and put \(m=j\nu\), as a signed integer. For example the first becomes \({\rm Kl}_u(m\overline{rr'}B_u)\), with
\[
{\rm Kl}_p(y)=p^{-1/2}\sum_{x\bmod p}^* e_p(x+y\overline x).
\]
The same product-argument formula holds at \(\nu=0\), since the second argument of each local sum remains a unit. Denote the resulting true three-factor product by \(T_c(m)\), including the entire two AP coefficients with their original conjugations. It is independent of \(a,k\) separately. In the arch, \(\nu S/(a c)=m S/(k c)\), with the actual \(\omega_k\) unchanged. Consequently at fixed \((\ell,t,u,r,r')\) the exact contribution summed in \(k\) is
\[
\frac S{\sqrt c}\sum_{m\in\mathbb Z}\zeta(m)T_c(m),\qquad
\zeta(m)=\sum_{k\ne0}W(k/K)\frac{c_{|k|}(m)}{|k|}
 \widehat\omega_k\!\left(\frac{mS}{kc}\right),
\]
where \(c_n(m)\) is the usual Ramanujan sum, \(c_n(m)=\sum_{a\mid(n,m)}a\mu(n/a)\). Indeed
\(\sum_{a\mid |k|,\ |k|/a\mid m}\mu(a)/a=c_{|k|}(m)/|k|\). Both signs of \(k\) use the same arithmetic coefficient but the original signed argument in the arch. The Ramanujan wave has mean zero on a complete period modulo \(|k|>1\); this does not assert zero on the true weighted \(m\)-sample.

With \(M_0=KNS\) and any fixed \(L\), the actual weight obeys
\[
|\zeta(0)|\ll K,\qquad
|\zeta(m)|\ll_L \tau(|m|)(1+|m|/M_0)^{-L}\quad(m\ne0),
\]
up to the inherited mode envelope. For the second inequality use \(|c_{|k|}(m)|\le (k,m)\) and \((k,m)=\sum_{e\mid(k,m)}\varphi(e)\); for each \(e\mid m\), the \(k\)-shell's summed \(e/|k|\) on its multiples is \(O(1)\). Thus retaining unit axis estimates needs only subpower losses on effective dyads; the tails are rapid.

## 3. Strict estimates in the new chart

Write \(T_c(m)={\rm Kl}_u(C_u m)D_r(m)\widetilde D_{r'}(m)\), with unit scalings \(C_u\) and the two AP packets as in the preceding section. Their exact full-period Parseval gives
\[
\sum_{m\bmod r}|D_r(m)|^2\ll_\epsilon A^\epsilon S F,\qquad
|D_r(0)|\ll_\epsilon A^\epsilon F/\sqrt S,
\]
and correspondingly at \(r'\). To see the first identity-bound, use the additive Fourier description in the first argument of \(S_r\): the squared sum equals \(\sum_{x\ne0}|\sum_d\alpha_d e_r(B_{r,d}\overline x)|^2\); insert \(x^{-1}=0\) in this nonnegative sum and apply orthogonality to the distinct \(B_{r,d}\). The zero value is the exact sum \(-1\) at each active inverse coefficient, divided by \(\sqrt r\).

Separate the literal \(m=0\) term first. Its bound per fixed outer tuple is \(O_\epsilon(A^\epsilon K F^2/(NS))\) because the three factors at zero give \(O_\epsilon(A^\epsilon F^2/\sqrt c)\). For \(u\mid m,\ m\ne0\), use \({\rm Kl}_u(0)=-1/\sqrt u\) and the two right packet second moments in the variable \(m/u\) of length \(KS\). The bound per fixed tuple is \(O_\epsilon(A^\epsilon K S F/N)\). For \(r\mid m,\ m\ne0\), use \(F/\sqrt S\) from its zero value, boundedness of the \(u\)-wave, and the other right packet second moment over \(m/r\) of length \(KN\gg S\). The bound per fixed tuple is \(O_\epsilon(A^\epsilon K F^{3/2}\sqrt{N/S})\); the other orientation is the same. Each steps by a prime unit at the other relevant local modulus. Intersections can be assigned in this order by a disjoint partition and the same positive estimates, not by modifying \(\zeta\).

On \(m\) unit at all three primes, decompose **each** factor into its own multiplicative principal mean on the local unit group and its orthogonal complement. A unit scaling of a normalized local Kloosterman wave has the exact principal mean \(1/((p-1)\sqrt p)\), as summing over \(y\ne0\) in \({\rm Kl}_p(a y)\) first gives \(-1\) inside the \(x\) sum. Hence \(D_r^{\rm pr}=(\sum_d\alpha_d)/((r-1)\sqrt r)\) (opposite conjugation retained). In the expanded product, each of the seven terms with a principal factor is paid by designating the first such factor:
* A designated \(u\) principal factor contributes \(O(N^{-3/2})\). With the full \(m\) length \(KNS\), the two right period bounds give \(O_\epsilon(A^\epsilon K S F/N)\) after \(S/\sqrt c\).
* A designated \(r\) principal factor contributes \(O_\epsilon(A^\epsilon F/S^{3/2})\). Use boundedness of the \(u\) factor and the other right period bound, giving \(O_\epsilon(A^\epsilon K F^{3/2}\sqrt{N/S})\). The opposite direction is identical.

Other factors in a principal term can be either means or complements: the right unit-group projections contract the local second moment, and both possibilities for the \(u\) factor are uniformly bounded. Thus intersections of principal modes are included exactly. Completion in these positive second moments extends functions by zero off the corresponding unit group; it does not pretend that multiplicative means are the additive zero frequencies.

There are \(O(P^2F)\) left outer positions and \(O(S^2)\) ordered right pairs. Relative to \(P^2F^3S^3/K\), the separate ratios are \(K^2/(NS^2)\), \(K^2/(NF)\), and \(K^2\sqrt{N/S}/(S\sqrt F)\), respectively. At the full \(K\lesssim H\) their worst exponents in the enclosing box are \(-.584950,-.012315,-.013650\). The diagonal in §1 has \(-.022450\). All power margins survive the common arch losses.

The remaining sufficient estimate is for the true-unit \(m\ne0\) sum with the original signed Ramanujan weight \(\zeta(m)\), the **three local centered factors**, and genuinely different right primes not congruent modulo \(u\). This note does not estimate that correlated sum and does not transfer the terms from other smooth-\(p\), \(k\)-lift, or Schatten comparisons.

[Exact arithmetic checker](check_first_box_smooth_p_ramanujan_primitive_principal.py).
