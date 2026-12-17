# Native J smooth ridge: both true long right primes shared

In the [smooth-left reciprocal ridge](2026-12-16-first-box-native-j-smooth-left-ridge.md) and its [actual low-h/local-label cleanup](2026-12-16-first-box-native-j-ridge-low-h-local-equalities.md), this pays the expanded pairs whose **unordered pair of true distinct long right primes is the same on both copies**. The raw \(v,w\) may have different short companions or order, p and p' may differ, b and b' may differ, and neither a digit nor either dual peak difference needs to match. This is a same-long-pair positive-square argument inside this specific ridge. It does not bound the only-one-shared or disjoint-long signed covariance and is not transferred to a different J grid.

## 1. Exact ordered raw table and its introduced axes

Use the same \(c=ur\), \(C_0=NV_b\), \(B,R,V,H,Z=V^2H^2\), and fixed finite \(\delta\) factor. The original positive whole b-lift (after its smooth left enlargement) has already been expanded; keep its native true nonzero, distinct-long right records \(p,b,v,w,a_1,a_2\). Do not introduce artificial gcd profiles into the smooth digits. At fixed original common mode, \(z_{v,a}=f_v(a/H)\) for \(a\ne0\), with a bounded uniformly Schwartz smooth extension in the real \(a/H\) variable, including the signed or complex label weight. This is the common inner table furnished by J before I(7) is applied: the original m-Poisson real phase and hat were separated in common modes, the first-copy p mode is outside, and b enters from the exact full lift. Its second-copy digit contributes the conjugate of the same type of function. Products and the finitely many mode sums may be taken by triangle on the corresponding positive norm. We can keep a smooth cutoff to \(|a_i|\le H A^\varepsilon\) at arbitrary negative-power tail cost (the true long primes are larger). Thus even with both digit signs permitted, a nonzero pair of digits in distinct-long v,w cannot have \(a_1 w-a_2v=0\). The genuine \((c b,vw)=1\) gate and the bounded \(b/B,w_p\) remain throughout.

At a physical unit \(x\bmod c\), put \(M_0=cb\) and lift \(\xi\equiv x/p\bmod c\) to its b residues mod \(M_0\). For fixed p,b,v,w, with \(a_i=0\) temporarily admitted, the exact raw Fourier amplitude, apart from bounded scalar weights, is
\[
 \frac1b\sum_{\xi\equiv x/p\ (c)}
  \left(\sum_{a_1\in\mathbb Z} f_v(a_1/H)e_{M_0}(a_1\xi\bar v)\right)
  \overline{\left(\sum_{a_2\in\mathbb Z}f_w(a_2/H)e_{M_0}(a_2\xi\bar w)\right)} .
                                                                    \tag{1}
\]
Indeed the lift average enforces \(b\mid a_1 w-a_2v\) by exact orthogonality and leaves the scalar phase \(e_c(x(a_1w-a_2v)/(p b v w))\), with the integer division performed first. This factorization precedes the digit Poisson and uses no assumption of positive hats or a monotone complex sum.

Here is the cost to remove the introduced axes, summed over ordered \((v,w)\). In a single zero-digit term the other digit must be \(b j\) since \((b,vw)=1\); \(0<|j|\ll_* H/B\) and the effective fraction is \(\pm j/(p v)\) or \(\pm j/(p w)\). For each fixed p and j sum b coherently with absolute coefficient \(O_*(B)\). If \(p\nmid j\), pack into the reduced denominator: its long prime and p both persist (and p is unique in its mark range), and for the fixed column \(v\) or w the reduced pair determines j and p. Its squared coefficient norm per ordered \((v,w)\) is \(O_*(R B H)\). If \(p\mid j\), fold \(j/p\) and sum p with absolute coefficient \(O_*(R B)\) over \(O_*(H/(B R))\) possible new numerators; the same squared bound follows. Ordinary #578 on these shortened fractions has shape at most \(R V H/B\ll C_0^2\). Its remaining \(\tau(q)^2D_{\omega(q)}\) may cost \(A^{\alpha+o(1)}\): besides at most two marked/long primes the denominator divides the short companion of the fixed v or w, bounded by \(A^\alpha\), and the factorial bound is the one in the [shared-column note](2026-12-16-first-box-native-j-shared-long.md). Thus the additive centered energy per ordered pair is \(O_*(A^\alpha C_0 R B H)\). The extra original unit gate from the raw column whose digit is zero may be dropped in this positive fixed-group norm, since it is a scalar gate at fixed c, not a new mask on the surviving digits. The double-zero term is one shared \(t=0\) with coefficient \(O_*(R B)\) per ordered pair and c. Using the contraction from the full ridge, the two total relative factors in the positive right norm, normalized by \(C_0 RZ\), are therefore
\[
                       A^\alpha B/H,\qquad R B^2/H^2 .                       \tag{2}
\]
Cross terms are treated by norm triangle for the positive ridge, not by removing axes from an arbitrary signed mask.

