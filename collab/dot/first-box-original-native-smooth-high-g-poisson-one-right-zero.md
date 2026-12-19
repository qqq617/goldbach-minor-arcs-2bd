# One literal right \(n\)-zero axis after unit-\(b\) \(g,\ell\) completion

**Scope.** In the same unrestricted raw smooth-high shifted comparison, take [the genuine shifted-\(\ell\) unit restriction], then [unit-\(b\) \(g\)-Poisson]. After the actual complete \(\ell\)-transform as in [the right-double-zero note], this pays the **full** \(t\mid n\) series for either true prime \(t\mid r\), with the other prime \(s=r/t\) not restricted in \(n\). In particular it does not impose \(s\nmid n\) before the exact inversion. The union of nonunit-\(n\) right axes is consequently strict by the separate \(r\mid n\) intersection. No dense \(n,b\)-unit bound is claimed.

Fix each genuine real mode and original smooth high shift \(j\) as in [the right-double-zero note]. Use the zero-free signed smooth \(g\) weight \(W_g\), the original \(\ell_0\) weight \(W_\ell\), \(\ell=\ell_0+j,\ d=u-\ell g\), actual \(c=ur=ust\), \(B=A\kappa\bar q\bmod c\), and unnormalized Kloosterman sums. The original positive \(d_0\) envelope is on \(d_0=u-\ell_0g\), stays at the same \(\ell_0\) in both weights, and is separated smoothly in \(\ell_0/P,g/G\) with bounded derivatives because \(PG/N\ll1\). No \(g=0\) row appears. All completions below retain the exact \(\ell_j\)-unit gates belonging to their current finite transform; after reducing the period to \(us\), the locally removed \(t\)-unit gate is not artificially restored.

## 1. Exact mixed reversion

Put \(n=t a\). At the true \(u\) prime the completed factor is \(S_u(a\bar s,-B\overline{st})\). At \(t\), [the right-double-zero note]'s exact root calculation gives
\[
 C_t(0;b,B)=T_t(B)-t\,1_{t\nmid B,\ b\equiv -B/u^2\bmod t},
 \qquad T_t(B)=1+t\,1_{t\nmid B}.
\]
Periodize \(\widehat W_g(b/r)\) over the **complete** \(b\)-classes \(b_s,b_t\) of \(r\). At fixed genuine \(g\), the resulting phase is \(e_s(-b_s\bar t g)e_t(-b_t\bar s g)\). Sum over unit \(b_t\): the constant term sums to \(-T_t(B)\) because \(g\) is a unit at the actual \(t\), and the collision term contributes \(-t\,1_{t\nmid B}e_t(Bg\overline{u^2s})\). This also handles \(B\equiv0(t)\); there is then no collision.

At \(s\) the actual completed factor, before summing \(b_s\), is
\[
 C_s(a;b,B)=
  \sum_{\ell,z\bmod s}^{*}
   e_s\!\left(a\bar u\,\ell+\bar{t\ell}
                    [b_s(u-z)+B(1/z-1/u)]\right).
\]
Summing all \(b_s\) with \(e_s(-b_s\bar t g)\) pins \(z=u-g\ell\), a **unit** at \(s\). Subtract the \(b_s=0\) term to retain the original unit-\(b\) test. This gives exactly
\[
 s\sum_{\substack{\ell\bmod s\\ \ell,u-g\ell\ \mathrm{units}}}
      e_s(a\bar u\,\ell+B g\overline{tu(u-g\ell)})
 -c_s(B)\sum_{\ell\bmod s}^{*}
      e_s(a\bar u\,\ell-B\overline{tu\ell}).
 \tag{1}
\]
The first sum excludes the actual \(\ell=0\) and \(u-g\ell=0\) roots; no complete Kloosterman formula with an unremoved extra root is substituted. In the second sum \(c_s(B)\) is exactly the complete \(z\)-sum, including \(B=0\bmod s\).

Combine (1) with the true \(u\) factor, then invert in \(a\) with period \(us=c/t\). The actual shift remains \(e(-aj/(us))\) on \(\widehat W_\ell(a/(us))\), so inversion returns \(W_\ell(\ell_0)\) with \(\ell=\ell_0+j\), not an independent new \(\ell_0\) test. At \(u\) the original complete coordinate only admits \(\ell\) units, and \(d\equiv-\ell g(u)\) makes the first inside phase \(Bg/(td)\) there. With the original global scalar \(1/(cr)\), the entire \(t\mid n\) contribution equals
\[
\begin{split}
 -\sum_{g,\ell_0}W_g(g) W_\ell(\ell_0)
 &\left[\frac{T_t(B)}{t^2}
   +\frac{1_{t\nmid B}}t e_t(Bg\overline{u^2s})\right]\\[-2pt]
 \times&\left[
   1_{(\ell d,us)=1} e_{us}(B g\overline{td})
  -\frac{c_s(B)}s\,1_{(\ell,us)=1}e_{us}(-B\overline{t\ell})
 \right].
\end{split}
 \tag{2}
\]
Indeed the first term of (1) contributes \(s\), the inversion contributes \(us\), and \((s)(us)/(cr)=1/t^2\). The second term lacks the factor \(s\). The two CRT spellings of the phase at \(us\) in (2) match (1) and the \(u\) sum without any extra phase. All signed \(g\)'s carry their original \(W_g\), and neither a signed integer \(b\) tail nor an \(a\) tail was cut during these exact periodic inversions.

