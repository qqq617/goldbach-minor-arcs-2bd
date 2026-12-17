# Native one-axis comparison: removing low right multiplicative conductors

Work with the same composite integer \(R\asymp S\), true prime \(u\asymp N\), \((u,R)=1\), level \(c=uR\) and physical rectangle as in the unamplified true-level full-u comparison. The right primes \(p,q\asymp S\) remain units modulo \(c\). The weights here are the original fixed weights, or their absolutely summable common real modes: smooth or bounded-variation prime weights as in the true-prime zero-axis comparison, including the fixed intervals and divisor-level omissions. Use Dirichlet GRH on these true prime weights; **not** on arbitrary coloring subsets or adaptive coefficients.

Use the native coordinate normalization in which the single-slot phase is \(e_u(a x\overline{Rp})e_R(a y\overline{up})\); the unit multiplier \(A\) can be absorbed by the original prime-level row and column permutations before the established positive integer enlargement. No multiplication by a possible nonunit \(A\bmod R\) on the enlarged grid is used. Let \(U_c\) be the actual distinct-right-prime table with only genuine \(d\ne0\) angles, on the same full physical grid. Apply the existing left additive projection if desired; it is a contraction and commutes with the proposed right projection. Write \(\mathcal V_4=N^2S^7H^4\). For \(B\le A^{.0152}\) let \(P_{R,\le B}\) be the orthogonal right-column projector whose orthonormal basis is
\[
 v_\chi(y)=\frac{1}{\sqrt{R\varphi(R)}}\sum_{\nu\bmod R}^{*}\chi(\nu)e_R(\nu y)
 \quad (y\bmod R),
 \qquad {\rm cond}(\chi)\le B .
\]
Thus this is the low **multiplicative conductor on the additive unit-frequency side** of the native right coordinate. It is not a physical small-\(y\) cut, nor an arbitrary additive spectral mask. Then
\[
 \boxed{\displaystyle
   \sum_{c=uR}\|U_c P_{R,\le B}\|_{S_4}^4
      \ll A^\epsilon B^2 N^3S^7H^2
      =A^\epsilon\mathcal V_4\, B^2\frac{N}{H^2}.}                    \tag{1}
\]
In particular \(B=A^{.0152}\) has exponent at most \(+.015870<+.016\) relative to \(\mathcal V_4\); \(B=A^{.0072}\) gives exponent at most \(-.000130\). The matrix \(U_c(I-P_{R,\le B})\) on the same levels is an exact sufficient complementary norm by Schatten and level Minkowski. This is not a proof of a mixed coloring identity, transfer of prior signed subparts under the new projector, or of the surviving pure distinct-eight covariance.

## 1. Uniform reduced-level moment with actual prime weights

For any \(b\mid R\), \(m=ub\), use the full digit table
\[
 T_m(X)=\sum_{\substack{p\asymp S\ {\rm prime}\\ p\nmid uR}}w_p
      \sum_{a\ne0}\Psi_p(a)e_m(Xa\bar p).
\]
Independently fix one common mode and either orientation. The original high-pass has zero coefficient at \(a=0\); all genuine other digits satisfy \(0<|a|\ll A^\epsilon H<u/3\) after an arbitrarily accurate smooth tail truncation. Hats can have the actual finite mixture of \(H,H_0\) scales; the upper coefficient bound and the digit \(\ell^2\) mass \(O(A^\epsilon H)\) are uniform. In this step the coefficient after fixing a mode separates in \(p,a\). Extra primes omitted by \(p\nmid uR\) or the fixed original gates cost only divisor-level quantities and preserve the smooth prime-character bound.

