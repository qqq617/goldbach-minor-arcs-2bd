# A signed geometric-character reduction for the moving-column Maaß square

After the true one-missing-prime leading compression of 295833ff (also available in the full smooth-Fricke comparison), one may attempt a positive same-cusp Maaß square for the product of its short smooth n-column and its pooled long column. That moving long column is **not** common in the moving prime, and #438 is not used as a bound for it. Here Dirichlet GRH pays the exact geometric multiplicative-character sectors in which at least one of the three actual level-prime coordinates is principal. The genuine all-three-active part and the high missing-one bound remain open.

## 1. Actual comparison and finite same-sign test

Let \(\mathcal L=t s_1 s_2\) be the three distinct \(S\)-scale primes retained in the primitive level of one-missing, with true fixed base divisor \(B\mid b\) in the smooth-Fricke comparison. Use actual level \(B\mathcal L\). At each level a relevant **separated** coefficient has the form
\[
       C_{\mathcal L}(y)=\sum_{nR=y}f(n/J)\,g_{\mathcal L}(R),
\]
where \(n\) is a nonzero signed short n-coefficient (split signs), \(J\ll_\varepsilon A^\varepsilon F\), and \(R\) is the actual packed right index \(rk\), or a divisor-scaled version as in 295833ff, of aperture \(Y\ll_\varepsilon A^\varepsilon S T,\ T\ll_\varepsilon A^\varepsilon bKS^2\). The coefficient \(g_{\mathcal L}\) may depend in any way on the three level primes; in particular it is the genuine divisor-pooled right coefficient after any fixed product-divisor arm under consideration. Its \(\ell^2\) square is the actual pooled square, not a new Cauchy over q. Here \(n,R\) are always units at \(\mathcal L\): \(n\ll_\varepsilon A^\varepsilon F<\min(t,s_1,s_2)\), the missing r is outside these primes, and all original k's (and the exact Fricke correction, if used) are units there. Later fixed divisions in these products cannot introduce a common factor with \(\mathcal L\). Polynomially smooth real cap modes can be fixed before this square. If a product/inverse divisor imposes a division across \(nR\), fix its actual part dividing n and split the complementary finite coprimality gate into divisor sums; each resulting separated arm has the same form and no n-dependent long coefficient. The statement below is for such individual squares, with the original divisor or mode weights retained wherever the comparison uses them.

For the nonnegative low-real-Maaß cap use the actual finite sign test of pinned [moments/005c, (1)–(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/moments/005c-a-test-function-for-switching.md), as in [286, §3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/286-averaging-over-one-prime-of-the-level.md). We bound a **signed part of its geometric sum**, not the whole spectral norm. On a geometric \(Z\)-block it is made up of
\[
 \sum_{y,y'} C_{\mathcal L}(y)\overline{C_{\mathcal L}(y')}
 \sum_{l\ge1}
 \frac{S_c(y,y')}{c}\,\Phi_Z(4\pi\sqrt{|yy'|}/c),
       \qquad c=B\mathcal L l\asymp JY/Z ,
\]
with the original dyadic test and any frozen outer level weights. A fixed sign may be reflected to positive indices for the same sign square. The full 005c reversal uses a common sign convention; all the estimates here are absolute on the indicated **linearly extracted** subpart. No factorization across different levels is needed and we do not replace the t-dependent moving column by an arbitrary common column.

We need the geometric test itself separated, not a bare pointwise transform after choosing variables. As 005c proves, for small Z all scaled derivatives are \(O_D(A^\varepsilon Z^D)\). For \(Z\ge1\), it is \(x^{-1/2}\sum_\pm e(\pm x/(2\pi))a_\pm(x)\) with controlled scaled derivatives of \(a_\pm\). Expand it in the single compact logarithmic coordinate
\[
    s=\log(|y|/(JY))+\log(|y'|/(JY))
                       -2\log(c/(JY/Z)),
\]
with fixed compact padding. At \(Z\ge1\), \(\|F_Z\|_2\ll_\varepsilon A^\varepsilon Z^{-1/2}\) and \(\|F_Z'\|_2\ll_\varepsilon A^\varepsilon Z^{1/2}\): the size comes from \(x^{-1/2}\), and the leading derivative of \(e(\pm x/(2\pi))\) in this log coordinate costs only \(O(Z)\). The Fourier \(L^1\) on \(|\xi|\le Z\) is at most \(O(\sqrt Z\,\|F_Z\|_2)\) by Plancherel, and its tail at most \(O(Z^{-1/2}\|F_Z'\|_2)\) by Cauchy with \(\xi^{-2}\). Thus the total is \(O_\varepsilon(A^\varepsilon)\). The same argument split at 1 gives \(O_{D,\varepsilon}(A^\varepsilon Z^D)\) at small Z using the actual two geometric derivative bounds of 005c. Each extracted \(n^{i\xi}\) translates the Mellin transform of the smooth n-bump, without changing its \(L^1\) envelope. All relevant \(\xi\)'s can be restricted to a fixed power of A with arbitrarily small tails: the actual finite \(Z\)-range has fixed power endpoints, and higher derivatives give sufficiently rapid decay outside a larger polynomial cutoff. One can therefore apply conductor- and shift-uniform Dirichlet-GRH smooth character estimates later, with only \(A^\varepsilon\). Fixed smooth cap derivatives multiply the same estimates.

