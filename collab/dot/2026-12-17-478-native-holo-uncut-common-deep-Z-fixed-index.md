# #478 uncut common mixed cusp: fixed-index sharpening to whole \(Z\le A^{-.094000}\)

This independently strengthens the simpler [whole deep \(Z\le A^{-.115000}\) comparison](2026-12-17-478-native-holo-uncut-common-deep-Z.md), which remains valid without the sharpening below. Take its exact uncut common two-column geometry, original \(\kappa=2\), formal physical d=E=1, unit b, trivial terminal, no auxiliary, original Hecke divisor one, main left denominator p, actual near physical deficits and moderate Hankel dyads. Keep its actual third inverse Hecke join and smooth geometric f dyad, with all the same Mellin/cusp conventions. There is **no** character, \(f_0\), or geometric x/k unit submask. The new whole cutoff is \(Z\le A^{-.094000}\) on exactly that remixed Bessel scale. The temporary left-index unit condition below is only a spectral proof split and its error is bounded independently in the same Kuznetsov formula.

## 1. Third join and genuine sparse left nonunits

At the fixed true initial \(\delta\mid A\) and second \(b\mid A/\delta\), the left geometric index is \(A_b x\), \(A_b=A/(\delta b)\). For this actual x use
\[
              \rho(A_b x)=
           \sum_{d_3\mid(A_b,x)}\mu(d_3)\lambda(A_b/d_3)\rho(x/d_3).
\]
At fixed \(d_3\), put \(x'=x/d_3\) and \(A'=A_b/d_3\). This gives a restriction of the actual common sequence \(\alpha_n\) at \(n=b d_3 x'\) with its Mellin factor, not a new normalized density. All \(\delta,b,d_3\) are A-supported and unit L because \(A\perp L\). The normalized first and second sequence norms remain bounded by the natural upper \(\|\alpha\|_2,\|\beta\|_2\), \(\|\alpha\|_2^2\ll_*N_1pH\), \(\|\beta\|_2^2\ll_*N_2/G\), where \(N_1=\delta Y/\mu,\ N_2=K/\lambda\).

The difference between restricting \(x'\perp L\) and keeping all x′ is paid separately. If a true prime \(p_0\mid L\) divides x′, then \(p_0\mid n=b d_3 x'\). For \(p_0\nmid p\), count actual multiples of \(p_0\) in each p residue and use the complete p-period norm \(O(p^2H)\) of the left Kloosterman array. This gives norm-square at most
\[
 O_*\big((1+N_1/(p p_0))p^2 H\big)
   \ll_* N_1pH\, A^{-.145153},
\]
using \(N_1/p\gg_* A^{.145153}\) and \(p_0\asymp S\). Any allowed tiny upper enlargement of the dual cap is absorbed in the usual allowance. For \(p_0\mid p\), the actual left local first argument is unit by the original \(\ell\)-gate. On \(n=0(p_0)\) its local Kloosterman sum is precisely \(-1\). At the other prime \(q_1=p/p_0\), complete Parseval and \(\ell\)-residue multiplicity give a full \(q_1\)-period norm \(O(q_1^2 H(1+H/q_1))\). Repeating over the actual n multiples of \(p_0\) costs \(O(1+N_1/p)\); relative to \(N_1pH\) this is \(O_*((1+H/q_1)/p_0^2)\), stronger than the preceding .145153 saving. These are upper bounds on the original sequences before any merged Hecke product or \(x'\)-unit replacement. They work for the actual shortened \(b,d_3\) restrictions and all real mode multipliers because those are unit-modulus or uniformly bounded on their fixed original compact dyads.

Bound these sparse differences in the exact same spectral formula by the simpler whole deep argument, with its one \(A^{7/64}\) Hecke factor on \(\lambda(A')\). Its exceptional buffer \(X_0=A^{.130000}\) still exceeds \(1/Z\) at the top .094 dyad and still makes \(Z\max(1,(ZX_0)^{-2\theta_0})\le A^{-.094000}\) on the entire deeper tail. All x′ nonunits are therefore strongly small: the maximal exponent is \(.003423+7/64-.094000-.145153/2=-.0537785\). No original physical criterion or differently scaled spectral sparse axis is imported.

## 2. True fixed-index factor and the common mixed coefficient product

For the remaining \(x'\perp L\), use \(\rho_\infty(x')=\rho_\infty(1)\lambda(x')\) in a Hecke basis outside L. On the Maaß term (regular or exceptional), the fixed normalized coefficient now is exactly \(\rho_\infty(A')=\lambda(A')\rho_\infty(1)\), not the pointwise multiplier bound \(A^{7/64}\). Inverse \(d_3\) is kept as its true divisor. At the other canonical cusp \(W_D\), the same outside-L Hecke operator commutes with the Atkin–Lehner map, so
\[
           \lambda(x')\,\rho_{W_D}(k)
                 = \sum_{j\mid(x',k)} \rho_{W_D}(x'k/j^2).
\]
This works for old lifts chosen only to diagonalize the outside-level Hecke operators, and for arbitrary true k, including nonunit k. It is an identity of actual normalized Fourier coefficients and not a squarefree-level newform replacement. If conjugations are reversed, conjugate the same identity; the unramified eigenvalues are real in the trivial character basis.

For each fixed genuine j, set \(x'=j m,\ k=j n\) in this product and form the actual coefficient array at \(m n\), carrying the original \(\alpha_{b d_3j m},\beta_{j n}\) and their Mellin multipliers. At fixed product, the number of pairs is at most its divisor count, so the \(\ell^2\) norm is
\[
      \ll_* \|\alpha_{b d_3j\,\cdot}\|_2\,\|\beta_{j\,\cdot}\|_2.
\]
Then sum j **outside** this fixed-j estimate by Cauchy, using
\(\sum_j\|\alpha_{b d_3j\,\cdot}\|^2\ll_*\|\alpha\|^2\),
\(\sum_j\|\beta_{j\,\cdot}\|^2\ll_*\|\beta\|^2\).
These are actual restrictions to multiples and only cost the individual divisor multiplicity of nonzero indices. No claim is made that triples \((x',k,j)\) for one product are jointly divisor-level. Every resulting product has length at most \(N_1N_2/j^2\), up to the already arbitrary small polynomial dual tails. The mixed-cusp large sieve is at the **actual \(W_D\) cusp** for this one product sequence; the other side remains the fixed coefficient at infinity at \(A'\). There is no same-space identification between distinct primes t.

## 3. Exceptional gain, and separate treatment of all other spectra

Use the exact compact f-dyad Mellin and Bessel estimates of the .115 proof. Its regular Maaß test costs \(O_B(Z(1+|r|)^{-B})\) with summable real Mellin polynomial, apart from harmless \(\log Z\). At a real spectral height dyad, [Pascadi Lemma G](https://arxiv.org/html/2404.04239#S3) controls \(\sum |\rho_\infty(A')|^2/\cosh(\pi r)\) by \(O_*((1+|r|)^2)\): \((A',L)=1\), \(\mu(\infty)=1/L\) and \(\sqrt{A'}/L\ll1\). Lemma H at \(W_D\) gives the product coefficient norm times \(\big((1+|r|)^2+N_1N_2/L\big)^{1/2}\). Cauchy and the actual real decay thus cost \(O_*(Z\sqrt{1+N_1N_2/L}\,\|\alpha\|_2\|\beta\|_2)\).

For the exceptional part use precisely [Pascadi Lemma G (3.28)](https://arxiv.org/html/2404.04239#S3.SS4) on \(A'\), with \(X_*=c L^2/A\) for a sufficiently small absolute c. Its permitted \(X\) is at least a constant times \(L^2/A'\) by the actual unit first index and \(\mu(\infty)=1/L\), and \(A'\le A\); the fixed-index normalized right-hand side is \(O_*(1)\). This controls the genuine weighted \(\sum_j X_*^{2\theta_j}|\rho_{j,\infty}(A')|^2\). On the product side use ordinary Lemma H at \(W_D\), no exceptional gain assumed for its longer merged coefficient. The same-sign Bessel transform has absolute \(Z^{1-2\theta_j}\) with harmless log, so applying Cauchy after extracting the fixed-index weight gives
\[
  \ll_*
 Z\,\max\!\left(1,\left(\frac{Z^{-2}}{X_*}\right)^{\theta_0}\right)
  \sqrt{1+N_1N_2/L}\ \|\alpha\|_2\|\beta\|_2,\qquad
                  \theta_0=\frac7{64}.
\]
The \(\cosh(\pi r_j)\) factor on this spectrum is bounded above and below, consistent with (3.28). The exponent of X* in the residual is not doubled when the fixed moment is square-rooted. This is the genuine improvement: \(A^{7/64}\) is **not** charged on this main unit Maaß contribution.

Holomorphic forms (all even weights, including 2) and continuous spectrum can use the simpler .115 argument without the product merge, now at \(Z\le A^{-.094}\): Deligne and the normalized unitary Eisenstein Hecke bound give only a subpower on \(\lambda(A')\); the holomorphic factorial and real continuous decay (including their exact \(r=0\) limit) give \(O_*(Z)\). Their exact strict exponents are already bounded by \(.003423-.094000\). The sparse discarded left nonunit terms in §1 were paid **before** using this improved mixed product; nothing about their spectra is inferred merely from deleting them.

## 4. Exact combined normalization and strict .094 threshold

The native relative exterior \(\sqrt{\mu\lambda}/(\delta\sqrt{A p^2 YK})\) times \(\|\alpha\|_2\|\beta\|_2\) is \(1/\sqrt{\delta A R G}\). Multiplying by the true merged large-sieve cost \(\sqrt{1+N_1N_2/L}\ll_*\sqrt{\delta YK/(\mu\lambda L)}\) cancels \(\delta^{-1/2}\) exactly. Indeed the natural full length product \(N_1N_2/L\gg1\) on the physical near-equalities; even on a shortened piece use its natural upper \(\sqrt{\delta YK/(\mu\lambda L)}\). After the four free prime choices and same original scalar, the merged prefactor is
\[
 A^{-u-v^\sharp} S^4 \sqrt{\frac{YK}{A R G\,\mu\lambda L}}
             \ll_* A^{4\sigma-.5+.001000}.
\]
Here \(RL\asymp S^6/H\), \(YK\ll_*(F S^6/H)A^{u+v^\sharp}\), \(F/G\ll_* A^u\), and \((\mu\lambda)^{-1/2}\le A^{.001000}\). The original physical factor is used **once** and covers these two deficits jointly. No diagonal spectral bound is counted a second time in the normalization; the original target is \(RA\sqrt{KY/A}\) throughout.

Put \(z_*=-\log_A Z\) for this new arch parameter, not the original scalar \(z=M_0/(HS^2)\). Since \(X_*\asymp L^2/A\), its exponent in A is \(8\sigma-1\). For \(z_*\ge .094000\) we have \(2z_*>8\sigma-1\) throughout the source box. The final exceptional relative exponent is
\[
 4\sigma-\tfrac12+.001000-z_*+
           \tfrac7{64}\big(2z_*-(8\sigma-1)\big),
\]
so it decreases strictly on the full deeper tail (\(-1+2\theta_0<0\)). At the top endpoint \(z_*=.094000\) the exact worst corner is \(-.001640625\). This exceeds all fixed tiny archive/Schwartz allowances. Regular Maaß lack the final exceptional factor and are also paid. The resulting .094 bound is on **all actual deep new geometry** on its same original scopes, not a spectral-only selector or an inherited small original modulus cut. The remaining ordinary \(Z>A^{-.094000}\) and large \(f_0\) weighted sign is not solved here.

[Exact corners, sparse axis ledger and fixed Hecke join checker](check_478_uncut_common_deep_Z_fixed_index.py).
