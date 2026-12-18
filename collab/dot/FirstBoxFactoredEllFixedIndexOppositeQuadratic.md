# Entire quadratic primitive part in the true signed Fricke return at b=1

Use the corrected actual opposite-cusp \(b=1\) linear comparison of b8b0453e, including its signed spectral restoration, the actual modular bar \(\overline{\mathcal L}\), and the unchanged external \(1/\sqrt{\mathcal L}\). The result here concerns **only** the globally quadratic primitive inducing characters (including the trivial conductor) in that geometry. It includes both signs of the original y, every reduced cofactor, and full nonunit inputs. This uses Dirichlet GRH and an actual w-average; it is not the withdrawn same-cusp quadratic argument. There is no reinstatement of an inactive-\(\mathcal L\) selector, since the true integer modulus is prime to \(\mathcal L\).

## 1. Both signs give a genuinely nonprincipal quadratic w-twist

Retain the exact original compact \(\phi\)-test at \(x\asymp Z_0\), \(A'>0\) dividing \(A\), and the actual signed integer \(\varsigma y=\varsigma n'R\), \(n',R>0,\ \varsigma=\pm1\). Both actual arguments are units at the three true level primes \(\mathcal L\). The genuine integer modulus is \(v=w s\), \((v,\mathcal L)=1\); its Kloosterman kernel is \(S_v(A'\overline{\mathcal L},\varsigma y)/(v\sqrt{\mathcal L})\). In the full-input Gauss expansion retain \(g_0\mid A'\), \(g_1\mid y\), \(g_0,g_1\mid s\),
\[
     g=(g_0,g_1),\quad g_0=g a,\quad g_1=g b_1,
     \quad D_0=[g_0,g_1]=g a b_1,\quad s=D_0 h ,
\]
with all the exact Gauss and unit factors of b8b0453e. In particular neither \(g_i\) nor g contains a prime of \(\mathcal L\).

If \(\chi^2=1\) is primitive at w, the true \(\tau_w(\chi)^2=w\chi(-1)\). Its factors from the two reduced inputs, including the modular bar at the first argument, are \(\overline\chi(A'/g_0)\chi(\mathcal L)\overline\chi(\varsigma y/g_1)\). The two Gauss cofactors multiply by \(\chi(a b_1)\chi^2(h)\). Thus after the exact unit gate \((h,w)=1\), the combined quadratic numerator is
\[
     Z_q= -\mathcal L(A'/g_0)(\varsigma y/g_1)a b_1
         = -\varsigma\mathcal L A' y/g^2 \ \in \mathbb Z\setminus\{0\}.
\]
The factor from \(\chi(-1)\) is essential. **At every retained prime \(p\mid\mathcal L\), \(\nu_p(Z_q)=1\)**: \(\mathcal L\) is squarefree and \(p\nmid A'yg\). This proves \(Z_q\) is never a square, also when \(A'=1\) and the original signed y is negative so that \(Z_q>0\). If \(Z_q<0\) the same conductor argument applies. Hence on odd arguments its Kronecker character \((Z_q/\cdot)\) is genuinely nonprincipal, not a character made trivial by later conditioning on a residue class.

## 2. Signed w averaging with the exact full-input Euler weights

At fixed h and the actual other labels take a whole smooth dyad \(w\asymp W\) and a complete reduced dyad \(h\asymp\Sigma\). Write \(w=2^\eta w_0\) with \(w_0\) odd squarefree; \(\eta=0,2,3\) and the fixed primitive options at \(2^\eta\) (two when \(\eta=3\)). At every odd prime dividing \(w_0\) there is exactly the primitive quadratic Legendre factor, so the product on \(Z_q\) is exactly \((Z_q/w_0)\). Keep both odd residue classes of \(w_0\) unrestricted; classical odd/even parity of the multiplicative character is not a gate in this full-input multiplicative expansion. The bounded \(W\) and conductor-one case are allowed.

Separate the genuine real \(\phi\) cap in the compact log coordinate at the same \(V=w D_0 h\) scale as in the corrected return, so \(w/W\) only enters a common smooth Mellin weight with summable mode moments. The original signed side and all fixed g-labels are retained during the w-sum. The \(1/\varphi(w)\) factor from the actual Gauss normalization has weight \(w_0^{-1}(w_0/\varphi(w_0))\) up to its fixed 2-part. The overlap factor is exact:
\[
  \frac{\varphi((w,D_0))}{(w,D_0)}
       =\prod_{p\mid(w,D_0)}(1-p^{-1}).
\]
Fix its 2-part and at odd primes expand as \(\sum_{e\mid\operatorname{rad}(D_0),\,e\mid w_0}\mu(e)/e\). The conditions \((w,h\mathcal L)=1\) and the reduced argument unit gates are preserved: the latter are intrinsic to \(\chi(Z_q)\), while \(h,\mathcal L\) are fixed exclusions. For every actual e progression and fixed Mellin mode, apply Dirichlet GRH to the signed \(\mu^2(w_0)(Z_q/w_0)(w_0/\varphi(w_0))\) sum with \(e\mid w_0\). As in the corrected nonquadratic proof, its Euler series after \(w_0=e\,w_1\) is a nonprincipal Dirichlet L-function times the exact forbidden-prime factors and an absolutely convergent Euler correction for \(\Re z>1/2+\varepsilon\). Squarefreeness keeps \((w_1,e)=1\); any incompatible fixed unit tags give zero. This costs \(\ll_*(W/e)^{1/2}\) on each nonempty divided smooth dyad, and the factor \(1/\varphi(w)\) gives \(W^{-1}\). Sum the actual \(1/e\) coefficients, giving \(\ll_* W^{-1/2}\). This proof allows nonunits in the original two arguments: it requires only the exact reduced-character conditions, and treats both true 2-adic choices independently. The \(\mu(s/g_i)\) signs and \(D_0\)-dependent h-Euler factors stay fixed when w varies.

## 3. Product lengths and actual normalized bound

Allocate \(a_1=(g_1,R)\), \(d_1=g_1/a_1\) as in b8b0453e. For each fixed original n', R and h apply the signed w-bound above, then use the actual n-count \(O(J_*/d_1)\) and restricted R-column \(O(\sqrt{Y/a_1}\|g_\mathcal L1_{(g_1,R)=a_1}\|_2)\) in linear absolute value. A nonempty true divided cap has length \(\gg1\) up to fixed arch constants; otherwise its contribution is zero. The exact \(h^{-1}\varphi(h)^{-1}\) weights sum to \(O_*(\Sigma^{-1})\). Thus per \((g_0,g_1,a_1)\) the bound is
\[
  \ll_* \frac{J_*\sqrt Y\|g_\mathcal L\|_2}
             {\sqrt{\mathcal L}\sqrt W\,\Sigma\ a b_1\,d_1\sqrt{a_1}} .
\]
Here the Fricke \(1/\sqrt{\mathcal L}\) and the *single* \(1/\varphi(w)\) after the quadratic Gauss identity have both been used. The product of actual modulus lengths is \(W D_0\Sigma\asymp V\), where
\[
     V\asymp\frac{\sqrt{A'J_*Y}}{\sqrt{\mathcal L}Z_0},
     \qquad
      \frac1{\sqrt W\Sigma}\asymp
                     \frac{\sqrt{D_0}}{\sqrt V\sqrt\Sigma}.
\]
Since \(d_1\sqrt{a_1}\ge\sqrt{g_1}\) and \(D_0/g_1=a\), the complete gcd weight is at most \(1/(\sqrt a b_1)\). Fix the divisor-many \(g_0\mid A'\) and \(g\mid g_0\); then a is fixed, \(b_1\) sums harmonically, and \(a_1\mid g_1\) is divisor-many. None of these counts assumes independence of n' and the original q-prime digits. The bound per \(\mathcal L\), even with \(\Sigma\gg1\) unrestricted, is therefore
\[
   \ll_* J_*\sqrt{\frac{Y}{\mathcal L V}}\|g_\mathcal L\|_2
       \ll_* J_*^{3/4}Y^{1/4}
              \mathcal L^{-1/4}(A')^{-1/4} Z_0^{1/2}
              \|g_\mathcal L\|_2 .
\]

For the exact final scale use \(v_0=v_n v_k\), \(A'=A/(D_Av_n v_k)\),
\(J_*\ll J/(D_Av_nD_X)\), \(Y\ll ST/(v_kD_X)\), and
\(Z_0\asymp\sqrt{AJT}/(N\sqrt{S\mathcal L})\) in the original \(b=1\) signed transform. Thus
\[
  J_*^{3/4}Y^{1/4}\mathcal L^{-1/4}
                  (A')^{-1/4}Z_0^{1/2}
      \ll_* \frac{J\sqrt T}{\sqrt{N\mathcal L}}\,
                   (D_Av_n)^{-1/2}D_X^{-1}.
\]
The exact \(v_k\) powers cancel; dropping them before this correlated calculation could incorrectly enlarge the bound. Physical \(D_X\) pooling already precedes any spectral absolute, so at its dyad keep the true \(D^{-1}\) saving or drop it harmlessly. In the synthetic column the extra true factor \(D_X^{-1/2}\) in its right norm sums together with \(D_X^{-1}\), without a physical q-support assumption. Since \(\mathcal L\asymp S^3,\ J\lesssim F,\ T\lesssim KS^2\), the original scalar and level norm give, relative to \(C^2(SK)^2\),
\[
  \ll_* \frac{PS}{N^2}\frac{J\sqrt T}{\sqrt N S^{3/2}}
       \ll_* \frac{\sqrt{S K}}{N^{3/2}}
       \le A^{-.208515+\varepsilon}.
\]
Thus the true quadratic portion in the actual signed Fricke return is strict on all these dyads. The genuinely nonquadratic short reduced cofactor is untouched, as are the other original spectral branches.

[Quadratic numerator, allocation and correlated corner checker](check_first_box_ell_fixed_index_opposite_quadratic.js).