Write \(L_* = JY/(B S^3)\). It satisfies \(L_*/S\ll_\varepsilon A^\varepsilon (b/B) FK/S\ll A^{-.114315+\varepsilon}\). Thus \(l\gg S\) lies entirely in \(Z\ll A^{-.114315+\varepsilon}\), and is an arbitrary-power tail of the original geometric test, before any character classification. Indeed the raw bound after taking \(|S_c|/c\le1\) is \(O_\varepsilon(A^\varepsilon (JY)L_* Z^{D-1}\|C_{\mathcal L}\|_2^2)\): the y-aperture contributes \(JY\), and the integer l dyad contributes \(O(L_*/Z)\) if nonempty. All prefactors have fixed polynomial size and \(\|C_{\mathcal L}\|_2^2\ll_\varepsilon A^\varepsilon J\|g_{\mathcal L}\|_2^2\) by divisor compression. At the displayed strict small-Z cutoff we can make this an arbitrary-power tail by taking D large. This covers in particular \(l\) divisible by a right level prime. On the retained range take \(l<\min(t,s_1,s_2)\) after this tail; \(B\ll A^{.0054}\) was already smaller than these primes. In particular the three level primes occur exactly once in c. The 005c finite truncation is done first; any real spectral cap soft losses are subpower, and holomorphic terms are not being categorized by this Maaß test.

## 2. Exact unit reduction of every small-modulus nonunit stratum