For later intersections the sum of the ordinary full centered energies of ordered or unordered-long group tables (without these added axes) is \(O_*(C_0 RZ)\), and the sum of the fixed-mark group energies is also \(O_*(C_0 RZ)\). This uses the same packed and folded positive coefficient majorants as the original ridge: the source tables partition by the actual right group, and the sum of the squares of positive subtable majorants is at most the square of their sum. The genuine unit gates \((c,Q)=1\) stay; the two distinct true long primes persist in Q, and the I(7) small companions are coprime to u,r. This is a summed estimate, not independent \(\ll C_0RZ\) bounds charged once per group.

## 2. Physical four peaks: absorb both p's

Use the convolution expression \(\sum_h a_h U_c^*M_hU_c\) of the published ridge. The \(h=0\) component per group and its sum cost \(P_*^{-1}\) times the full energy, including (2) if needed. Large h tails are paid by contraction before opening; all remaining nonzero h are units modulo c. Work on one ordered \((v,w)\) group with its full h range; the two copies have their own p,b and p',b'. The original ridge norm is positive, and the following estimates of its individual h contributions may use absolute values.

Poisson each digit in (1). The two integer peaks \(Y,Z\) satisfy
\[
  vY\equiv wZ\equiv \xi\pmod {cb},\qquad
   |Y|,|Z|\ll_* cB/H ,
\]
and each hat has bounded modulus at its normalized peak. Choose a common smooth positive envelope with width \(T_0\asymp (C_0 B/H) A^{\varepsilon_1}\) after taking tails to arbitrary negative-power accuracy. For any such \(Y,Z\), the common lift \(\xi\bmod cb\) is uniquely \(vY\bmod cb\); its physical value x is \(p vY\bmod c\). Thus after the \(1/b\) in (1), a retained peak pair carries absolute weight at most \(O_*(H^2/B)\); one does not pay another lift multiplicity. The other side has \(Y',Z'\) in the same common envelope. In the global reciprocal coordinates \(y=-A_*/x\), \(y'=-A_*/x'\), the h-translate is \(y'=y-h\bmod c\).

Absorb the true marks into the **integers**
\[
       M=pY,\quad N_1=pZ,\qquad M'=p'Y',\quad N'_1=p'Z' .
\]
They all lie in common centered boxes of width \(T_1\asymp R T_0<c/4\) for sufficiently small fixed loss. Let \(A_*=A\bar\delta\) as a unit modulo c. The exact local conditions, independent of p,b after these coordinates are fixed, are
\[
 \begin{gathered}
 x\equiv vM\equiv w N_1,\quad x'\equiv vM'\equiv wN'_1\pmod c,\\
 M'\equiv \frac{M}{1+\mu M}\pmod c,\qquad
 \mu=h v/A_*\pmod c ,
 \end{gathered}                                                     \tag{3}
\]
where M and \(1+\mu M\) (hence \(M'\)) are units. This sign corresponds to \(y'=y-h\); using the opposite global translation convention only changes \(\mu\). Define the **actual integers**
\[
 D=(vM-wN_1)/c=p\,\frac{vY-wZ}{c},\qquad
 D'=(vM'-wN'_1)/c .
\]
The common lift modulo \(c b\) gives \(b\mid (vY-wZ)/c\), not just congruence of its mod-c components. Thus \(p b\mid D\), and \(p'b'\mid D'\). When D is nonzero there are divisor-many choices of \((p,b)\); after choosing them, \(Y=M/p,Z=N_1/p\) and the unique lift are determined. This argument also works when p divides b (requiring the actual product \(p b\)). Likewise on the other side. There is no hidden sum over a lift index after multiplying the four hats, even if distinct p choices lead to the same inflated coordinates.

### 2a. Neither D nor D' zero

After the two divisor counts, bound just the four boxes, the mod-c conditions (3) and the unit exclusions. Write \(L_1=C_0/T_1\asymp_* H/(RB)\), retaining losses as small fixed powers. Complete with smooth positive caps on the four integer boxes. Their Fourier coefficients are \(O_*(1/L_1)\), rapidly decaying outside \(|a|\ll_*L_1\); set the truncation at \(L_1 A^{\varepsilon_2}\) with sufficiently small fixed \(\varepsilon_2\) and use arbitrary-order tails. For a frequency tuple \((a,b_1,a',b_1')\) the complete sum is over one M, with phase coefficients
\[
 a+b_1 v/w,\qquad a'+b_1' v/w
\]
on \(M,M/(1+\mu M)\). At a prime \(s\in\{u,r\}\), if the two coefficients are not both zero, this complete rational sum with the two excluded points has size \(O(\sqrt s)\) by prime Weil (if just one coefficient is nonzero it is actually \(O(1)\)). If both vanish, its size is \(O(s)\). For fixed \(a\), \(b_1\) in its short Fourier window is pinned modulo s because \(v/w\) is a unit; the same holds for the other pair. Thus the Fourier weight of simultaneous vanishing at a specified s is \(O_*(L_1^{-2})\). If it happens at both primes, then \(a w+b_1v\) and \(a' w+b_1'v\) vanish as integers since \(V L_1 A^{\varepsilon_2}\ll c\); the distinct true long primes and \((v,w)\le A^\alpha\) force all four frequency indices zero. In particular that case has weight \(O(L_1^{-4})\), not just \(O(L_1^{-2})\).

The four-box count per \((c,h,v,w)\), with p,b,p',b' accounted for by the actual divisors, is therefore
\[
      \ll_* \sqrt{C_0}
            \left(1+\frac{\sqrt{\max(N,V_b)}}{L_1^2}\right)
             +\frac{C_0}{L_1^4}.                                    \tag{4}
\]
The estimate is uniform in the retained h and fixed δ. In the h-form the physical pair weight is \(O_*(H^4/(B^2c))\) from the two peak amplitudes and unitary Fourier normalization; \(\sum_h|a_h|\ll1\). Summing over c and ordered \(v,w\), the three relative factors in the ridge norm are
\[
        \frac{H^2}{R B^2\sqrt{C_0}},\qquad
                        \frac{R}{\sqrt N},\qquad
                        \frac{R^3 B^2}{H^2},                        \tag{5}
\]
since \(V_b>N\). This calculation uses the former \(T_1\) inflation once and does not charge p and p' again.

### 2b. Exactly one of D,D' zero

Write \(s_0=(v,w)\le A^\alpha\), \(v=s_0 v_0,w=s_0 w_0\). For definiteness \(D=0\) forces \(M=w_0 m,\ N_1=v_0 m\) as integers with \(0<|m|\ll U_1=s_0T_1/V\). Since the true p does not divide \(w_0\), the integer \(p\mid M\) gives \(p\mid m\), leaving divisor-many p even though b can now take its full \(O(B)\) range. At fixed m, the other side's \(M'\), then \(N'_1\), are each pinned modulo c and at most one integer in its short box, because \(T_1<c/4\) and (3) is a true Möbius bijection on the allowed units. Its nonzero \(D'\) then permits divisor-many p',b'. Thus this case has \(O_*(B U_1)\) records per \((c,h,v,w)\) and relative ridge loss at most \(O_*(s_0 H/V)\) after the same pair weight. The reflected argument is identical. This is not obtained by the four-box bound with an extra free b.

### 2c. Both D,D' zero

Now \(M=w_0 m,\ M'=w_0 m'\), and (3) gives \(m'=m/(1+\kappa m)\bmod c\) with \(\kappa=\mu w_0\) a unit. Both m's are nonzero and p divides m, p' divides m', so those marks remain divisor-level. Only b,b' give \(O(B^2)\) free choices. The exact short hyperbola is
\[
             (m+\bar\kappa)(m'-\bar\kappa)
                       \equiv -\bar\kappa^{\,2}\pmod c .
\]
It has \(O_*((1+U_1/X_0)^2)\) points in the actual two m-windows, \(X_0=c^{1/4-.001}\), by the compact hyperbola argument of [matched dual peaks](2026-12-16-first-box-native-j-matched-dual-peak.md). For completeness split each interval into pieces of length \(X_0\) and translate to centered integers i,j. Writing the shifted equation \((i+A_0)(j+B_0)\equiv D_0\pmod c\) with \(D_0\) unit, simultaneous Dirichlet with parameter \(\lfloor c^{1/4}\rfloor\) gives \(1\le d_0<c\), \(d_0\ll c^{1/2}\), and representatives \(A_1\equiv d_0 A_0,B_1\equiv d_0 B_0\) of size \(O(c^{3/4})\). The true integer \(d_0 i j+A_1 j+B_1 i\) then lies in an interval of length \(o(c)\), and a single congruence allows \(O(1)\) values \(m_0\). For each, \((d_0 i+A_1)(d_0 j+B_1)=A_1B_1+d_0m_0\), a nonzero polynomial-size integer since it is congruent to \(d_0^2D_0\bmod c\), \(c=ur\) squarefree, \(d_0<c\). Divisor counting bounds the solutions. No primality of m or d_0 is required.

The resulting relative factor is
\[
                  \frac{H^2}{C_0 R}(1+U_1/X_0)^2 .                 \tag{6}
\]
The short hyperbola is applied to **m**, not to the original raw digit a or the unrestricted peak M.

## 3. Exact grouping and existing intersections

The above is a bound for the full positive ordered-\((v,w)\) ridge norms after the zero-digit correction (2). For a fixed unordered pair \(\mathfrak L\) of true distinct long primes, there are at most \(O_*(A^{2\alpha})\) possible ordered \((v,w)\). Cauchy in this genuine positive norm (weighted by the actual nonnegative ridge multiplier) proves the same-group square bound with this one factor \(A^{2\alpha}\). This is the only step enlarging the ordered raw pair to different short companions or reversing slots. It is not inferred by taking subsets of a signed bound for a particular peak match.

The published ridge uses \(B^\flat\) on true t units with both exact means, not the raw table in (1). Its two linear corrections commute with splitting by \(\mathfrak L\). In the axis bounds of [the ridge paper, §2](2026-12-16-first-box-native-j-smooth-left-ridge.md#2-exact-right-unit-axis-trimming), keep each true long group as its own common coefficient subtable before applying the same lower-modulus #578 estimate at fixed u or r. Summing the right squared norms across groups costs no new factor (positive majorants and the actual partition); the same argument at fixed u, respectively fixed r, applies to the centering leakage formula there. Consequently the sum of the two raw-axis energies and the two leakage energies relative to \(C_0 RZ\) is bounded by the old factors \(R/N+R/V_b+O(R\mathcal D/C_0^2)\) and \(R/N^2+R/V_b^2+O(R\mathcal D/C_0^2)\). Right unit projection is a contraction; norm triangle in the positive ridge transfers the grouped result to the exact \(B^\flat_{\mathfrak L}\) with those errors. The true index \(p\) may be kept in the same positive coefficient partition when a fixed-mark energy is needed, with sum \(O_*(C_0RZ)\).

To isolate the newly paid same-\(\mathfrak L\) slice of the **actual previously restricted ordinary** kernel, subtract its intersections explicitly:
* h=0 uses its own \(P_*^{-1}\) positive group norm, and low nonzero h the same \(\sum_{0<|h|\le H A^{.005}}|a_h|\) times group energy. For h-mark, set \(X_{\mathfrak L,h}=\sum_{p\mid h}B^\flat_{\mathfrak L,p}\); the summed fixed-mark group energy gives \(R^{-1}\) for its own squared norm and \(R^{-1/2}\) for mixed terms, exactly as in the ridge paper. The low-h/mark intersection has both factors.
* For the two local effective equalities and their intersection use the actual ordinary local diagonal and remaining complete-coordinate contractions of the [low-h/local note](2026-12-16-first-box-native-j-ridge-low-h-local-equalities.md), now separately in every \(\mathfrak L\). The same estimates hold with \(X_{\mathfrak L,h}\), its complement, or their pair because these projected source tables still have both exact means. This also gives the intersections with a short h band.
* The previous true smaller group \((p,b,v,w,a_1)\) lies inside \(\mathfrak L\), so its same-group intersection is exactly its already paid same-group piece, with the matched true h/mark/local restrictions handled there by their contraction arguments. There is no implication for an arbitrary old completed-\(\ell\) peak mask.

All these are finite inclusion-exclusion steps on the exact underlying source labels. The group corrections are paid in their own norms before forming those signed comparisons. At the original 64 corners the full positive same-long-pair W exponent is at most \(-.0121375\), limited by the unit-axis/mean correction; the raw positive grouped estimate alone is at most \(-.024945\). The previously separate low-h intersection still has its strict \(-.0008975\) margin. This leaves the ordinary signed ridge with **different unordered true long-prime pairs**; it permits exactly one common true long prime or none. It still needs the genuine squared power saving \(>.007785\) from the first-capacity baseline, not another diagonal estimate.

[Integer lifts, peak-completion cases and correlated corner audit](check_first_box_native_j_ridge_same_long_pair.py).
