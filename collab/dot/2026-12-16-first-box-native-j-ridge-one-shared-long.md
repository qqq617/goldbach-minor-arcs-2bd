# Native J smooth ridge: exactly one common true long right prime

In the [independent smooth left ridge](2026-12-16-first-box-native-j-smooth-left-ridge.md), this pays **every right pair with exactly one common true long prime** after the [both-shared payment](2026-12-16-first-box-native-j-ridge-same-long-pair.md) and [low-h/local cleanup](2026-12-16-first-box-native-j-ridge-low-h-local-equalities.md). The proof preserves the whole signed common-mode one-color table before a fourth norm; it does not replace the other right column by an absolute prime count. No result is asserted for completely disjoint true long right primes or for the independent true-left-prime bounded-E comparison.

## 1. Group by one actual shared long prime, then use one genuine digit peak

Keep the same notation \(c=ur,C_0=NV_b,C=C_0B,R,V,H,Z=V^2H^2,P_\ell\), and \(\alpha=\log_A(B/R)\). A right raw column v is one true long prime \(s\asymp V_b\) times a companion at most \(A^{\alpha+o(1)}\). The two raw columns in the current table have **distinct** true long primes. Put each ordered raw record into the group of each of its two long primes. At fixed s, separate the records where s is the first or the second long prime, just as an exact decomposition; triangle in the positive comparison pays an absolute constant. In the first orientation write \(v=sj_v\), and the other right column w genuinely has long prime different from s. The second orientation uses the conjugate of the same first-digit estimate and has the same support, since the physical lift and its modulus have not changed.

Let \(A_{c,s}\) be this raw group, before any centered unitization, and let \(\Gamma_s(y)\) be its unnormalized physical Fourier value at \(x=-A_*/y\bmod c\), zero at nonunits y. All counts below concern this physical value, not an arbitrary submask of the ordinary right kernel. The preceding ridge proof has already made the smooth positive enlargement on the **left**; here we only work with the common right table that resulted. The same full and fixed-p squared **group** norm bounds hold:
\[
 \sum_{c,s}\|P_uP_r A_{c,s}\|^2,\qquad
 \sum_{c,s,p}\|P_uP_r A_{c,s,p}\|^2
                     \ll_* C_0RZ .                                  \tag{1}
\]
In the positive packed/folded majorants each right reduced denominator Q retains its two true long primes (raw digits are shorter, and other companions cannot cancel them). Thus each coefficient is in at most two s groups. The corresponding squared subtable sums are at most twice the positive majorant energy. This is the same #578 application, with the same original units and divisor profiles, not a separate \(C_0 RZ\) bill per s. By unnormalized Parseval \(\sum_{c,s,y}|\Gamma_s(y)|^2\ll_* C_0^2RZ\).

For fixed p,b,v apply the lift factorization of the previous note to the shared digit only, adding its zero digit first and leaving the other digit **nonzero**. In the valid first orientation the exact \(b\)-lift product is
\[
 \frac1b\sum_{\xi\equiv x/p\ (c)}
       A_v(cb,\xi)\ \overline{Z_{cb,\not s}(\xi)},\qquad
 A_v(cb,\xi)=\sum_{a\in\mathbb Z} f_v(a/H)e_{cb}(a\xi\bar v).
                                                                    \tag{2}
\]
Here \(Z_{cb,\not s}\) is the signed common right table on all \(w\) with long prime different from s and \((w,cb)=1\), with original nonzero digits. The outer scalar \(b/B\), the actual p weight, and fixed label-specific bounded factors are harmless; for the actual common mode the w sum in (2) is taken *before* any absolute values. The second orientation interchanges the conjugations. Exactly as before, the common lift is all b residues, the average imposes \(b\mid a_1 w-a_2 v\), and \((v,cb)=1\) is retained wherever this v is allowed. Adding the one zero digit is not a monotonicity argument.

Poisson \(A_v\). Choose a common peak cap \(T_0\asymp(C_0B/H)A^{\epsilon_0}\), with a sufficiently small fixed \(\epsilon_0>0\), and take all further Schwartz tails to arbitrary negative power relative to the polynomial-size sums. In the retained part \(vY\equiv\xi\bmod cb,\ |Y|\le T_0\) with amplitude \(O_*(H)\). Since \(M=pY\) satisfies \(vM\equiv x\bmod c\) and \(|M|\ll R T_0<c/4\), a physical x determines **the integer M uniquely**. It is nonzero. The mark p divides this M, leaving divisor-many p even though no condition \(p\mid b\) is imposed. For fixed p,b the peak Y and the common lift \(\xi=vY\bmod cb\) are then unique. In particular there is no extra factor b from lifting. With \(v=s j_v\) each retained y has
\[
         y\equiv -A_*/(s m)\pmod c,\qquad
         0<|m|\ll T_2:=A^{\alpha+o(1)} R T_0<c/4,
                   \qquad m=j_v M .                                \tag{3}
\]
The use of a symmetric common cap in m permits both orientations and every actual short companion. It does not assert that the *centered unitized* right Fourier table is similarly supported.