For a term \(y=Rn,\ y'=R'n'\), let \(d_*=(y,y',c)\). The finite multiplicity formula is
\[
 S_c(y,y')=\frac{\varphi(c)}{\varphi(c/d_*)}
                     S_{c/d_*}(y/d_*,y'/d_*).
\]
The prefactor is at most \(d_*\). In the reduced modulus \(c/d_*\), whenever one argument is a p-unit and the other a nonunit, the local factor is zero at exponent \(\ge2\) (sum the last base-p digit in the local unit variable), and is \(-1\) at exponent 1. Let \(e_1\) be the product of those exponent-one primes dividing \(y/d_*\) but not \(y'/d_*\); let \(e_2\) be the reversed product and \(e=e_1e_2\). Both \(d_*,e\) are supported on the small part \(Bl\), not on \(\mathcal L\). The actual remaining modulus is \(c_0=c/(d_*e)\), with every prime of \(\mathcal L\) still present, and both arguments are units there. CRT divides each argument by the unit e modulo \(c_0\), and the removed factor is the exact sign \((-1)^{\omega(e)}\). The case \(e=1\) is included. This is a finite exact partition before estimating characters; no broader gcd mask is identified with it.

At each fixed admissible \((d_*,e_1,e_2)\), impose \(d_* e_1\mid R n\). Let \(a=(R,d_*e_1)\) and \(g=d_*e_1/a\); then \(n=g n_0\), and \(y/d_*=e_1(R/a)n_0\). The required unit gate at \(e_2\) separates into \(R/a\) a unit at \(e_2\) and \((n_0,e_2)=1\). Expand just this last gate by \(s\mid e_2,\ s\mid n_0\), so that \(n=g s n_1\). The other side has analogous \(a',g',s'\) and interchanged \(e_1,e_2\). Such s are units at \(c_0\). The remaining \(c_0\)-unit conditions are kept exactly by zero extension of the multiplicative characters. These constraints enforce the original \(d_*\) and e-orientation precisely, because after reduction at every prime of \(c/d_*\) at least one argument is now a unit, and it is exactly one at e. The fixed allocation and coprimality factors depending on R stay in \(g_{\mathcal L}(R)\); they do not restrict \(n_1\) except by the stated arithmetic division, character zero padding, and its smooth dyadic cap. The number of all these outer divisor arms is \(A^{o(1)}\) per c. On a nonempty arm \(g s\ll J\), and similarly \(g's'\ll J\). We do not assert that n was a unit at the whole c.

## 3. Actual geometric characters principal at a level prime

At the true unit pair modulo \(c_0\), expand \(S_{c_0}(1,uv)\) as \(\varphi(c_0)^{-1}\sum_{\chi\bmod c_0}\tau_{c_0}(\chi)^2\bar\chi(uv)\) with the chosen additive phase convention. Any extra CRT unit, role signs, and the exact factor from e are bounded scalar factors of the same arm. If \(\chi\) is principal at at least one of \(t,s_1,s_2\), its primitive conductor is at most \(c_0/\min(t,s_1,s_2)\). The imprimitive Gauss reduction gives
\[
                      |\tau_{c_0}(\chi)|^2\ll c_0/S .
\]
This includes possible zero imprimitive Gauss factors. The conductor statement uses the actual exponent-one status proved on the non-tail; the tail was not fed to it.

First take \(\chi\) nonprincipal globally. Under Dirichlet GRH the two n-sums in the arm obey \(O_\varepsilon(A^\varepsilon \sqrt{J/(g s)})\) and the analogous primed estimate. This is the usual shift of the Mellin integral for the Dirichlet L-function to \(1/2+\varepsilon\): for a nonprincipal primitive conductor \(f\mid c_0\), GRH gives \(L(1/2+\varepsilon+i u,\chi^*)\ll_\varepsilon (f(2+|u|))^\varepsilon\) after relabelling \(\varepsilon\). The inherited \(c_0\)-unit condition is included by the local imprimitive Euler factors, costing a subpower, not dropped in the n-sum. Both \(c_0\) and retained logarithmic modes have fixed power size in A. There is no pole in this Mellin shift for any globally nonprincipal character. The Mellin transform of the \(n_1\)-bump at its actual scale \(J/(g s)\), possibly multiplied by the extracted \(n_1^{i\xi}\), is rapidly decaying about its translated center. No GRH is applied to additive twists or unsmoothed n-conditions. Since the geometric choice kept the original rank-one n-dependence, the n-estimate can go into Cauchy for the two right character columns, not inside their prime labels.

Multiplicative Parseval on \(c_0\) bounds the first squared right factor, averaged over all \(\chi\), by
\[
 O\!\left(1+\frac{Y}{a c_0}\right)
       \sum_{\substack{R\\\text{actual first-side gates}}}|g_{\mathcal L}(R)|^2,
 \qquad
 \frac{Y}{a c_0}\ll \frac{g e_2 Z}{J}.
\]
The collision count is just the number of integer lifts of \(R/a\bmod c_0\) in its genuine aperture. It uses the *already packed* R coefficient, which can have depended on the moving level throughout. The primed factor has \(g'e_1Z/J\) instead. Because \(g,g'\ll J\), their geometric mean is \(O(\sqrt e(1+Z))\). Inserting the original \(1/c\), the \(\varphi(c)/\varphi(c/d_*)\le d_*\) factor, and the Gauss saving yields at most
\[
 O_\varepsilon(A^\varepsilon)\,
    \frac{d_*c_0}{c}\frac{J\sqrt e(1+Z)}{S}\|g_{\mathcal L}\|_2^2
 \ \ll_\varepsilon A^\varepsilon\frac{J(1+Z)}S\|g_{\mathcal L}\|_2^2.
\]
Here \(d_*c_0/c=1/e\), so the right collision loss is more than compensated even for composite \(Bl\). The globally principal term uses \(|\tau_{c_0}(\chi_0)|\le1\) and the trivial \(O(J)\) for both n-sums; the resulting \(J^2/c_0\) is smaller than \(J/S\) since \(c_0\ge\mathcal L\gg S^3\) and \(J\ll F\). The exact signs of the coefficient products have been kept until this named character component and spectral Cauchy. In particular the conclusion is not a deleting of geometric q-masks from an earlier positive square.

Finally sum \(l\asymp L_*/Z\) in each nonempty dyad. For \(Z\ge1\) the \(1+Z\) just compensates the \(1/Z\) in the l-count; for \(Z<1\) use the original \(Z^D\) arch. The aggregate size of this entire signed projected part, including divisor and Fourier sums, relative to the natural packed square \(J\|g_{\mathcal L}\|_2^2\) is at most
\[
        O_\varepsilon(A^\varepsilon)\frac{L_*}S
         \ll_\varepsilon A^\varepsilon \frac bB\frac{J K}{S}
         \ll_\varepsilon A^{-.114315+\varepsilon}.
\]
One can sum over the actual moving level L with its own \(\|g_{\mathcal L}\|_2^2\), freezing only scales and real modes. This removes **all principal-at-a-level-prime geometric characters** in this genuine positive comparison even though its second column moves. It supplies no estimate for the true all-three-nonprincipal χ sector, the full spectral norm, or the high missing-one leading term. The same statement is not being imported into any previously masked character or D8 norm.

[Finite local reductions, compression and power checker](check_first_box_ell_sampled_moving_gram_characters.py).
