# One-pole reduction and short original numerator/contrast in the positive high-right comparison

Use the same contracted high-right comparison and fixed real modes as f03c0149 and 0e9ade6c. The right projection \(f_r(c)=1-\chi(c/C_0)\), with \(c\equiv u\nu\pmod r\) centered, stays on both slots. Insert the same positive \(w(t/T)\), \(T=NS\), before opening the square. We bound signed expanded sectors of the **distinct** right pair \(r\ne r'\). In the b-Poisson variables \(z,z'\), \(z'=z+uh\), one can pay the literal union
\[
       |z|\le A^{.4096}\quad\text{or}\quad
       |z'|\le A^{.4096}\quad\text{or}\quad
       |h|\le A^{.1196}.
\]
These grouped selectors leave the entire combined dual \(D\)-sum intact. They need not lie in any earlier short \(j\) or short \(D\) sector, and no intersections with those selectors are asserted. The genuinely wide numerator and contrast remain open.

## 1. The actual two b-Poisson packets

At fixed original \(u,g\), set \(a_0=Ag\). Both signs of \(g\), with \(0<|g|\asymp G\ll F\), are permitted. The actual restrictions give \((a_0,urr')=1\). The \(w\) in this fixed common mode is smooth and compactly supported at the inherited scale, with bounded derivative envelope. In the formula of 0e9ade6c, temporarily allow all \(\nu\bmod r\), since \(f_r(0)=0\) exactly. Open \(S_r(-\nu,a_0 b\bar u)\) at a right unit \(y\). The two phases containing \(b\) combine to \(e_{ur}(a_0b X)\), where \(X\equiv\bar t\pmod u\), \(X\equiv\bar y\pmod r\). The ordinary b-Poisson formula is therefore
\[
 \frac{\beta_r K}{r} f_r(u\nu)\,e_r(\nu t)
 \sum_{\substack{z\equiv a_0\bar t\ (u)\\r\nmid z}}
    \widehat\phi_r\!\left(-\frac{Kz}{ur}\right)e_r(-a_0\nu\bar z).
\]
The condition \(r\nmid z\) is exact from the right unit \(y\); the formula does not reinsert an artificial \(r\nmid t\) after projection. The conjugate slot has \(r'\nmid z'\), and \(u\nmid z z'\) in both slots. In particular neither \(z\) nor \(z'\) is zero. The common \(t\bmod u\) makes \(z'=z+uh\) with \(h\in\mathbb Z\), including \(h=0\). Both genuine hats stay at their own \(ur/K\) and \(ur'/K\) scales. Their uniform Schwartz decay allows a common \(r,D\)-independent restriction \(|z|,|z'|\ll NV A^\eta,\ |h|\ll V A^\eta\), \(V=S/K\), with arbitrarily small fixed \(\eta>0\) and arbitrary power tail by using sufficiently many derivatives. No sharp cutoff on \(D\) or \(j\) is made before D-Poisson.

Complete \(t=x+u n\) at its actual \(x\equiv a_0\bar z\bmod u\). As in 0e9ade6c the arch is \((T/u)\widehat w(T(j/u-\nu/r+\nu'/r'))\), and the left phase is \(e_u(jx)\). For distinct \(r,r'\), put \(R=rr'\) and
\[
 D=jR-u(\nu r'-\nu'r).
\]
The map of the whole integer \(j\) and the two complete residues to \(D\in\mathbb Z\) is a bijection: \(D\bmod r,r'\) recover the indicated representatives of \(\nu,\nu'\), and then \(j\) is unique. The signed local factors now have
\[
 c_r=u\nu\equiv-D\bar r'\ (r),\qquad
 c_{r'}=u\nu'\equiv D\bar r\ (r'),\qquad j\equiv D\bar R\ (u).
\]
Put \(L_D=uR/T\asymp S\). The scalar prefactor from both b-Poissons and this completion is \(K^2/L_D\); the arch is \(\widehat w(D/L_D)\). Keep the entire \(D\)-sum, including the exact zero values of the right projections.

## 2. Reciprocity and the shifted divisor

First fix \(r'\nmid z\), \(s=|z|\), \(\varepsilon=\operatorname{sgn}(z)\), and \(q=s r'\). The first slot already excludes \(r\mid z\), and the second excludes \(r'\mid z'\). All inverses below are therefore legal; modulus 1 is interpreted trivially when needed. The product of the three true phases is
\[
\begin{aligned}
 &e_u(a_0D\,\overline{Rz})\,e_r(a_0D\,\overline{ur'z})\,
                         e_{r'}(a_0D\,\overline{urz'})\\
 &\qquad=e_{uR}(a_0D\bar z)\,e_{r'}(-a_0D h\,\overline{rzz'})
   =e\!\left(\frac{\varepsilon a_0 D}{u q r}\right)
                       e_q(Dx\bar r),
\end{aligned}
\]
where the **canonical** \(0\le x<q\) is determined independently of \(r,D\) by
\[
 x\equiv-\varepsilon a_0\bar u\pmod s,\qquad
 x\equiv-\varepsilon a_0 h\,\overline{z'}\pmod {r'} .
\]
The first identity uses \(z'-z=uh\); signed reciprocity of \(z\) gives the second. In particular \(h=0\) is legal and gives only \(x\equiv0\pmod {r'}\); it does not require inversion of \(h\).

Write each exact high-right multiplier in the additive convention
\[
 f_r(c)=\sum_a\gamma_r(a)e_r(ac).
\]
Choose centered integer lifts for the coefficient labels and zero off them. Periodizing the smooth bump, or ordinary Poisson for its uniformly smooth support \(\ll C_0\ll S\), gives
\[
 \sup_{r\asymp S}|\gamma_r(a)|
 \ll_B \mathbf1_{a=0}
       +(C_0/S)(1+|a|C_0/S)^{-B}.
\]
In particular the \(\ell^1\) norm of this uniform envelope is bounded. Fix labels \(a,a'\) before using the divisor bound. The second projection contributes \(e_{r'}(a'D\bar r)=e_q(s a'D\bar r)\). The first contributes \(e_r(-aD\bar r')=e_r(-a s D\bar q)\). Let
\[
 X=x+s a',\qquad Y=X+s a .
\]
Reciprocity of \(r\) changes the whole \(D\)-phase to \(e(D\theta)\) with
\[
 \theta=\frac{X+\varepsilon a_0/u}{q r}
             - \frac{Y\bar q}{r},
\]
where \(\bar q\) is an inverse modulo \(r\). Poisson in the *complete integer* \(D\)-sum is now
\[
 \frac{K^2}{L_D}\sum_{D\in\mathbb Z}\widehat w(D/L_D)e(D\theta)
   =K^2\sum_{\substack{j_*\in\mathbb Z\\q j_*\equiv Y\ (r)}}
      w\!\left(\frac{u r'}{T}
            \left(\frac{X+\varepsilon a_0/u}{q}-j_*\right)\right).
\]
This new \(j_*\) is not the earlier left additive lift \(j\). There are \(O(1)\) integers \(j_*\) near the displayed center, independently of \(r\), since \(u r'/T\asymp1\). The center itself need not be small, especially for small \(s\). The congruence now recovers \(r\mid Y-q j_*\) with the divisor integer independent of \(r\), despite the actual high-right multipliers. If the divisor integer is nonzero it has size at most a fixed power of \(A\), so there are divisor-many such \(r\). If it is zero, reducing modulo \(s\) forces \(s\mid a_0\); this nominally exceptional condition is paid separately. The opposite has the conjugate coefficients, which only changes its coefficient envelope, not the Fourier label convention or the phases above.

## 3. Cost, exact exceptional supports, and union

The target with the inherited outer \(F\) canceled on both sides is \(N^2 S^3\). Apart from the exceptional \(s\mid a_0\), the absolute left side after the grouped sum in \(D,r\) is \(O_\epsilon(A^\epsilon K^2)\) per fixed \(u,g,r',z,h\); this uses the divisor count and the uniform \(\ell^1\) envelopes in \(a,a'\). For a geometric sector \(|z|\ll Z\) with at most \(\mathfrak H\) integer \(h\)'s per fixed \(z\), this gives
\[
 \frac{K^2 N G S Z\mathfrak H}{N^2S^3}
      = G\,\frac{Z}{NV}\,\frac{\mathfrak H}{V}
\]
up to \(A^\epsilon\). The same estimate applies if the count \(O(Z\mathfrak H)\) is made by first fixing \(h\) and then \(z\), as for a short \(z'=z+uh\) interval. The three stated geometric selectors and their disjoint priority version are independent of \(r,D\). Both signed halves are counted and the integer \(h=0\) is included.

* For \(r'\mid z\) one simply retains the original \(r'\nmid z'\) gate and the exact original CRT chart of section 1. Nonzero \(z\) has divisor-many \(r'\). Use the full Schwartz absolute sum \(\sum_D|\widehat w(D/L_D)|\ll S\), bounded projection factors, and \(O(S)\) choices of \(r\) in place of the shifted divisor. This costs the same bound, exchanging the divisor recovery from \(r\) to \(r'\). No nonexistent inverse at \(r'\) is used.
* For \(s\mid a_0\) there are divisor-many \(z\) for each fixed \(g\). The entire \(r,D\) sum is bounded by \(O_\epsilon(A^\epsilon K^2 S)\) per outer tuple before applying the true hats; thus even with all \(h\) and all \(r'\) its normalized cost is \(GK/N\). This includes \(s=1\). One may assign the intersection with \(r'\mid z\) to that first branch or use this full absolute bound.
* Cases \(r\mid z\) or \(r'\mid z'\) are absent before any one-pole manipulation, by the exact b-Poisson unit gates. All exceptional counts use nonzero \(g\) and nonzero \(z\).

The union can be split in a disjoint order, using the same grouped absolute estimate on each resulting set. At \(K\lesssim H\), \(\log_A G\le f=z_{\rm exp}+\sigma-q_{\rm exp}+o(1)\), \(\log_A V\ge 1-z_{\rm exp}-q_{\rm exp}+o(1)\); the exponent labels here are those of 534, not numerator or modulus variables. The short-numerator ratio is at most
\[
 .4096+z_{\rm exp}+\sigma-1\le-.000165,
\]
and the short-contrast ratio is at most
\[
 .1196+2z_{\rm exp}+\sigma-1\le-.000115.
\]
The common exceptional exponent for \(GK/N\) is at most \(z_{\rm exp}+2\sigma-1\le-.109580\). Choose the common Schwartz truncation and \(A^\epsilon\) losses uniformly beneath these strict margins. This is a signed grouped sector in the actual high-right comparison, not an upper bound for the dense complement and not an estimate with earlier literal lift masks inserted.

[Exact phase and corner checker](check_first_box_high_right_one_pole.py).
