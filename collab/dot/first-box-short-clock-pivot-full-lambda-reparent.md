# Native pivot: an exact full-\(\lambda\) comparator without a moving Fourier-unit condition

**Scope.** Work on the already separately justified smooth continuation of the central same-amplifier determinant-right-unit pivot, on the outside-active branch \(p_2\nmid\ell,\ b=\ell p_2\beta\), with the exact original \((v_0,\ell)=1\) class. Keep both original **partial-u** nonzero modes at \(p_1,p_3\); the v-coordinate is still physical and is not masked by a v-dual selector. This is a new comparison, formed **on that linear input before Cauchy**, not a repair of a signed term already expanded in the primitive-\(\ell\) Gram. In particular the earlier primitive-\(\ell\) pooled spectral variants are not justified by this note. The new small-\(\lambda\) part below is strict; larger \(\lambda\) and the original overall signed problem remain open.

## 1. Exact reindexing before Poisson or Cauchy

As in [fixed-\(\ell\) Gram], let \(\mathcal U=BJ,\ \mathcal V=N/f,\ T=\sigma A/f,\ f\mid A,\ f\le A^{.005}\), \(n=b+du,\ m=-b+sfv_0\). The original coefficient is \(c_\ell(uv_0-T)/|b|\) multiplied by the actual \((v_0,\ell)=1\) gate, the positive p₂ hit, and the remaining three centered right factors at \(n,\ nm-\sigma A d s,\ m\). All actual \(A,d,s,b\) right-prime gates and the common real pivot profiles survive. Retain any original smooth \(\ell\)-window \(C(\ell)\) (or its exact interval indicator) and the original signed nonzero b-dyad \(|b|\asymp b_*\), \(b_*\gg_*NJ A^{-.001}\). The real determinant continuations only see \(b\), not the particular factorization \(\ell p_2\beta\).

Use the exact integer identity
\[
 c_\ell(X)=\sum_{r\mid\ell}\mu(r)\,(\ell/r)\,1_{\ell/r\mid X}.
\]
Write \(\lambda=\ell/r,\ \beta_*=r\beta\), so \(b=\lambda p_2\beta_*\) as an integer including its sign. At fixed \((\beta_*,p_2,d,f)\) the entire linear table is now
\[
 \sum_{\substack{\lambda\ge1\\p_2\nmid\lambda}}\!
 \sum_{u,v_0,s}
 \frac{\lambda}{|b|}\,
 1_{(v_0,\lambda)=1}\,1_{\lambda\mid uv_0-T}\,
 \Omega_{\lambda,\beta_*}(v_0)\,
 W(u,v_0,s;b)\,\Pi_1(n)\Pi_3(nm-\sigma A d s)\Pi_4(m),
 \tag{1}
\]
with the same fixed outer modes and individual right weights implicit, and
\[
 \Omega_{\lambda,\beta_*}(v_0)
 =\sum_{\substack{r\mid|\beta_*|\\p_2\nmid r}}
             \mu(r)\,C(r\lambda)\,1_{(v_0,r)=1}.
 \tag{2}
\]
Positive r includes r=1, no variable is divided modulo a nonunit, and \((v_0,r\lambda)=1\) is exactly the conjunction in (1),(2), including shared prime powers. Any restrictions on the true original signed \(\beta\) window beyond \(|b|\asymp b_*\) can be recorded in (2) as \(1_{\beta_*/r\ \text{in original window}}\). In particular \(\beta_*\ne0\). The actual b-unit gates at the right primes are still literal; they automatically ensure that r and \(\lambda\) are units at every original marked prime other than p₂, and p₂\(\nmid r\lambda\) is explicitly imposed. Thus (2) is a divisor-sized common row multiplier, not a modified right-prime weight. The finite p₂ hit is still exactly +1 at the physical center expansion stage.

