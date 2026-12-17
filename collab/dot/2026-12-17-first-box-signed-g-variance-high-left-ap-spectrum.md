# Original signed \(g\)-variance: a paid high left AP Fourier slice

This is an alternative **positive Fourier clipping** in the unchanged variance \({\cal V}\) of 5540f239 (the second Cauchy outside \((u,r,\ell)\), applied to the original signed #517 expression). It proves that the left AP Fourier values above \(\sqrt F A^{.0085}\) are affordable (with a stronger optional \(.008\) threshold) in that full positive variance. The remaining flat-spectrum variance is open. This is not an intersection with the separate \(g\ne g',p\ne p'\) selection, and it is not a statement about \(S_6\) or \(D_8\).

Use the size and weight conventions of 5540f239 and [534 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/534-the-unique-short-direction-in-the-first-box.md). In particular \(F=N/P\), \(H\asymp_{\log}P S^2/M\), \(r,p\asymp S\) are actual primes with \(p\ne r\) and \(r\nmid A\), the broadened \(u\asymp N\) may be composite, \(0<\ell\asymp P\), \(1\le g\ll_{\log}F\), and \(d=u-\ell g\) remains a true left prime in the original interval. The right coefficients and digit hats are the fixed common mode of 5540f239. Short truncation \(0<|a|\ll_{\log}H\) is allowed with the usual arbitrary-power tail. Throughout, polynomially many logarithmic powers are included in \(A^\epsilon\).

## 1. Exact packet factorization and clipping

Only \((u,\ell)=1\) can contribute to \({\cal V}\): otherwise \(d=u-\ell g\) has a common factor with \(\ell\), incompatible with true primality and \(d>\ell\). Also \(\ell,u<r,p\). The original phase factors as
\[
 e_{ur}(Aag\,\overline{dp})
       =e_{ur}(-Aa\,\overline{\ell p})\,
         e_r(Aa\,\overline{\ell p d}),
 \tag{1}
\]
since \(g/d=(u/d-1)/\ell\). For \(\nu\bmod r\), use the exact mode packets
\[
 \rho_{u,r,\ell}(\nu)
 =\sum_{\substack{p,a\\a/p\equiv\nu\ (r)}}\psi_p(a/H)\,
                   e_u(-Aa\,\overline{r\ell p}),\qquad
 R_{u,r,\ell}(\nu)
 =e_r(-A\nu\,\overline{u\ell})\sum_g b_g\alpha_d e_r(A\nu\,\overline{\ell d}).
 \tag{2}
\]
The sum inside the square in \({\cal V}\) is exactly \(\sum_\nu \rho(\nu)R(\nu)\). In particular \(\rho(0)=0\), but permitting \(\nu=0\) in upper bounds for \(R\) is harmless. The true \(b_g,\alpha_d\), their original supports, and the exterior nonnegative smooth \(U(u/N)W(\ell/P)\) are unchanged. The local coefficients reflect both \(u\) and \(r\); no independent arbitrary labels are introduced.

Put \(T_0=\sqrt F A^{.0085}\), and let \(R^{\rm hi}=R\,1_{|R|>T_0}\), \(R^{\rm flat}=R\,1_{|R|\le T_0}\) for each actual \((u,r,\ell)\) and \(\nu\). Define \({\cal V}_{\rm hi}\), \({\cal V}_{\rm flat}\) to be the same positive squares with \(R^{\rm hi}\), \(R^{\rm flat}\), respectively. The goal here is
\[
                    {\cal V}_{\rm hi}\ll
                          N^2 S^3 F\, A^{-.0064225+\epsilon}.
 \tag{3}
\]
This proves that the bound of size \(N^2 S^3 F A^{-\delta}\) for the **whole** \({\cal V}_{\rm flat}\) would suffice in this route. In fact for any fixed \(\eta>0\), the exact pointwise split before squaring gives
\({\cal V}\le(1+\eta){\cal V}_{\rm flat}+(1+\eta^{-1}){\cal V}_{\rm hi}\).
There is no claim that this frequency selection commutes with the repeated-\(p\) or repeated-\(g\) selections in the separate signed expansion.

## 2. Original right packet moment, including composite \(u\)

For fixed \(u,r\), write \(Z(t)=\sum_\nu|\sum_{p,a:\,a/p=\nu(r)}\psi_p(a/H)e_u(-A\bar r\, t a/p)|^2\). The actual \(\rho\) uses \(t=\bar\ell\bmod u\). This is an injection on the allowed \(\ell\)-interval since \(\ell\ll P<u\); **complete \(t\)**, not the possibly noninjective image \(-A\bar r\,t\), to all residues. This bounds the positive sum of \(Z(t)^2\) by its complete sum. There is no need to force \((A,u)=1\).

Each \(\nu\)-packet has at most \(O_{\log}(H)\) records \((p,a)\): for each \(a\), the condition fixes \(p\bmod r\), with only \(O(1)\) choices in the true prime interval. There are \(O_{\log}(SH)\) records in all, hence \(O_{\log}(S H^2)\) pairs within their own packets. For such a pair write \(a p'-a' p=r k\), \(|k|\ll_{\log}H\), and similarly \(b q'-b'q=r k'\). Expand \(Z\overline Z\). Complete additive orthogonality in \(t\) allows precisely
\[
                        u\mid A\,(k q q'-k' p p').
 \tag{4}
\]
If the integer in parentheses is nonzero, the actual artificial integer \(u\) has divisor-level multiplicity, before the full factor \(u\asymp N\) from orthogonality. This costs \(O(A^\epsilon N S^2 H^4)\) at every fixed \(r\).

If \(k=k'=0\), exact equality of the original reduced fractions with true right primes and nonzero short numerators forces \(p=p',a=a'\) and \(q=q',b=b'\). The number of such pairs of records is \(O_{\log}((SH)^2)\). If the expression in (4) is zero and \(k,k'\ne0\), both \(p,p'\) and \(q,q'\) are distinct within each pair (otherwise the short nonzero digits in one packet agree). Also \(|k|,|k'|<p,p',q,q'\). Thus \(k/(pp')=k'/(qq')\) are reduced fractions; equality fixes the unordered prime pair and the signed quotient. For each order \(a p'-a'p=r k\) admits at most one true short pair, since any two differ by multiples of \(p,p'\), respectively. The nonzero-rational equality therefore has only \(O_{\log}(SH^2)\) paired records. These exact rational collisions cost \(O(A^\epsilon N^2 S^2 H^2)\) at fixed \(r\). Allowing arbitrary bounded coefficients in the fixed right cap does not alter any step. Summing over the actual \(r\)'s yields
\[
                         \sum_{u,r,\ell} Z(\bar\ell)^2
    \ll A^\epsilon N^2 S^3 H^2(1+H^2/N).
 \tag{5}
\]

## 3. Exact algebraic-root inverse energy lemma

Fix a positive integer \(k\), to be 10 or 11 below. Let \({\cal G}\) be the whole containing \(g\)-interval of size \(O_{\log}(F)\). At a complex algebraic number \(w\) of degree \(O_k(1)\) and minimal polynomial of height \(F^{O_k(1)}\) (powers of \(\log A\) may enlarge this), consider exact equalities
\[
                 \sum_{i=1}^{k}(w-g_i)^{-1}
                  =\sum_{i=k+1}^{2k}(w-g_i)^{-1},
         \quad g_i\in{\cal G},\quad w\ne g_i .
 \tag{6}
\]
The number of these labelled equalities is \(O(A^\epsilon F^k)\), uniformly in such \(w\).

To prove it, put \(K=\mathbb Q(w)\), \(D=[K:\mathbb Q]\), and let \(L\ne0\) be the leading coefficient of a primitive integer minimal polynomial. Then \(\beta=Lw\) is an algebraic integer, by the monic polynomial obtained from the substitution. All conjugates of \(\beta\) have size \(F^{O_k(1)}\) by the elementary root bound. The nonzero integral ideals \(I_g=(\beta-Lg)\) consequently have positive integer norm \(F^{O_k(1)}\). Divide (6) by the common \(L\). At each prime ideal, the largest denominator valuation of \(\beta-Lg_i\) must occur on at least two **slots**, since a unique least valuation of a summand in a zero sum is impossible. This argument allows any repeated \(g\)'s.

For each prime-ideal valuation level make a set \(J\) of the slots whose valuation reaches the level. Every nonempty \(J\) has \(|J|\ge2\). Place that prime-ideal level in a variable \(I_J\). The resulting integral ideal tuple has
\[
                          I_{g_i}=\prod_{J\ni i} I_J.
\]
On the projection consisting of those ideal variables incident with slot \(i\), there are only \(O(A^\epsilon F)\) possibilities: choose \(g_i\), then factor \(I_{g_i}\) among a bounded number of labels. Indeed the ideal divisor count is at most \(\tau(\mathrm{Norm}(I_{g_i}))^D\), since each rational prime has at most \(D\) prime ideals above it. This is a uniform divisor-level bound at the indicated polynomial height; it does not depend on the field discriminant. The number of possibilities for the entire ideal tuple is at most the product of the \(2k\) projection sizes to the power \(1/2\). This is the elementary finite two-cover case of Shearer: in a fixed variable order, expand the entropy of each incident projection by the chain rule, replace each conditioning set by all preceding variables, and use that every \(I_J\) is observed at least twice. Apply this to the uniform measure on the finite support of allowed ideal tuples. Finally a fixed product ideal determines \(g_i\) up to \(2D\) choices, because \(|\mathrm{Norm}(\beta-Lg_i)|\) is the absolute value of a nonconstant polynomial in \(g_i\) of degree \(D\), with leading coefficient \((-L)^D\). This proves the claimed uniform bound. All zero denominators were omitted before the argument; there is no convention for \(1/0\).

## 4. Joint inverse AP energy across the actual projection levels

Let \(E_k(w;r)\) count equalities like (6) in \(\mathbb F_r\), omitting \(g_i\equiv w\); all containing \(g\)'s are distinct as residues when their integer labels differ. With \(w=u/\ell\bmod r\), the mod-\(r\) subgroup entries of (2) are \(d^{-1}=\ell^{-1}(w-g)^{-1}\). Scaling the frequency by \(A/\ell^2\) permutes its residues, and complete additive orthogonality gives
\[
       \sum_\nu|R_{u,r,\ell}(\nu)|^{2k}
                       \ll A^\epsilon r E_k(u/\ell;r).
 \tag{7}
\]
In particular this is a positive upper bound for the actual signed prime coefficients, not a replacement of true primes in their signed sum.

The needed joint estimate is
\[
 \sum_{u,r,\ell} E_k(u/\ell;r)^2
 \ll_k A^\epsilon N S P F^{2k}
          \left(1+\frac{F^k}{N}+\frac{F^{2k}}{NS}\right).
 \tag{8}
\]
We give the common-root and bad-prime counts explicitly. For each labelled tuple \(g_1,\ldots,g_{2k}\), cancel matching slots via their signed multiplicities \(c_g\in[-k,k]\). If all are zero, there are \(O_k(F^k)\) such tuples. Otherwise form the numerator polynomial after using **only** the nonzero signed multiplicities:
\[
        P_{\mathbf g}(w)=
              \sum_{g:\,c_g\ne0} c_g
                   \prod_{h:\,c_h\ne0,\ h\ne g}(w-h).
 \tag{9}
\]
Its degree is at most \(2k-2\), because \(\sum c_g=0\); its height is \(F^{O_k(1)}\). It is nonzero even modulo every actual \(r\): evaluating at any one active pole gives a unit, since the \(g\) residues are distinct and \(0<|c_g|\le k<r\). The original finite-field equality requires *all* original denominators to be units, including canceled slots; under that condition it is equivalent to vanishing of (9).

At each possible root modulo a fixed true \(r\), at most \(O(P)\) pairs \((u,\ell)\) occur, rather than \(N\) or \(NP\): each \(\ell\) determines \(u\bmod r\) and the broadened \(u\)-interval has length \(O(N)<r\). Double identity tuples give the first term \(NSP F^{2k}\); one identity and one nontrivial polynomial give \(O(A^\epsilon S P F^{3k})\) by the root count just noted.

For two nontrivial polynomials, divide out their integer contents and take their primitive gcd \(G\) over \(\mathbb Q\), with primitive coprime quotients. All integer factor heights are \(F^{O_k(1)}\): their leading coefficients are bounded by the original leading coefficients by Gauss's lemma, their roots are among the original bounded roots, and their degrees are bounded. The resultant of the two coprime quotients is a fixed nonzero integer of polynomial height (with the usual nonzero constant cases). The primes dividing this resultant, the contents or any marked leading coefficients are exceptional for this pair of polynomials. There are only \(A^\epsilon\) such \(r\)'s, and even there (9) is nonzero modulo \(r\) and has boundedly many roots. This costs \(O(A^\epsilon P F^{4k})\) over all pairs.

At any other \(r\), a shared finite-field root is a root of the reduction of their common factor \(G\). Factor \(G\) into irreducibles over \(\mathbb Q\). If a factor is linear with an integer root \(g_0\) occurring in either tuple, its possible residue \(g_0\bmod r\) is invalid in the original energy, even if that slot was canceled in (9). Other irreducible factors are counted by their complex roots, all legitimate for the two exact equalities (6); any further modular unit exclusions only reduce the count. The number of modular roots of an allowed factor is at most its degree, hence at most its number of distinct complex roots. For each fixed complex root, the number of legitimate tuples is \(O(A^\epsilon F^k)\) by §3. The number of incidences of tuples with complex roots is \(O_k(F^{2k})\), each nontrivial tuple having at most \(2k-2\) roots. Thus the count of two tuples at a common legitimate algebraic root is \(O(A^\epsilon F^{3k})\). Multiplying by \(O(S P)\) bounds this entire good-prime contribution. The three resulting pieces give (8).

## 5. Power budget and the actual sufficient remainder

Let \(B_{u,r,\ell}=\sum_\nu |R(\nu)|^2 1_{|R(\nu)|>T_0}\). By (7) and (8),
\[
 \begin{split}
 B_{u,r,\ell} &\ll A^\epsilon r T_0^{-2(k-1)} E_k(u/\ell;r),\\
 \sum_{u,r,\ell} B_{u,r,\ell}^2
   &\ll A^\epsilon N^2 S^3 F\,A^{-4(k-1)\eta}
                \left(1+\frac{F^k}{N}+\frac{F^{2k}}{NS}\right),
      \qquad T_0=\sqrt F A^\eta .
 \end{split}
\]
At each row Cauchy in \(\nu\) bounds the high square by \(Z(\bar\ell)B_{u,r,\ell}\); Cauchy over \((u,r,\ell)\) and (5) give the relative bound
\[
 \frac{{\cal V}_{\rm hi}}{N^2 S^3 F}
  \ll A^\epsilon \frac{H}{\sqrt F}\,(1+H^2/N)^{1/2}
              \left(1+\frac{F^k}{N}+\frac{F^{2k}}{NS}\right)^{1/2}
                A^{-2(k-1)\eta}.
 \tag{10}
\]
For \(k=10\), the two exponents of the extra factors are at most \(-.011700,-.033535\) respectively, and \(\eta=.0085\) gives relative exponent \(-.0064225\). For an optional stronger threshold, take \(k=11,\eta=.008\): the controlling exponent in the extra factor is \(22 f-z-\sigma>0\) throughout the box, since \(11 f>\sigma,z\). Also \(2h-z>0\) throughout. The precise exponent of (10) is then
\[
                   \tfrac{23}{2}z+12\sigma-\tfrac{17}{2}q-2.16
                   \le -.002605 .
\]
These calculations use the eight closed vertices in 534 and \(f=z+\sigma-q,\ h=z+\sigma+q-1\). The clean \(k=10\) case proves (3); the \(k=11\) case pays the same high slice with the smaller cutoff and relative exponent \(-.002605\), with the indicated extra energy loss included. The actual remaining sufficient bound is for the positive \({\cal V}_{\rm flat}\) with the full original \(\rho\) and \(R\,1_{|R|\le T_0}\) in (2), for either independently fixed cutoff. It has not been obtained.

[Finite polynomial, ideal specialization, packet and corner audit](check-first-box-signed-g-variance-high-left-ap-spectrum.py).
