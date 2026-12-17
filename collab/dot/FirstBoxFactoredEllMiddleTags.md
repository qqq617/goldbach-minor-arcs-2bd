# Middle ell-divisor tags via disjoint shifted short Fourier windows

This is an estimate on the **actual signed tags** of 4c12e45d in the factored primitive parent. It pays \(A^{.0156}\le\delta\le A^{.10}\) on the regular both-active ell-dual (and the same estimate tolerates its two additive axes). Larger tags were paid before completion in 4c12e45d. The small tags, including \(\delta=1\), genuinely remain.

## 1. Exact shifts of the restricted p-residue

Keep the notation \(j=dp,\ (d,p)=1\), \(R=rr'\), \(C=-AB\overline R\bmod j\), and \(a=d\bar g_p\). In particular \(p\) is the actual auxiliary integer, \(d\) is still a true prime, and \((p,Ag)=1\). Expand only the exact residue indicator \(x\equiv a\pmod\delta\), \(\delta\mid p\). In the local shifted ell-completion of 4c12e45d, one has
\[
 e_p(-\nu\bar g)\,{\cal S}_{j,\delta}(\nu,C;a)
     =\frac1\delta\sum_{s\bmod\delta}
       e_p(-v\bar g)\,S_j(v,C),\qquad
                       v=\nu+s j/\delta .
\]
Indeed the additive residue phase on \(x\) shifts the first Kloosterman index by \(s j/\delta\). Its scalar \(e_\delta(-s a)\) combines with \(e_p(-\nu\bar g)\) because \(a=d\bar g_p\). This is an exact expansion of the genuine \(p/\delta\) gate, not replacement by an unrestricted p-Kloosterman. Both active exclusions \(d\nmid\nu,\ (p/\delta)\nmid\nu\) are independent of \(g\), and equivalent to \(d\nmid v,\ (p/\delta)\nmid v\), since the shift \(j/\delta\) is a multiple of both integers. They can be retained before Cauchy.

The true real ell-Poisson arch is still \(\widehat W(P\nu/j)\), with the **unshifted** \(\nu\). Effective \(|\nu|\ll FS A^\eta\) can be used after the exact identity, with arbitrary power tails by Schwartz decay on the original ell cap. This also bounds tails after summing the polynomial-size shift and tag counts. For each fixed \(j,\delta\) the map \((s,\nu)\mapsto v\bmod j\) is injective on these translated windows. In fact \(\nu\)-differences have size \(o(j/\delta)\), since throughout \(\delta\le A^{.10}\),
\[
                  \frac{FS A^\eta}{j/\delta}
                  \ll A^{\sigma-q_*+.10+\eta}=o(1).
\]
Here \(q_*=\log_A(PS)\). If two translates coincide modulo \(j\), their \(\nu\)-difference is a multiple of \(j/\delta\), so it is zero, and then the shifts agree modulo \(\delta\). This includes both signed halves of \(\nu\) and wrap at \(v\bmod j=0\). No interval in \(v\) independent of \(j\) or \(\delta\) is presumed.

## 2. The actual common g packet

Use the real mode separation of 4c12e45d before applying this estimate. After fixed right modes, the remaining ell cap \(W(\ell/P;d,p,g)\) is smooth in the normalized variables, including \(g/G\); \(u=d+\ell g\) has an ordinary smooth positive \(u/N\) cap, with \(G P/N\ll 1\). Its Fourier transform in the ell variable is Schwartz uniformly with scaled \(g/G\) derivatives, so one can Fourier separate the \(g/G\) variable on its compact signed dyad. Explicitly, integrate common Fourier modes in \(g/G\) with coefficients depending on \(d/N,p/S,\nu/(FS)\), uniformly integrable in the mode (with arbitrary Schwartz decay in the last variable). Smooth caps and the unit gate \((u,j)=1\) are not confused: the former are in \(W\), the latter has already become the exact unit \(x\) in the Kloosterman sum. The earlier enlargement dropped the \(A\)-unit at \(u\) only positively; no additional \(g\)-arithmetic condition is now left except \((g,p)=1\) (the true \(d\) exceeds \(|g|\)). Right weights are independent of the moving \(d,p,g,j,\nu,\delta\) after the fixed common modes.

At each such mode the actual g array is therefore
\[
 H_p(v)=\sum_{\substack{g\ {\rm in\ its\ signed\ dyad}\\(g,p)=1}}
                         a(g)e_p(-v\bar g),\qquad |a(g)|\ll_\epsilon A^\epsilon ,
\]
up to smooth bounded scalar factors in the other variables. This is valid for a true composite \(p\) as well. The signed \(g\)-range has diameter \(O(G)<p\), so its retained inverses are distinct modulo \(p\). On any translate of an effective window of length \(O(FS A^\eta)\), absolute squared mass is therefore \(O_\epsilon(A^\epsilon FSG)\) by complete residue Parseval and counting the bounded number of partial periods relative to \(\lceil FS A^\eta/p\rceil\). This packet bound is uniform in \(j,s\), and it does not replace the unit gate by a prime assumption. Both-active exclusions can only reduce this positive mass.

## 3. Weighted Kloosterman energy and middle-tag normalization

For a fixed common right-mode pair let \(\mathcal G_j(v)\) be the actual sum of \(S_j(v,-AB\overline{rr'})\) over the distinct right primes \(r,r'\), \(r,r'\nmid j\), and their two original \(b,b'\) weights, with \(B=b r'-b'r\). The modes may give distinct smooth cap families on the two slots. Opening \(S_j\) in \(x\) shows
\[
 \sum_{v\bmod j}|\mathcal G_j(v)|^2
   = j \sum_{x\bmod j}^{*}
       \left|T_1(j,A\bar x)\overline{T_2(j,A\bar x)}
                   -T_{\rm diag}(j,A\bar x)\right|^2 .
\]
Here \(T_i(j,y)\) is the genuine prime inverse table with the \(i\)-th fixed cap \(b\sim K\), and \(T_{\rm diag}\) is the identical-true-prime part of their product. Signs in \(y\) may be incorporated in both fixed caps. The actual \(A\)-unit gate at \(j\) makes \(A\bar x\) a unit permutation; no zero coordinate is introduced.

Use pinned #516(1) on \(j\asymp NS\) with full right table, \(H_{\rm test}=K\), whose range \(SK<NS<S^3\) has slack. It bounds each fourth moment by \(A^\epsilon (NS)^2(SK)^2(1+S/N)\). Cauchy gives the same cross-family bound. For the diagonal, a single right slot is \(O_\epsilon(A^\epsilon K)\), and the pointwise sum of absolute slots over the true primes is \(O_\epsilon(A^\epsilon S)\) at every \(y\ne0\bmod j\) by the ordinary nonzero-class b-Poisson divisor count (#548/#585). Thus \(|T_{\rm diag}|\ll_\epsilon A^\epsilon S K\), also with different cap families by Cauchy. Finally
\[
 {\cal M}_{\rm full}:=\sum_{j\asymp NS}\sum_{v\bmod j}|\mathcal G_j(v)|^2
              \ll_\epsilon A^\epsilon N^2 S^6 K^2.
\]
Indeed the product term gains the factor \(j\asymp NS\) from Parseval and \(S/N\ge1\); the diagonal term from its pointwise bound is \(O_\epsilon(A^\epsilon N^3 S^5K^2)\), smaller. This is a weighted fourth-moment input on the fixed original prime/cap families: no right subset depending on \(v\) or \(j\), apart from its native unit gate at \(j\), is inserted.

For one \(\delta\), put
\[
 {\cal M}_{\delta}=\sum_{\substack{d\asymp N,\ p\asymp S\\
                        \delta\mid p,\ (d,p)=1}}
                         \sum_{v\bmod dp}|\mathcal G_{dp}(v)|^2 .
\]
Keep the true original \(d\)-support as a subset in this bound. The square norm of the g array over the actual shifted windows is at most \(A^\epsilon (NS/\delta)\,\delta\,FS G=A^\epsilon NF G S^2\): there are \(O(NS/\delta)\) pairs \((d,p)\) because \(p\) is a smooth integer restricted to multiples of the genuine \(\delta\); the \(\delta\) is the exact number of shifts. By the injectivity just proved, the other Cauchy factor is at most \({\cal M}_\delta^{1/2}\), with no \(\sqrt\delta\) loss. Multiplying by the true prefactor \(P/(j\delta)\asymp1/(FS\delta)\) gives
\[
 |\mathscr T_\delta|\ll_\epsilon
       A^\epsilon\,\frac{\sqrt{NG/F}}{\delta}\,{\cal M}_\delta^{1/2}.
\]
The sign \(\mu(\delta)\) may be retained in the expression and taken absolutely in this bound. At fixed \(j\) the choices of \(p,d\) and of \(\delta\mid p\) are divisor-many, so
\(\sum_\delta{\cal M}_\delta\ll_\epsilon A^\epsilon{\cal M}_{\rm full}\).
In particular a repeated \(j\) factorization is not assigned an independent complete energy in this final sum. Cauchy in \(\delta\ge D_0\) using \(\sum_{\delta\ge D_0}\delta^{-2}\ll D_0^{-1}\) and the displayed \({\cal M}_{\rm full}\) proves the normalized cost
\[
       \ll_\epsilon A^\epsilon\,
             \frac{K}{\sqrt{N D_0}}\sqrt{G/F}
                      \quad\text{against }N^2S^3.
\]
Take \(D_0=A^{.0156}\). The worst exponent in the enclosing box is
\(z/2+\sigma+q_*-1-.0078\le-.000090\).
All real mode and Schwartz losses can be chosen below the strict margin.

For comparison, at \(\delta=1\) there is **no** \(D_0\) gain. What would suffice for that exact short packet is
\[
 \sum_{d,p}\sum_{\substack{|\nu|\ll FS A^\eta\\
                          d\nmid\nu,\ p\nmid\nu}}
                 |\mathcal G_{dp}(\nu)|^2
        \ll_\epsilon N^3 S^6\,A^{-\epsilon}.
\]
This is a sufficient energy target, not an estimate proved here; full Parseval above leaves the factor \(K^2/N\). No right-prime covariance or both-active small-tag bound is asserted.

[Finite composite-p shift, wrap, and Parseval checker](check_first_box_ell_middle_tags.py).