The right-mode selections commute with this reindexing on the exact full Poisson table. The r-term of (1), viewed in the old partial-u period \(r\lambda p_1p_3\), is periodic in u modulo \(\lambda p_1p_3\) before multiplying its real test. Its normalized Fourier coefficient is zero unless \(h_{\rm old}=r h\), and then equals the normalized finite coefficient at h for the shorter period. Indeed the finite sum over the r translates is \(r1_{r\mid h_{\rm old}}\), and the normalization divides by r. Equivalently the unnormalized residue sum gains r while the ordinary Poisson scalar \(\mathcal U/(r\lambda p_1p_3)\) loses r. Since \((r,p_1p_3)=1\), the old p₁ and p₃ nonzero input gates become their exact new ones. The hard aperture \(A^{.004}r\lambda D^2/\mathcal U\) on \(h_{\rm old}\) is exactly \(A^{.004}\lambda D^2/\mathcal U\) on h; strict signed Schwartz tails can alternatively be removed before reindexing. No inverse at a disallowed h is needed. In particular, on the new full \(\lambda\) congruence \((h,\lambda)=1\) is **not** a condition: the finite u selector is the single root \(u=T\bar v_0\bmod\lambda\) on the actual v₀-unit row. In contrast, the earlier primitive-\(\ell\) input really does require \((h,\ell)=1\), because its original Ramanujan variable is primitive. This is why merely removing old h-unit conditions from a fixed spectral modulus is not justified.

## 2. Legal positive \(\lambda\) pooling

Fix \((\beta_*,p_2,d,f)\) and a new \(\lambda\)-dyad \(L\) before Cauchy. In an active p₁/p₃ copy of (1), the two right local normalized coefficients are \(1/(p_1p_3)\) on their true nonzero h inputs, and the \(\lambda\)-root coefficient contributes \(1/\lambda\). The literal scalar is \(\mathcal U/(|b|p_1p_3)\). With the Fourier coefficient sign \(e(-h u/(\lambda p_1p_3))\), the local roots are \(u=T\bar v_0\bmod\lambda,\ u=-b/d\bmod p_1,\ u=\sigma A s/m-b/d\bmod p_3\), the last used only on \(p_3\nmid m\). Writing \(B_0=p_2\beta_*\), their joint phase is
\[
 e_{p_1p_3}(B_0 h/d)\,
 e_\lambda(-T h\overline{p_1p_3v_0})\,
 e_{p_3}\!\left(-T h\,\overline{\lambda p_1}\,
                  \overline{v_0-b/(sf)}\right).
 \tag{2a}
\]
The last term uses \(\sigma A s/m=T/(v_0-b/(sf))\), and the two b-translations combine because \(b=\lambda B_0\). This is a direct finite CRT on the true \((\lambda,p_1p_3)=1\) domain and does not require \((h,\lambda)=1\). At fixed s the p₃ copy is zero if \(m\equiv0\bmod p_3\), including \(m=0\). Exact color separation puts the entire physical p₄ factor in a common row \(\gamma\) of divisor size, as in the known fixed-level comparison. In (1) \(\Omega\gamma\) is still a common row of divisor size, on its actual v,s windows. The scalar \(|b|^{-1}\) can also be bounded against \(b_*^{-1}\) in that first column. Therefore positive Cauchy in \((\lambda,v_0,s)\) gives the same exterior
\[
     O_*\left(\frac{\mathcal U}{b_*D^2}\sqrt{L\mathcal V J}\right)
 \tag{3}
\]
times the root of a genuinely new positive Gram. Only now put smooth compact positive majorants of the whole geometric \((v_0,s,\lambda)\) windows. The \((v_0,\lambda)=1\) and actual s/right arithmetic stay inside the respective valid finite arrays; (2) is not put into each completed s or v test. The \(\beta_*\)-range supplies only \(O_*(b_*/(Lp_2))\) signed integers if nonempty, with no multiplicity beyond the divisor-size already in (2). This density exactly compensates for the actual p₂ count. No signed term of an earlier \(\ell\)-Gram has been enlarged in this argument.

## 3. Independently strict low new conductor \(\lambda\le A^{.235}\)