## 2. The four paired pieces in the native weighted norm

Freeze the actual \(t\). Each leading factor in the first bracket of (2) has genuine harmonic size \(O(1/t)\); \(1_{t\nmid B}\) and the two subterms of \(T_t(B)\) are exact common inside labels at the freeze, since \(A,q\) are units at \(t\). The weights are not reinterpreted as an average over different primes.

For the first phase in the second bracket, the \(T_t\)-piece has modulus \(c_0=us\) and sample \(x=Ag/d\bmod us\), recovering the original reduced \(g/d_0\) through the unchanged shifted determinant since \(FN<us\) for either \(s\) (use \(F<J_o\) when \(s=p'\)). The collision piece also has the \(t\)-component \(x_t=Ag/u\), hence has full modulus \(c\). Its \(u\)-component recovers \(\ell_0\), and its \(t\)-component recovers the genuine signed \(g\) since \(F<t\). Both recoveries use only the actual gates of (2). There are \(O_*(N^2 s)\) positions at fixed \(t\), with one-to-one samples in both pieces. Energy \(E=O_*(H^2)\) and aperture \(K=HI\) hold for the true hard-\(\kappa\) parent. If \(s=p'\) varies, implement its moving \(p'\nmid h_i\) by the exact two-digit IE with frozen \(p'\) only on its omitted-digit terms: the two Cauchy roots from positions and energy each lose \(J_o^{1/2}\), repaying the actual label count. If \(t=p'\) it is already fixed. All \(q\)-unit and right role exclusions are exactly held in the corresponding remaining modulus or true frozen coefficients.

For the second phase in the second bracket, expand \(c_s(B)=-1+s1_{s\mid\kappa}\) at the true prime \(s\), and freeze both \(t,s\). The first term (\(\lambda=1\)) has separate harmonic weights \(1/t,1/s\); the other writes \(\kappa=s k\), \(\lambda=s\), with ordinary \(s\)-count and harmonic \(t\)-count. The base phase on \(us/\lambda\) is \(x=-A/\ell\); at \(u\) it recovers actual \(\ell_0\), leaving only \(O_*(F)\) multiplicity for \(g\) in the \(T_t\)-piece. In the collision piece the additional \(x_t=Ag/u\) again recovers \(g\), so sample multiplicity is one on \(ust/\lambda\). At neither step is a \(d\)-unit requirement at \(s\) added (the \(b_s=0\) correction has only the displayed \(\ell\)-unit there). The actual \(O_*(N^2)\) positions at both freezes are used. For \(\lambda=s=p'\), the energy and aperture are \(H^2/J_o,K/J_o\) by the exact digit congruence; for \(\lambda=s=V'\), they are \(H,K/R_o\) since \(H<V'\). The quotient is primitive modulo the actual \(q\); if a hard \(\kappa\)-size cut was present, it is still the literal test on the unshortened \(\lambda k\). The \(p'\)-digit gates here are already frozen.

In each piece apply exterior Cauchy and written primitive \(m=1\) moment (2) of [the native second Gram]. With rows \(L\), true residue multiplicity \(M_0\), modulus scale \(C_0\), actual energy \(E\), and \(\lambda=1\) on the first phase, the relative estimate is
\[
 O_*\left(\frac{W_0\sqrt{L M_0 E}\,I(C_0+I\sqrt{K/\lambda})}
                      {N^2 I^2 S}\right),
\]
where \(W_0=1\) on the first phase and on the correction \(\lambda=1\), and \(W_0=s\) on \(\lambda=s\); these are exactly the genuine freeze counts after harmonic weights. The closed-frame maxima of diagonal and volume across both branches and both actual orientations are \(-.0273575\) and \(-.0134475\). All correction terms have volume at most \(-.0759475\). In particular the whole signed \(t\mid n\) layer is \(O(A^{-.012}\mathcal B)\) after fixed small soft losses, without a square-root trace bound on the moving prime and without assuming \(\kappa\) locally unit.

This is the full axis, including the possible \(r\mid n\) overlap already strictly paid by [the right-double-zero note]. Use literal inclusion–exclusion to leave \((n,r)=1\) and \((b,r)=1\); the dense double-unit signed pairing remains open.

[the right-double-zero note]: first-box-original-native-smooth-high-g-poisson-r-double-zero.md
[the native second Gram]: first-box-original-native-primitive-second-gram.md
[Exact identity and powers checker](check-first-box-original-native-smooth-high-g-poisson-one-right-zero.py).
