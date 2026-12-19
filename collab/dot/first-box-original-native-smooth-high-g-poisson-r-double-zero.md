# The complete right-zero ℓ Fourier layer after \(g\)-Poisson

**Scope.** On the unrestricted raw smooth-high shifted comparison, first take the genuine [shifted \(\ell_j\)-unit restriction], then [the unit-\(\ell\) \(g\)-Poisson] and its exact exclusion of the nonunit-\(b\) union. In the remaining **\(b\)-unit** chart this pays the literal dual \(\ell\)-frequency \(r\mid n\) in a full \(\ell\) completion, with no extra inside \(h\) or \(\kappa\) units. All actual hard \(|\kappa|\) restrictions stay in their original inside coefficient. One moving/nonzero right \(n\)-prime and the dense coupled term are not estimated here.

Write \(u,r=p'V',c=ur,\ell=\ell_0+j\), and \(B=A\kappa\bar q\bmod c\). As always let \(I=S_i,S=S_o,F=N/P,K=HI\) and target \({\cal B}=N^2 I^2 S\). For fixed genuine outside high-\(a\) shift \(j\) and signed nonzero \(g\)-dyad scale \(G\ll F\), separate the two actual smooth real factors in compact \(\ell_0/P,g/G\) coordinates and the usual logs. In particular the original \(d_0=u-\ell_0 g\) envelope is smooth jointly in these coordinates with uniform derivatives because \(PG/N\ll1\); it is **not** evaluated at the shifted \(\ell\) or replaced by a \(d_j\)-window. One can Fourier separate it with the other weights so each fixed real mode has ordinary compact weights \(W_\ell(\ell_0),W_g(g)\) with \(W_g(0)=0\) on its true signed nonzero dyad. The original weights and masks depending on \(h_i,s_i\) continue in their common slot coefficients. Real modes have arbitrarily decaying bounds (the derivative loss is from \(A/(uM)\) and \(|h|/H\), handled as in the native note), so a fixed arbitrarily small power cut gives \(|n|\ll_*c/P\), \(|b|\ll_*r/G\) when needed absolutely. The b-progression calculation below **does not truncate \(b\)**. The initial smooth high shifts keep their usual summable envelope. There is no extra arithmetic cut on either of the completed variables.

## 1. Complete ℓ and evaluate the right zero exactly

Starting from the actual \(g\)-completed identity, at \(b\) unit the remaining physical factor is
\[
 1_{(\ell,c)=1}\,e_c(-B\bar\ell)\,e_r(bu\bar\ell)\,
                      S_r(-b\bar\ell,B\bar\ell).
\]
Complete \(\ell\) modulo \(c\) keeping its unit gate at **all three primes**. The scalar is \(1/(cr)\), with genuine weights \(\widehat W_\ell(n/c)e(-nj/c)\,\widehat W_g(b/r)\). At \(u\) the finite factor is \(S_u(n\bar r,-B\bar r)\), with the unit \(\ell\)-variable, not an additive unrestricted \(u\)-mean. At \(t\mid r\), set \(s=r/t\). The local finite function at \(n\equiv0\bmod t\) is
\[
 C_t(0;b,B)=\sum_{\ell,z\bmod t}^{*}
     e_t\!\left(\bar{s\ell}(u-z)\big(b+B/(u z)\big)\right).
\]
Here the product in the numerator is \(bu-bz+B/z-B/u\), the direct unnormalized Kloosterman expansion. Summing the actual unit \(\ell\) gives \(t\) times the number of unit roots \(z\), minus \(t-1\). The root \(z=u\) always occurs. When \(B\not\equiv0\bmod t\), the other root is \(z=-B/(bu)\) and coincides with \(u\) exactly if \(b u^2+B=0\) at \(t\). If \(B=0\bmod t\) there is no second unit root. Thus the exact identity, including local \(\kappa=0\), is
\[
 C_t(0;b,B)=1+t\,1_{t\nmid B}
             -t\,1_{t\nmid B,\ b\equiv-B/u^2\pmod t}.
 \tag{1}
\]

At \(r\mid n\), expand the two factors of (1). The rough bound \(O(r)\) for each \(b\) would waste the exact support of the original \(g\)-profile. Instead use the full integer \(b\) series. For each complete class \(\beta\bmod r\),
\[
 \sum_{b\equiv\beta\bmod r}\widehat W_g(b/r)
                        =\sum_{g\in\mathbb Z}W_g(g)e_r(-\beta g).
\]
The full unit-\(b\) sum is \(\mu(r)\sum_gW_g(g)\), since every true signed \(g\) is nonzero and \(|g|\ll G<\min(p',V')\). For a single collision \(b\equiv b_0\ne0\bmod t\) with the other prime's unit gate still present, split the CRT classes: summing their \(s\)-coordinate yields \(c_s(g)=-1\) at each actual \(g\). Equivalently the full unrestricted progression \(b\equiv b_0\bmod t\) sums to zero and the one \(s\)-zero class is subtracted. For two collisions there is one full CRT class, again with sum \(O_*(G)\). The same formula includes \(G\) close to the lower signed endpoint and makes no assertion for \(g=0\), which has zero weight. With the exact factors in (1), this gives the **summed** zero-layer bound
\[
       \left|\sum_{b:(b,r)=1}\widehat W_g(b/r)
                        C_{p'}(0;b,B) C_{V'}(0;b,B)\right|\ll_* G r .
 \tag{2}
\]
No termwise \(b\)-absolute estimate or assay of a truncated progression was used.

## 2. The remaining actual \(u\) factor and exponents

Write \(n=r a\) in this exact layer. The \(u\) factor is \(S_u(a,-B\bar r)\), with \(|a|\ll_*u/P=F<u\) after harmless real-mode tails. It is \(O(\sqrt u)\) except at \(a=0,\ u\mid \kappa\), including the cases where just one argument vanishes. The ordinary \(q\) and digit population is \(O_*(I^2H^2)\). With the exact scalar \(P/(cr)\), (2), \(O_*(F)\) real frequencies and \(O_*(NS)\) actual modulus labels, the relative ordinary bound is \(O_*(G H^2/(\sqrt N S))\).

At the exceptional \(a=0,\ u\mid\kappa\) the local sum can be \(u-1\), but the actual ordered inside pair at fixed \(q\) has only \(O_*(H)\) digit possibilities: fix \(h_1\), then \(h_2\) is in exactly one \(u\)-class since the inside denominators are units there and \(|h_2|\ll_*H<u\). This preserves the real \(\kappa\)-size cutoff if present and supplies true energy \(E=H\), not \(H^2\). There is just the one exceptional frequency \(a=0\). The corresponding bound is \(O_*(P G H/(N S))\le O_*(H/S)\). Both right label and digit exclusions stay literal in these raw counts; no distribution of left or right primes is used. On the closed containing frame the two maxima are \(-.062005\) and \(-.177450\), before arbitrarily small soft losses.

This pays exactly \(r\mid n\). No inference about the one-moving right \(n\)-prime or the generic double-unit layer follows from taking absolute values of any of the completed kernels above.

[the unrestricted raw smooth-high target]: first-box-original-native-smooth-high-raw-shifted-target.md
[shifted \(\ell_j\)-unit restriction]: first-box-original-native-smooth-high-ell-unit.md
[the unit-\(\ell\) \(g\)-Poisson]: first-box-original-native-smooth-high-unit-ell-g-poisson-axes.md
[Exact formula and corners](check-first-box-original-native-smooth-high-g-poisson-r-double-zero.py).