Use actual \(H_*=A^{.004}L D^{2}/\mathcal U,\ \Xi_*=A^{.004}L D^{2}/\mathcal V\) and omit empty nonzero windows. Here is the real separation directly at each fixed \((\lambda,B_0,d,f)\). Keep both exact real \(u,u'\) integrations in their compact normalized \(\mathcal U\)-windows. The product continued test is smooth in \(v_0/\mathcal V,s/J\) on a fixed box. In each copy its physical evaluations are \(z_i=(\sigma A-fu_i v_0)/b,\ y'_i=u_i+s z_i,\ U_i=fv_0-dz_i\). In the \(v_0/\mathcal V\) variable a derivative of \(z_i\) costs \(f|u_i|\mathcal V/|b|\ll_* B A^{.001}\), and one of \(U_i\) costs at most \(N+|d|B A^{.001}\ll_*N A^{.001}\). Its lower \(U_i\) cutoff at \(N A^{-.001}\) can lose one further \(A^{.001}\); the lower v cutoff costs at most \(A^{.0003}\). The s derivative of \(y'_i\) and its mixed derivative with v have natural scale \(\mathcal U\), respectively \(\mathcal U A^{.001}\). Consequently each normalized mixed derivative of total order k has bound \(O_k^*(A^{.003k})\), after the already separately authorized common outer real modes. No \(\Omega\) or arithmetic unit gate is put into this smooth product. Insert ordinary Fourier in these two normalized variables, with fixed compact multipliers \(W_v,W_s\) equal to one on their common supports. Repeated integration by parts gives a uniform integrated bound \(O_*(A^{.006})\) via the product envelope \(\prod_{\omega=\alpha,\gamma}(1+|\omega|/A^{.003})^{-M}\); the tails beyond \(A^{.0035}\) are negligible even after the polynomial outer sums. This is an elementary v,s separation at a **fixed comparison cell** and does not depend on moving-level spectral pooling. The two h-phase factors inside the u-integrals now have modulus one and no role in the absolute estimates below.

For an **equal p₃** Gram term at fixed \(\lambda,q=p_3\), use the same injection \(h/p_1\bmod\lambda q\) as in [fixed-\(\ell\) Gram]. The short determinant of two such inputs has size \(O_*(H_* D)\), less than \(\lambda q\) by the exact \(A^{.004}D^2/\mathcal U\) gap. Equality forces equal primes then equal h by the true p₁ nonzero gate. The injection never used \((h,\lambda)=1\). The output map lifts at most \(O_*((1+\mathcal V/L)(1+J/D))\) times, and its unnormalized additive Fourier norm is \(\sqrt{\lambda q(T,\lambda)}\). The removal and restoration of \(p_1\nmid s\) runs on the same two positive measures of that fixed-\(\ell\) proof: divisor-many p₁ at each \(s\ne0\), then s-lifts \(1+J/(p_1p_3)\) for each omitted progression. Sum \(\sum_{\lambda\asymp L}(T,\lambda)\ll_* L\) by its genuine divisor expansion. With (3), the actual \(\beta_*\) count and the same \(AGJ\) normalizer, the diagonal is at most \(O_*(A^{.006}(L+\sqrt{\mathcal V L})/\sqrt A)\), with ample room.

For **unequal p₃** put \(Q=p_3p'_3,\ P=p_1p'_1,\ \Delta=h p'_1p'_3-h'p_1p_3\). The ratio of (2a) and its conjugate copy has left \(\lambda\) phase \(-T\Delta\overline{PQv_0}\), and at q or q′ the shifted reciprocal numerators are \(-T h\overline{\lambda p_1}\) and \(+T h'\overline{\lambda p'_1}\). Thus, with \(\lambda,P,Q\) pairwise coprime, take the single lift \(y=v_0-\lambda B_0\overline{sf\bmod Q}\) modulo \(\lambda Q\). It preserves \(v_0\bmod\lambda\) and supplies the actual shifted q and q′ residues. The three unit domains combine to \((y,\lambda Q)=1\) and their CRT phase is \(e_{\lambda Q}(-T\Delta\,\bar P\bar y)\); this also follows by reducing \(\Delta/(P)\) at the two q-primes. The \(\Delta\) is nonzero by the actual primitive right h inputs and differing p₃'s, and both right reciprocal numerators are units. This remains true when p₁ is shared, since \(P=p_1^2\) is still a true unit at \(\lambda Q\) and the shared p₁ can be canceled. The physical v-Poisson of \(W_v(v_0/\mathcal V)e(\alpha v_0/\mathcal V)\), using \(\widehat W(\omega)=\int W(x)e(-\omega x)\,dx\), contributes the coefficient \(\widehat W_v(-\xi\mathcal V/(\lambda Q)-\alpha)\) on the signed hard cap \(X_\xi\ll_* \Xi_*\). Its remaining kernel, with the actual prefactor, is
\[
 \frac{\mathcal V}{\lambda Q}
   S_{\lambda Q}(-\xi,-T\Delta\bar P)\,
   e_Q(-\xi p_2\beta_* /(sf))
 \tag{4}
\]
on true s units. The p₁,p₁′,p₂ restrictions in the smooth s wave can be retained by literal inclusion–exclusion. Its main term completed on Q is \(O_*(D\sqrt{(\xi,Q)})\), by ordinary Weil and the genuine normalized aperture \(J/Q\) with any real additive shift. Indeed the normalized Fourier total mass of the full s-dual Schwartz weights is \(O(1+Q/J)\), with multiplier \(J/Q\) and \(J\ll Q\). Each restored shifted gate costs \(O_*(J/D)\ll D\) on real nonzero s by its prime divisor. At q or q′ dividing \(\xi\) the actual local sum in (4) is \(-1\), not \(D^{1/2}\); otherwise it is \(O(D^{1/2})\). Thus the two right Fourier factors and the s wave have total modulus \(O_*(D^2)\), uniformly even at nonunit \(\xi\).

For \(\xi\ne0\) the left Weil bound is \(O_*(\sqrt L\sqrt{(\xi,\lambda)})\). Count the genuinely nonzero signed \(\xi\)'s with \(\sum_{0<|\xi|\ll_*\Xi_*}\sqrt{(\xi,\lambda)}\ll_*\Xi_*\). This follows by opening divisors of \(\lambda\) and counting only nonzero multiples (if there are none the sum is zero); no \(+1\) is used. With its true \(\mathcal V/(\lambda Q)\), (4) summed over those \(\xi\) is \(O_*(A^{.004}D^2\sqrt L)\) per fixed \(\lambda\), right tuple and h,h′. Summation over the true \(O_*(D^4)\) right labels, \(O_*(H_*^2)\) h-pairs, \(O_*(L)\) levels and the actual common real-mode budget then gives the nonzero-\(\xi\) Gram bound \(O_*(A^{.010}D^6H_*^2 L^{3/2})\). Taking its square root and restoring (3), the \(\beta_*\) count, p₂ and the \(G\) actual d's gives the normalized bound
\[
       O_*\left(A^{.005}
             \frac{D H_* L^{1/4}}{f\sqrt{\mathcal VJ}}\right),
 \tag{5}
\]
where \(\mathcal U\mathcal V\asymp_* A/f\). Its exact worst exponent at \(L\le A^{.235}\) is \(-.005750\); the increasing power of L means no worse small-L endpoint.

For **literal \(\xi=0\)**, (4)'s right factors are \(-1,-1\). At fixed h,h′ extend to all \(\lambda\asymp L\) only inside the absolute sum and use \(\sum_{\lambda\asymp L}(\lambda,T\Delta)/\lambda\ll_*\tau(|T\Delta|)\), since \(\Delta\ne0\). The s list costs J; the normalized result is \(O_*(A^{.003}H_*/(fD\sqrt L))\), worst \(-.265340\) here. This stricter bound is kept distinct from the nonzero completion and from any old zero-axis estimate.

This pays the entire **newly reparented** low-\(\lambda\) piece within the stated fixed original g=1 active partial-u comparison. It does not identify the original high-\(\ell\) signed comparator with the low-\(\lambda\) piece alone, nor restore claims on the higher-\(\lambda\) mark decompositions before rerunning them on (3). Other p₂ coefficient roles, the true original g>1 source and an old v-Fourier mask were not reindexed here.

[fixed-\(\ell\) Gram]: first-box-short-clock-pivot-equal-p3-positive-gram.md
