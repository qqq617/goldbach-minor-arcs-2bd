# True signed Fricke return: large reduced nonquadratic cofactor at b=1

This is a scoped replacement for the withdrawn same-cusp inference in 501fdad2/3fecffdf. The original one-missing leading term retains its primitive \(W_{\mathcal L}\) sign. The return below is at its **actual opposite cusp**, and pays only the nonquadratic primitive geometric sector on complete smooth **reduced** cofactor dyads \(\Sigma\ge A^{.0568}\), under Dirichlet GRH, for \(b=1\). It includes full nonunit inputs. There is no division into active/inactive characters at the right primes of \(\mathcal L\) in this actual chart. No all-quadratic, shorter-cofactor, \(b>1\), full-new, or original positive-square conclusion is asserted.

## 1. The original Fricke sign survives Hecke compression

Use the smooth-Fricke \(a_0=1\) comparison, \(b=1\), and the true one-missing leading term of 295833ff. The missing prime r swaps its two raw old slots; after this swap, the exact original \(W_{r\mathcal L}\) still descends to \(W_{\mathcal L}\) on the primitive cusp \(f\) of level \(\mathcal L=t s_1s_2\). Before and after the true leading multiplier \(\lambda_f(r)\) is merged into \(Ak\), the signed spectral term contains \(\eta_\mathcal L(f)\). This sign was legitimately ignored only in earlier **positive spectral Cauchy** comparisons. It is kept here as the coefficient at the cusp 0, scaled by
\[
      W_{\mathcal L}=\begin{pmatrix}0&-1/\sqrt{\mathcal L}\\
                                     \sqrt{\mathcal L}&0\end{pmatrix}.
\]
At the original primitive forms this is exactly \(\rho_{f,0}(y)=\eta_\mathcal L(f)\rho_{f,\infty}(y)\).

Use the original signed scalar \(-QP_*\sqrt{\mathcal L}\,r/(r+1)^2\), original \(n,k\) sign dyads \(J,T\), and real mode extraction of 295833ff:
\[
    Z_0=\frac{4\pi\sqrt{AJT}}{N\sqrt{S\mathcal L}},\qquad
    d/N=(Z_0/x)\sqrt{(|n|/J)(|k|/T)}(r/S)^{-1/2}.
\]
The original \(w_d(d/N)\widehat W_h(nP_*/d)\) is separated while \(x\asymp Z_0\) remains the original Bessel argument. Normalize the three bounded real variables, and \(D_X/D\) in its later true dyad, before using summable real modes. By the exact Hecke join/inverse and the \(qD_X\) pooling of 8df79471 §1, one has the actual fixed \(A'=A/(D_Av_0)\), signed variable \(\varsigma y=\operatorname{sgn}(nk)n'R\), \(n',R>0\), \(R=r|k'|\), lengths \(J_*\ll J/D,\ Y\ll ST/D\), and
\[
    \gamma_\mathcal L(y)=\sum_{n'R=y}a(n')g_\mathcal L(R),
      \qquad \sum_\mathcal L\|g_\mathcal L\|_2^2\ll_* S^4K^4 .
\]
The original fixed \(A\)-supported progression tags on n' remain exact; divisor-wise recovery of r and the other product factors is inside the same positive coefficient norm. Both \(A',y\) are units at \(\mathcal L\). Both original arguments were r-units and the r-insertion is unramified, as before. The synthetic coefficient is not physically q-pooled: at every fixed \(D_X\) its right norm square is \(\ll_* E_\mathcal L/D_X\) and its n'-length \(\ll J/D_X\), so any estimate with \(\sqrt{J_*}\|g\|_2\) sums with \(D_X^{-1}\). The signed Maaß parity after Hecke transport remains \(\varsigma\); the original same-sign holomorphic contribution is transported at its own exact normalized Hecke coefficients and exact holomorphic transform. There is no identification of a Maaß-only spectral projection with the full geometry.

