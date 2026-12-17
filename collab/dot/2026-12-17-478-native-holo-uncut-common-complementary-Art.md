# #478 uncut common mixed cusp: absorb all Art-supported modulus powers before the selected characters

This is a compatible enlargement of the [all-X selected complementary characters](2026-12-17-478-native-holo-uncut-common-complementary-characters.md) in the exact [two-common-column rank-one orientation](2026-12-17-478-native-holo-uncut-two-common-columns.md). Same original \(\kappa=2\), formal physical \(d=E=1\), unit b, no auxiliary, trivial terminal, original Hecke divisor one, main left additive denominator p, original physical and moderate Hankel scopes, both exact Hecke joins and the four genuine primes. The final relative exact divisor is \(D=sr'\), raw \(C=rt f\), geodesic \(c=C\sqrt D\), with \(f\perp D\). This f is only the **final common mixed-cusp** cofactor; there is no original b, X or reduced-conductor mask.

Write \(f=a f_0\), where \(a\) is the full part of f supported on primes dividing \(A r t\), and \(U=rt a\). Thus \((f_0,U)=1\), \(C=U f_0\). At each fixed true second Hecke divisor b let \(A_b=A/(\delta b)\). Keep the completed-index condition \((x k,f_0)=1\); automatically \((A_b,f_0)=1\). Expand characters **only at \(f_0\)** and retain any at most \(A^{.050000}\) of them independent of x,k and of the local matrix entries, although allowed to depend on the actual outer labels, f and t. There is no restriction now on r,t or A sharing f, and no restriction on either Kloosterman argument at U. In particular all true-prime powers and all A-supported ramification in U are handled without choosing a local spectrum there. The generic unselected \(f_0\) family and residual \((xk,f_0)>1\) are not asserted.

## 1. Exact CRT and rectangular left-period correction

The parent mixed trace \(S_C(A_b x\overline D,k)\) factors into
\[
 S_U(A_b x\overline{D f_0},\,k\overline{f_0})\;
 S_{f_0}\!\left(1,\,A_b x k\,\overline{D U^2}\right).
\]
The second identity uses the genuine unit condition at \(f_0\); at \(f_0=1\) it is simply 1. The first pair CRT scales are units and share no prime with U. Character expansion of the second gives Gauss coefficients \(O_*(1)\) and separate unit characters multiplying the x/k sequences. No \((x,k)\)-dependent family is permitted. The first factor at U may have a **nonunit** initial dilation \(A_b\). Do not use ordinary square U-residue operator norm after duplicating rows.

Put \(d_a=(A_b,U)\le a\), \(U_x=U/d_a\). Since \(A\perp L\), \(d_a\) is supported only on the A-primes in a, but no minimal valuation agreement with \(A_b\) is imposed. The first factor is x-periodic modulo \(U_x\), k-periodic modulo U. On these **rectangular** residue spaces its op norm is at most U: open the unit residue z modulo U, multiply the right Fourier transform of size U by the unit \(\overline{f_0}\), and let the left variable see only \(\bar z\bmod U_x\), with its unit multiplier \(\big(A_b\overline{D f_0}/d_a\big)\bmod U_x\). The quotient is well-defined by taking any integer lift of the unit factor, and is a genuine unit modulo \(U_x\). Reduction and inversion have fibre cardinality at most \(d_a\), so the middle grouping operator has norm at most \(\sqrt{d_a}\). The norms of the two unnormalized additive Fourier transforms are \(\sqrt U,\sqrt{U_x}\), and their product with \(\sqrt{d_a}\) is U. This proof also includes \(U_x=1\) and zero left/right entries; no primitive assumption at U appears.

For actual compact x,k intervals of lengths \(X_1,X_2\), their residue grouping then gives
\[
 U\sqrt{(1+X_1/U_x)(1+X_2/U)}
       =\sqrt{(U+d_a X_1)(U+X_2)}
       \ll_* a\sqrt{N_1N_2}.
\]
The rightmost inequality uses the same natural dual upper lengths \(X_i\ll_*N_i,\ N_i\gg rt\) as in the parent, and \(d_a\le a\). The count covers each short dyad and both integer interval endpoints. It is important that the loss is only a, not \(a\sqrt{d_a}\). The characters at \(f_0\) and the unit restrictions there can be incorporated into the two independently grouped coefficients; none changes this bound.

## 2. Full Bessel and exact supported-cofactor compensation

Use the very same all-X log-product Mellin separation of the **complete** \(J_1(4\pi Z\sqrt{u v})\), with total coefficient norm \(O(\min(1,Z))\) and modulus-one factors in x,k. Here \(Z=F_2/(a f_0)\) with \(F_2=\sqrt{A_b X_1 X_2}/(rt\sqrt D)\) on actual fixed outer scales. At fixed a, the final geometric measure pays
\[
 \sum_{f_0\ge1}\frac{\min(1,F_2/(a f_0))}{rt\sqrt D\,a f_0}
      \ll\frac{1+\log(2+F_2)}{rt\sqrt D\,a}.
\]
If \(F_2/a<1\) use the convergent tail directly, with no extra endpoint. This cancels exactly the a in the rectangular operator estimate. Polynomial height a is **not** counted freely: for each fixed tiny \(\varepsilon>0\) and fixed sufficiently large B,
\[
 \#\{a\le A^B:\operatorname{rad}(a)\mid A r t\}
 \le A^{B\varepsilon}\prod_{\lambda\mid Art}(1-\lambda^{-\varepsilon})^{-1}
          = A^{B\varepsilon+o(1)}.
\]
The product is \(A^{o(1)}\) uniformly in the allowed primes, since \(\log\prod(1-\lambda^{-\varepsilon})^{-1}\ll_\varepsilon\sum_{j\le\omega(Art)}(j+1)^{-\varepsilon}=o(\log A)\), using the distinct prime divisors and \(\omega(Art)=O(\log A)\). Choose \(\varepsilon\) after fixed B and strict saving. No new divisor-level estimate is being claimed for arbitrary a without its Art support.

The actual \(f>A^B\) tail of this **selected** branch can also be taken directly. Bound the full U sum by U, selected Gauss coefficients at \(f_0\) by \(O_\varepsilon(f_0^\varepsilon)\) each and \(J_1\ll F_2/(a f_0)\). All true polynomial dual caps, coefficient sums and family cardinality cost a fixed polynomial in A. The remaining double tail is bounded by a fixed polynomial times
\[
 \sum_{\substack{a f_0>A^B\\\operatorname{rad}(a)\mid A r t}}
       a^{-1} f_0^{-2+\varepsilon}
 \ \le\
 A^{-B\theta}\left(\prod_{\lambda\mid Art}(1-\lambda^{-1+\theta})^{-1}\right)
                 \sum_{f_0\ge1}f_0^{-2+\varepsilon+\theta},
\]
with fixed \(0<\theta<1-\varepsilon\). This is arbitrarily small by choosing B first, since the product is again \(A^{o(1)}\). The full unselected original geometric tail was already absolute under usual Weil; the selected tail here was not inferred by taking a subset of a signed sum.

With a canceled, the remaining calculation is identical to the parent: \(rt\sqrt D\asymp S^3\), \(\|\alpha\|_2^2\ll_*N_1pH,\ \|\beta\|_2^2\ll_*N_2/G\), exact exterior \(\sqrt{\mu\lambda}/(\delta\sqrt{A p^2 Y K})\), and four true prime choices. The resulting relative bound is
\[
      \ll_* A^{.050000}\,S\sqrt{\frac{YK}{\mu\lambda A R G}}
      \ll_* A^{3\sigma-.5+.052000},
\]
with strict original maximum \(-.005035\) before adjustable subpower slack. This is a genuine signed family with *all* local characters of the true-prime and A-supported part U, and \(t\mid f\) allowed. It does not solve the unrestricted characters on the remaining f₀.

[Exact rectangular Fourier and support check](check_478_uncut_common_complementary_Art.py).