Denote by \(\Gamma_s^{\sharp}\) the group with its shared zero digit temporarily filled and only the retained true peaks as in (2)–(3), including both orientations. The fill and tail errors in energy are as follows. When the shared digit is zero the other true nonzero digit is \(b j\), \(0<|j|\ll H/B\), giving \(\pm j/(p w)\). Summing b carries coefficient \(O_*(B)\). At fixed shared raw v, for \(p\nmid j\) the marker p and the long prime of w persist in the reduced fraction. For a fixed reduced coefficient there are at most \(O_*(A^\alpha)\) w's, and j is fixed for each w. Thus the packed squared coefficient norm is \(O_*(A^\alpha R B V H)\). In the \(p\mid j\) part, for each w pool p with coefficient \(O_*(R B)\) on \(O_*(H/(B R))\) shorter digits; the same bound follows by Cauchy over the same at most \(O_*(A^\alpha)\) short companions. The shortened #578 shape is at most \(R V H/B\ll C_0^2\); its divisor/factorial weights cost at most \(A^{\alpha+o(1)}\) as in the previous same-long-pair proof. The extra fixed-v unit gate can be omitted in the positive fixed-v norm. Sum over v (\(O(V)\) choices) and then Cauchy within a true s group (\(O_*(A^\alpha)\) v's and two orientations). The total added-axis squared Fourier norm is
\[
                       \ll_* C_0RZ\, A^{3\alpha} B/H .               \tag{4}
\]
No both-zero digit is added in this argument. Combine (1), (4), and the Schwartz tail by norm triangle. In particular \(\sum_{c,s,y}|\Gamma_s^\sharp(y)|^2\ll_* C_0^2RZ\). This comparison is for the raw physical pullback/its positive Fourier ridge; right unit-coordinate projection leakage is addressed separately at the end.

## 2. The actual one-color fourth with nonunit \(b\)-lifts

At fixed shared raw v and x, at most divisor-many p and one lift per b remain after the Poisson cap, as proved above. With both orientations handled separately, Hölder in those b choices gives
\[
 |\Gamma_v^\sharp(y)|^4
       \ll_* \frac{H^4}{B}
             \sum_{\substack{p,b,\xi\ {\rm present}\\ \xi\equiv x/p\ (c)}}
                                      |Z_{cb,\not s}(\xi)|^4 .       \tag{5}
\]
For fixed \(c,b,\xi,p\), the possible v satisfying the peak condition obey
\[
                 vY=\xi+cb L,\qquad |L|\ll_* V/H.
\]
The true \(\xi\) is a unit modulo c, so the integer on the right cannot be zero. Therefore the multiplicity of v is divisor-bounded for each L, giving \(O_*(V/H)\) v's. The physical y is determined by \(x=p\xi\bmod c\). This uses a genuine word of integer lifts, not a primitive-residue assumption modulo b.