The common compact x-test \(\phi(x)\) has the actual original positive-size support \(x\asymp Z_0\) and the summed scaled-derivative bounds of its extracted modes. It is **not** the positive-square 005c test. Its Maaß, holomorphic and Eisenstein Bessel transforms are precisely those in [Pascadi Proposition E](https://arxiv.org/html/2404.04239#S3.SS3) for the stored sign, as the spectral basis normalization is unchanged and \(W_\mathcal L\) was not removed. With the trivial original character and the parity-reflected signs, the transported spectral arguments can be placed as \(\overline{\rho_{f,\infty}(A')}\rho_{f,0}(\varsigma y)\).

## 2. Exact old and continuous restorations at the opposite cusp

Restore the full level-\(\mathcal L\) spectral basis at the genuine pair of cusps \(\infty,0\), and subtract the exact restored blocks, with the same \(\phi\). At a missing p of \(\mathcal L\), a primitive f from the smaller level has the two raw degeneracy lifts. Its inverse Gram is the normalized two-by-two of 295833ff; because both arguments \(A',y\) are p-units, only the original unscaled entry can be seen at infinity, and the Fricke operation swaps the two lifts at 0. Thus the selected inverse Gram entry is the **opposite** one
\[
    \frac{-\gamma_p}{(p+1)(1-\gamma_p^2)},\qquad
    \gamma_p=\frac{\sqrt p\,\lambda_f(p)}{p+1},
       \qquad \ll p^{-3/2+\theta},\quad\theta=7/64 .
\]
At unchanged primes the genuine primitive cusp signs are unitary. The same tensor calculation applies to holomorphic oldforms; for the trivial-character, squarefree \(\mathcal L\) Eisenstein expansion every primitive family is level one (the equal-central-character inducing pair at a primitive Eisenstein conductor has square conductor), so all three lift factors are the same opposite offdiagonal, with \(\lambda(p)=p^{it}+p^{-it}\). This is the Plancherel-normalized old Gram calculation of 216d5dec, not a same-cusp \(1/p\) diagonal.

For \(j=1,2,3\) extra missing primes the descended level is \(\asymp S^{3-j}\). On the restored blocks use the same two-column absolute estimate as before, with the actual fixed index \(A'\) prime to that descended level and variable length \(\ll JST\). Fixed-index/ordinary spectral sieve and the original smooth \(\phi\) bound use \(1+Z_0^{-2\theta}\) on the exceptional spectrum; high spectral height has rapid decay because \(Z_0\ll_*\!1\), and no exceptional factor is required for holomorphic or continuous. At level one the latter may alternatively use its direct divisor-sized coefficient and the true short arch integral. The relative restoration size against \(C^2(SK)^2\) is
\[
  \ll_* \frac{PS}{N^2}\sqrt J\,S^{-j(3/2-\theta)}
            \left(1+\frac{\sqrt A}{S^{3-j}}\right)^{1/2}
            \left(1+\frac{JST}{S^{3-j}}\right)^{1/2}
            \left(1+Z_0^{-2\theta}\right).
\]
This follows after Cauchy over the actual \(O(S^3)\) triples and the genuine coefficient energy; the synthetic per-path bound sums harmonically. With \(z=\log_A N,\sigma=\log_A S,q_*=\log_A(PS)\) and \(u=\log_A JT\in[0,U]\), \(U=2z+4\sigma-1\), use the convex endpoints with \(Z_0^{-2}\ll_*A^{U-u}\). The three worst exponents are \(-.180799765625,-.3480140625,-.46515859375\). These signed additions and subtractions are strict independently of any geometric cofactor selections.

## 3. Literal opposite-cusp geometry and full-input normalized Gauss factors

For \(\gamma=\begin{psmallmatrix}a&b\\\mathcal L c&v\end{psmallmatrix}\in\Gamma_0(\mathcal L)\), the matrix \(\gamma W_\mathcal L\) has lower-left \(v\sqrt{\mathcal L}\), upper-left \(b\sqrt{\mathcal L}\), and lower-right \(-c\sqrt{\mathcal L}\). The determinant gives \(-\mathcal L b c\equiv1\bmod v\), so \(v\) is an \(\mathcal L\)-unit. Conversely for any \(v>0\) prime to \(\mathcal L\) and \(b\bmod v\) a unit, this condition determines c modulo v and one can take \(a=(1+\mathcal L bc)/v\); the two stabilizer translations change the representatives by the two independent integral shifts of b and c. Taking \(u=\mathcal L b\bmod v\) gives the exact classical sum
\[
 \frac{S_v(A'\overline{\mathcal L},\,\varsigma n'R)}
            {v\sqrt{\mathcal L}}\,
 \phi\left(\frac{4\pi\sqrt{A'n'R}}{v\sqrt{\mathcal L}}\right).
\]
The bar is essential in this scaling, as in the normalized Fricke case of [Kıral–Young, §2.3 and Proposition 2.6](https://arxiv.org/pdf/1710.00914#page=5). The index at the primitive form is still \(A'\); its product by the inverse in the Kloosterman sum is only a modular argument. The actual aperture is
\[
   v\asymp \frac{\sqrt{A'J_*Y}}{\sqrt{\mathcal L}\,Z_0}
      \ll_* NS ,
\]
because \(A'J_*Y/(AJT)\ll_* S\). Crucially the external factor \(1/\sqrt{\mathcal L}\) remains in front of the whole arithmetic expansion.

An inducing primitive character now has modulus \(w\mid v\), \(v=w s\), with **no fixed \(\mathcal L\) factor in w**, and \((v,\mathcal L)=1\). Its full-input Gauss formula, without assuming any unit condition at v, is
\[
 G_v(U,\chi)=\tau_w(\chi)\sum_{\substack{g\mid s\\g\mid U}}
                    g\mu(s/g)\chi(s/g)\overline\chi(U/g).
\]
This follows by the extra s-unit Möbius expansion and completing the progression of length \(s/d\) for the removed d. The two factors have the same \(\chi\), not conjugate factors; use \(\varphi(v)^{-1}\sum_\chi G_v(U,\chi)G_v(\varsigma n'R,\chi)\). Choose the actual integer lift \(U=A'\overline{\mathcal L}_v\). Since \(g_0\mid s\mid v\), \(g_0\mid U\) is exactly \(g_0\mid A'\), and the reduced first argument character is \(\overline\chi(A'/g_0)\chi(\mathcal L)\). This remains true with any modular inverse representative, since \(v/g_0\) is a multiple of w on such a term.

For the two Gauss slots write \(g_0\mid A',g_1\mid n'R\), \(g=(g_0,g_1)\), \(g_0=g a,g_1=g b_1\), \(D_0=[g_0,g_1]=g a b_1\), and \(s=D_0 h\). Then \((v,\mathcal L)=1\) implies all these divisors are \(\mathcal L\)-units. The Möbius factor is exactly
\[
   \mu(D_0/g_0)\mu(D_0/g_1)\,\mu^2(h)1_{(h,a b_1)=1},
\]
and the cofactor character is \(\chi(a b_1)\chi^2(h)\); omit only its true nonunit zero terms. The full normalization in the geometric sum is the external \(\mathcal L^{-1/2}\), times \(\tau_w(\chi)^2/(w\varphi(w))\), times
\[
    \frac{1}{a b_1}\frac{D_0}{\varphi(D_0)}
       \frac{\varphi((w,D_0))}{(w,D_0)}
       \frac{1}{h\varphi(h)}\prod_{p\mid(D_0,h)}(1-p^{-1}).
\]
Indeed \((w,h)=1\) on nonzero terms and \(\varphi(w s)=\varphi(w)\varphi(s)(w,s)/\varphi((w,s))\). Overlap of \(D_0\) with \(w\) and of \(D_0\) with h at the equal valuation primes is allowed. The latter Euler factor and all actual unit gates are retained in the h-average. The reduced modulus scale \(h\asymp\Sigma\) obeys \(W D_0\Sigma\ll_* NS\) on smooth dyads \(w\asymp W\). The fixed sign \(\varsigma\) is an unchanged \(\chi\) factor.

## 4. Nonquadratic large reduced cofactor and actual normalized margin

Separate the same fixed compact real \(\phi\) in the log of \((n'/J_*)(R/Y)(W/w)^2(\Sigma/h)^2\) at fixed \(D_0\), so the h-cutoff becomes a smooth bounded Mellin weight and the actual original scale \(x/Z_0\) is maintained. Fourier moments are summable by the scaled derivatives of \(\phi\). For \(\chi^2\) nonprincipal, the signed smooth h-sum at fixed \(\chi,w,g_0,g_1\) and real mode is \(\ll_*\Sigma^{-3/2}\), by Dirichlet GRH exactly as in a75f114a. The \(\mu^2(h)h/\varphi(h)\) Dirichlet series factors into \(L(z,\chi^2)\) and an Euler product convergent on \(\Re z>1/2+\varepsilon\); the fixed forbidden \(a b_1\mathcal L\) primes and the possible \((D_0,h)\) local factors only modify those finite Euler factors by subpower bounds. This uses the genuine possibly imprimitive nonprincipal square character and the true s-related unit holes, with \(h^{-2}\) supplying the normalization. It neither assumes \((D_0,h)=1\) nor uses GRH on an additive twist.

Allocate \(a_1=(g_1,R)\), \(d_1=g_1/a_1\), so \(R=a_1R_0,\ n'=d_1 n_0\), \((d_1,R_0)=1\), and \(n'R/g_1=n_0R_0\) exactly. The allocation and original fixed A-supported divisibility labels are independent of w and h. The actual short smooth n-sum with nonprincipal \(\chi\) is \(\ll_*\sqrt{J_*/d_1}\), using its divided progression and Dirichlet GRH. The right primitive family over \(w\asymp W\) has ordinary additive spacing \(\gg W^{-2}\), giving right squared sieve \(W^2+Y/a_1\). Cauchy over at most \(O(W^2)\) characters and the actual \(1/W\) absolute size of the outside normalized Gauss factor give the linear right factor \(W+\sqrt{Y/a_1}\). The \(g_0\) and \(g\) choices are divisor-many and \(\sum_{b_1}1/b_1\ll_*\!1\); for each \(b_1\) there are divisor-many \(a_1\). This disposes of all fixed divisor modes without any right support claim on the synthetic column. The whole named signed geometric sector per \(\mathcal L\) therefore is
\[
       \ll_* \sqrt{J_*}\|g_\mathcal L\|_2\,
          \frac{W+\sqrt Y}{\sqrt{\mathcal L}\,\Sigma^{3/2}} .
\]
It applies also to the clean unit case, where \(g_0=g_1=1\). At fixed synthetic \(D_X\), the same proof sums with the true harmonic prefactor, and no expansion of its signed coefficient into physical q-divisibility is used.

The normalized scalar and level norm again give \(PS\sqrt J/N^2\). By the actual opposite-cusp \(\mathcal L^{-1/2}\),
\[
 \frac{W+\sqrt Y}{\sqrt{\mathcal L}\,\Sigma^{3/2}}
       \ll_* \frac{N}{\sqrt S\,\Sigma^{5/2}}
                +\frac{\sqrt K}{\Sigma^{3/2}} .
\]
Here \(WD_0\Sigma\ll_*NS\) and \(Y\ll KS^3\), and possible true \(D_0,D_X\) savings were discarded. At \(\Sigma\ge A^{.0568}\) the two correlated worst normalized exponents are exactly \(-.005725\) and \(-.012465\). This is strict with .000325 margin against the unchanged \(-.0054\) target. It is a selection of complete smooth reduced-cofactor dyads in this full-input expanded geometry, not a smoothness or independence assertion for a separately imposed arbitrary physical mask. The omitted quadratic, shorter-cofactor, and other original spectral branches remain separate.

[Opposite-cusp scaling and convex corner checker](check_first_box_ell_fixed_index_opposite_cofactor.js).