We claim
\[
 \sum_{\substack{X\bmod m\\u\nmid X}}|T_m(X)|^2\ll A^\epsilon\,m SH.
 \tag{2}
\]
Partition \(X\) by \(d_0=(X,m)\), so \(d_0\mid b\) and \(X=d_0 x'\) runs once over units \(x'\bmod m'\), \(m'=m/d_0\). Partition the digits by \(d=(a,m')\). Then \(u\nmid d\), \(m_1=m'/d\ge u\) and \(a=d a_1\) with \(a_1\) unit modulo \(m_1\), represented at most once up to fixed endpoint conventions. The projection of units from \(m'\) to \(m_1\) has constant multiplicity \(\varphi(m')/\varphi(m_1)\le d\). In the reduced character Parseval the nonprincipal contribution uses, respectively, (i) the Dirichlet GRH bound \(A^\epsilon\sqrt S\) for the actual smooth prime weight with any nonprincipal \(\chi\bmod m_1\), including imprimitive characters, (ii) \(|\tau_{m_1}(\chi)|\le\sqrt{m_1}\) for a primitive additive Fourier frequency, and (iii) the digit \(\ell^2\) bound \(O(A^\epsilon H/d)\) by multiplicative orthogonality. The Gauss bound follows itself from full additive Parseval and \(|\tau(\chi,v)|=|\tau(\chi,1)|\) on units \(v\). In particular the nonprincipal bound before the lift to \(m'\) is \(\ll A^\epsilon m_1 SH/d\).

The principal Gauss sum on the reduced unit group is \(\mu(m_1)\), so its contribution is at most \(A^\epsilon S^2(H/d)^2/m_1\). This is \(\ll A^\epsilon m_1 SH/d\), as \(SH\ll u^2\) and \(m_1\ge u\). Sum the \(d,d_0\) by divisor-level Cauchy after the factor \(\le d\) from the lift; \(\sum_{d_0\mid b}m'\ll A^\epsilon m\). This proves (2). Imprimitive conductor corrections in the GRH prime bound omit only prime divisors of the moduli, as well as the prescribed true exclusions. No complete prime sum with an arbitrary moving color has been used.

For \(X\ne0\bmod m\), the pointwise Poisson and integer-divisor argument also gives \(\sum_p|T_{p,m}(X)|\ll A^\epsilon S\). Indeed a Poisson slot \(p h=X+mk\) has \(|h|\lesssim A^\epsilon m/L\) with actual scale \(L\in\{H,H_0\}\); \(X+mk\ne0\), the possible k are \(O(A^\epsilon S/L)\), and each has divisor-level p choices. The \(L\) factor cancels the cap width. Multiple dyadic tails obey the same bound by Schwartz. Also \(\sum_p|T_{p,m}(X)|^2\ll A^\epsilon SH\) from the single-slot sup bound. Consequently the full pair table before its \(d=0\) subtraction, with physical origin set to zero, obeys
\[
  b^{-1}\sum_{x\bmod u}\sum_{t\bmod b}
      |U^{\rm full}_{ub}(x,t)\mathbf1_{(x,t)\ne(0,0)}|^2
   \ll A^\epsilon\, N S^3 H.                                    \tag{3}
\]
For \(x\ne0\) use (2) and one pointwise \(S^2\) factor in the product; the same-prime removal has pointwise size \(\ll SH\) off origin. For \(x=0,t\ne0\) use \(O(S^4)\) after squaring the pair, which is smaller than \(N S^3H\). This does not assume \(b\) prime.

## 2. True progression restrictions and the matched \(d=0\) table

On \(y=D t\) with \(D\mid R\), put \(b=R/D\), \(t\bmod b\). The full-angle physical table at \(uR\) equals the one at \(u b\) after the row permutation \(x\mapsto x\bar D\bmod u\). Indeed its single phase is \(e_u(a x\overline{R p})e_R(a y\overline{u p})=e_u(a(x\bar D)\overline{b p})e_b(a t\overline{u p})\). Keep the original \(p\nmid R\) gate in this reduced table. Thus (3) holds for every such progression and the actual weights.

The same-lift table \(B_0\) is not inferred to equal a reduced-level \(B_0\). Off the physical origin its exact Poisson component at level \(c\), with the two slots of scales \(L_p,L_q\), is supported on
\[
 h_p=q n,\quad h_q=p n,\qquad pq n\equiv X\bmod c
\]
and has envelope \(L_p L_q(1+|n|\max(L_p,L_q)/N)^{-A_1}\) for any fixed \(A_1\). The factor \(A\) or a true coordinate unit permutation in \(X\) does not change the condition below. At \(x\ne0\) one must take \(n\ne0,\ u\nmid n\). On \(y=Dt\), \(D\mid n\) because \(p,q\) are true units at \(R\), and each surviving \(p,q,n\) determines a unique \(t\bmod b\). For given \(x,p,n\), \(q\) is fixed modulo \(u\), at most \(O(S/N)\) choices. Summing tails gives
\[
 b^{-1}\sum_{t\bmod b}|B_0(x,D t)\mathbf1_{(x,t)\ne(0,0)}|
 \ll \frac{L_p L_q}{b}\frac{S^2}{N}\frac{N}{D\max(L_p,L_q)}
 \ll SH                                                     \tag{4}
\]
for each scale pair and hence in the actual finite mixture. The nonzero \(D\)-multiple sum with the Schwartz factor is \(\ll N/(D\max(L_p,L_q))\) even if this quotient is smaller than 1; there is no spurious extra zero. Scale pairs can first be fixed globally, and \(L_p L_q/\max(L_p,L_q)\le H\). For \(x=0,t\ne0\), one needs \(u\mid n\) and \(n\ne0\), so this \(B_0\) is negligible by the actual scale \(N/H_0\ll u\).

At the physical origin take the **combined** nonzero-\(d\) table: the representatives there are multiples of \(c\) and any nonzero \(d\) requires a nonzero representative, giving arbitrary Schwartz decay. Thus we may remove \(X=0\) from both parts of the full-angle minus \(B_0\) decomposition and separately account for the negligible combined difference. If the native convention removes an additive \(n=0\) Fourier coefficient from the genuine \(d\ne0\) table by subtracting a physical constant, this constant is killed exactly by each \(v_\chi\), which has zero sum in \(y\), as its additive support is entirely unit. This is independent of the treatment of the physical origin.

## 3. Exact character progression expansion and grouped norm

Fix a conductor \(f\mid R\), and denote by \(\chi^*\) the primitive character of conductor \(f\) inducing \(\chi\). By inclusion–exclusion in the units modulo \(R\),
\[
  \sqrt{R\varphi(R)}\, v_\chi(y)
  =\tau_f(\chi^*)\!
    \sum_{\substack{d\mid R\\(d,f)=1}}\mu(d)\chi^*(d)D
           \mathbf1_{D\mid y}\overline{\chi^*}(y/D),
   \qquad D=\frac{R}{df}.
 \tag{5}
\]
Here \(f\mid R/d\) for each occurring term. To see (5), after \(\nu=d m\) the sum in \(m\bmod R/d\) of \(\chi^*(m)e_{R/d}(my)\) vanishes unless \((R/(df))\mid y\), and then it is \(D\tau_f(\chi^*)\overline{\chi^*}(y/D)\). The formula includes \(f=1,\tau_1=1\) and non-squarefree \(R\); no CRT independence between \(d\) and \(R/f\) is assumed.

For a fixed \(d\) in (5) put \(b=df\), \(D=R/b\), and define for any table \(V\)
\[
  A_{\chi^*,D}(x)=b^{-1}\sum_{t\bmod b} V(x,D t)\overline{\chi^*}(t).
\]
The square-sum factor preceding these averages in (5) is at most \(A^\epsilon f\): \(|\tau_f|=\sqrt f\), \(Db=R\), and \(R/\varphi(R)\ll A^\epsilon\). Treat the sum over \(d\) by divisor Cauchy for each \(\chi^*\) and x **before** summing the character family. The progressions from different divisors can overlap arbitrarily; no disjointness, independence, or orthogonality between different d's is used. Orthogonality is used only at a single fixed d by (6), at modulus f rather than modulo R. It is essential now to **sum over the character family before bounding its individual averages**. Multiplicative orthogonality modulo \(f\), enlarging the primitive family to all characters only here in the nonnegative square, gives
\[
 \sum_{\chi^*\ {\rm primitive}\bmod f}\sum_x |A_{\chi^*,D}(x)|^2
 \le \frac{\varphi(f)}{b^2}
      \sum_x\sum_{\alpha\bmod f}^{*}
         \left|\sum_{t\equiv\alpha(f)}V(x,D t)\right|^2.           \tag{6}
\]
For the off-origin full-angle term, there are \(b/f=d\) representatives per class, so the right side is bounded by \(b^{-1}\sum_{x,t}|V(x,Dt)|^2\), which is \(\ll A^\epsilon N S^3H\) by (3). For the off-origin \(B_0\) term instead use the square of the sum of the absolute values before separating \(t\bmod f\); (4) bounds (6) by \(A^\epsilon f N S^2H^2\). This is \(\ll A^\epsilon N S^3H\) for \(f\le A^{.0152}\), since \(fH/S\ll1\) uniformly in the box. The tiny combined origin term is harmless in the normalized finite norms. Equations (5)–(6) now give
\(\sum_{{\rm cond}(\chi)=f}\|U_c v_\chi\|_2^2\ll A^\epsilon f N S^3H\).
After summing \(f\mid R,\ f\le B\) the Frobenius square is \(\ll A^\epsilon B N S^3H\), by the divisor bound, not a sum over all positive \(f\le B\). The right vectors are exactly orthonormal by the unitary additive Fourier transform. Frobenius controls \(S_4\), and there are \(O(NS)\) levels, which yields (1).

Finally \(h=z+\sigma+q-1\) in the native parameter notation, so \(z-2h=2-z-2\sigma-2q\le-.014530\). Adding \(2\log_A B\) gives the claimed strict comparison to the existing \(+.016\) allowance, with all small losses chosen beneath the gap. At the unchanged positive norm level, the only combination is \(\|U_c\|_{S_4}\le\|U_c(I-P_{R,\le B})\|_{S_4}+\|U_cP_{R,\le B}\|_{S_4}\), followed by the \(\ell^4\) triangle over weighted levels. This uses no power loss and absorbs a term with exponent \(.01587+o(1)\) into an existing \(.016\) budget. This bound does not omit arbitrary right additive nonunits from the complementary matrix, or assert that any earlier exact signed mask commutes with this new rank projection.

[Gauss progression and rational exponent audit](check_native_d8_right_low_conductor_projection.py).