For the entire common nonzero-digit table \(Z_{cb}\) without the exclusion s, split each actual \(\xi\) by \(d=(\xi,cb)\). Since \(\xi\) is a unit modulo c, \(d\mid b\). Put \(b=d b_1\), \(\xi=d \xi_1\); then \((\xi_1,c b_1)=1\). The full table is now a common primitive-residue table at each fixed d, with the additional fixed gate \((w,d)=1\) and its usual \((w,c b_1)=1\). Let \(m=c b_1\asymp C/d\); counting its possible \((c,b_1)\) costs divisor-level. Apply [#573](../codex/573-even-moments-for-integer-denominators.md) with moment parameter 2 to this primitive table. Summing the actual \(d\le O(B)\) gives
\[
 \begin{split}
 \sum_{c,b,\xi:\ (\xi,c)=1}|Z_{cb}(\xi)|^4
 &\ll_* (VH)^2\sum_{d\ll B}\big((C/d)^2+V^3H\big)\\
 &\ll_* (VH)^2 (C^2+B V^3 H)
  \ll_* C^2(VH)^2 .                                                \tag{6}
 \end{split}
\]
The last inequality has exponent \(3\log_A V+\log_A H-2\log_A C_0-\log_A B\le-.08922\). No arbitrary nonunit version of #573 is used.

Now \(|Z_{cb,\not s}|^4\ll |Z_{cb}|^4+|Z_{cb,s}|^4\). For the first term use the \(V/H\) v-count and (6). In the second term the number of v for fixed s is at most \(O_*(A^\alpha)\), and one can complete over all \(\xi\bmod c b\). For \(w_i=s j_i\) all \(j_i\le A^{\alpha+o(1)}\); the expansion of its fourth reduces to
\(\sum_{i=1}^4\pm a_i/j_i\equiv0\bmod cb\).
After multiplying \(\operatorname{lcm}(j_i)\), the integer has size \(O_*(H A^{4\alpha})\ll cb\); all inverses used were true units. Thus this is exact integer equality. At fixed \(j_1,\ldots,j_4\) three digits determine the fourth, giving complete fourth at most \(O_*((cb) A^{4\alpha}H^3)\). Sum c,b,s and the allowed v's sharing s: \(O_*(C^2 V_b A^{5\alpha}H^3)\), smaller than the \(C^2 V^3 H\) contribution of the first term by exponent at most \(-.22466\). No choice of signs or smooth phases of the original weights is assumed in this expansion; absolute values of individual records suffice only for this exceptional common-s correction.

Finally sum over p (\(O(R)\)), then over ordered v in (5), and group v within s using Hölder (at most \(O_*(A^{3\alpha})\) extra, plus the two orientations). The result on the actual supported \(\Gamma_s^\sharp\) is
\[
       \sum_{c,s,y}|\Gamma_s^\sharp(y)|^4
           \ll_* A^{3\alpha}\,R\, C_0^2 B\, V^3 H^5 .                \tag{7}
\]
Here the \(B^{-1}\) in (5) and \(C^2=(C_0 B)^2\) normalization are essential. The v count is done after fixing the single lifted \(\xi\), not by summing over uncorrelated v,p,b windows.

## 3. Uniform short-neighborhood variance, then the signed ridge bound

Fix c and s with a nonempty true group, so \((s,c)=1\) (otherwise the original right unit gate gives no group); enlarge the upper bound over these groups only. Let \(f_{c,s}(y)\) be the smooth positive majorant of the support (3) given by applying a fixed compactly supported smooth cap equal to 1 on the m-window to the representative of \(m=-A_*/(s y)\); zero at nonunits y. This cap is periodic modulo c and has m-width \(O(T_2)\). Its average \(\bar f_{c,s}\) is \(O(T_2/c)\). Take I the actual common symmetric retained h band after the rapid-decay tail is removed, of length \(J\ll_*P_\ell\), with \(J<\min(u,r)/2\). We do **not** change the signed weights \(a_h\); only use \(|a_h|\ll P_*^{-1}\) on that band to form a majorant. Put \(N_I(y)=\sum_{h\in I} f_{c,s}(y-h)\). The variance estimate we use is
\[
 \sum_{y\bmod c}|N_I(y)-J\bar f_{c,s}|^2
                         \ll_* J T_2+J^2\sqrt c .                  \tag{8}
\]

Here is the direct complete-prime proof. For \(0<|k|<J\) each k is a unit at **both** primes. In \(\sum_y f(y)f(y-k)\) the corresponding m,m' are related by the reciprocal Möbius map with unit parameter \(k s/A_*\) and two excluded input values at each prime. Complete the two smooth m caps at modulus c, Fourier width \(c/T_2\ll \min(u,r)\) even after a fixed small cutoff loss; tails are arbitrarily small by Schwartz bounds. At either prime a pair of small Fourier frequencies can be both zero modulo it only if both are the actual zero frequencies. Every other pair costs \(O(\sqrt c)\) by the same rational Weil estimate as in the four-peak proof, and the sum of the absolute Fourier weights is bounded (or a fixed logarithmic power suffices). The zero Fourier pair has weight \(a_0^2\), \(a_0=c^{-1}\sum_m f_{\mathrm{cap}}(m)\asymp T_2/c\), and complete count \((u-2)(r-2)\). The unit support mean sum is \(\sum_y f(y)=\phi(c)a_0+O_*(1)\): in the full-residue cap Fourier expansion all retained nonzero frequencies are units, so their Ramanujan coefficients for \(c=ur\) are 1 and the Fourier weighted tail is negligible. Replacing \(a_0^2(u-2)(r-2)\) by \(c\bar f^2\) therefore has cost \(O_*(T_2^2/(c\min(u,r))+1)\ll_*\sqrt c\). (Subtract \(\phi(c)^2/c=(u-2+1/u)(r-2+1/r)\) and use an even stronger bound if desired.) Thus all nonzero shift differences are \(c\bar f^2+O_*(\sqrt c)\). The exact zero-shift term is only \(O(T_2)\) from the actual cap. Expand the \(J\times J\) variance around its actual mean to get (8).

For unnormalized physical pullback the right positive ridge is the \(c^{-1}\)-weighted sum of \(\sum_{y,h} a_h \Gamma_s^\sharp(y)\overline{\Gamma_s^\sharp(y-h)}\). Bound it by the absolute value sum, use \(2|ab|\le |a|^2+|b|^2\) on the **actual reciprocal neighboring support** (the two terms are symmetric when summing over the symmetric band I), then bound by
\[
 \ll_* (C_0P_*)^{-1}
           \sum_{c,s,y}|\Gamma_s^\sharp(y)|^2 N_I(y).
\]
The mean term relative to \(C_0 RZ\) is \(O_*(T_2/C_0)\). For the centered part Cauchy with (7), (8) summed over \(O_*(C_0 V_b)\) contexts, and \(J/P_*\ll_*1\) costs (using \(V_b\le V\))
\[
 \ll_* A^{3\alpha/2}
     \sqrt{\frac{B H}{R C_0}}\,
     \sqrt{\frac{T_2}{P_\ell}+\sqrt{C_0}}
 \ \ll_*\
 A^{2\alpha}\frac{B}{\sqrt{P_\ell}}
       + A^{3\alpha/2}\sqrt{\frac{B H}{R\sqrt{C_0}}}.                \tag{9}
\]
The relative exponent bounds are \(-.05974\) for the mean, \(-.0321675\) and \(-.04220125\) for the two variance estimates, and \(-.11438\) for (4). The same 64 native corners give a W exponent at most \(-.01350125\) on the raw positive one-long-group comparison. This is a modulus- and long-tag-summed variance argument with the exact support, not a pointwise power bound for every reciprocal short interval.

## 4. Restore the current right projections and remove overlaps exactly

Use norm triangle in the positive group ridge to remove the added zero-digit table and the Schwartz tails. For unitizing \(A_{c,s}\) follow §2 of the earlier ridge paper with s retained as a source group: at fixed u or fixed r its raw residue restriction remains one common table for the other-prime #578 application. Summing across s uses the positive majorants with at most two groups for each reduced coefficient, as in (1). Thus the same raw true k-axis and projected-mean leakage factors remain valid. Restore \(B_{c,s}^\flat=Q_u^\times Q_r^\times A_{c,s}^{\times}\) (this full projection, not the raw support, has both zero means). The unit-axis/mean correction gives W exponent at most \(-.0121375\), still strict. All signed comparisons thereafter use these actual centered unit tables, not the widened m-support of the positive estimate.

To restrict to the exact current h and source masks, the h=0 and low-h pieces in each s group have their own contraction bounds using (1). The h-mark intersection uses \(X_{c,s,h}=\sum_{p\mid h}B^\flat_{c,s,p}\); divisor-overlap Cauchy and (1) give \(R^{-1}\) for the squared term and \(R^{-1/2}\) for the mixed pieces. Low-h intersections also have the genuine \(\sum_{0<|h|\le L_h}|a_h|\) factor. The local coordinate equalities and their intersection are bounded by the exact local ordinary diagonal/other-coordinate contractions, separately in each s group and then summed with (1); the same proof with \(X_{c,s,h}\) and its complements gives their mark intersections. These disjoint-mask steps are the ones in the [low-h/local note](2026-12-16-first-box-native-j-ridge-low-h-local-equalities.md), not transferred from completed-\(\ell\) kernels.

In the expanded sum of the grouped h forms, a source pair with two long sets \(\mathfrak L,\mathfrak L'\) has the **integer multiplicity** \(|\mathfrak L\cap\mathfrak L'|\). The both-shared part has multiplicity exactly 2; subtract its already-proved same-unordered-pair estimate under the same h, mark and local conditions. The previously removed finer \((p,b,v,w,a_1)\) group is contained in that both-shared part and, if using the earlier form that subtracts it separately, its own already paid same-group intersection is included rather than subtracted twice. Hence the still-present exactly-one-shared term, with both inputs actual units and both effective local labels unequal, has multiplicity exactly 1 and is bounded as claimed. The **disjoint true long-prime pair** contribution remains open and still needs the squared gain \(>.007785\); no proof of the full first box or frozen theorem follows.

[Exact finite variance/lift/support and correlated corner audit](check_first_box_native_j_ridge_one_shared_long.py).
