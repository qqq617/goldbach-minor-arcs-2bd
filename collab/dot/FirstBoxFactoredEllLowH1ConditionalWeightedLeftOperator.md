# Primitive left row operator with two exact right-prime factors

This is a strengthening of the **unweighted** primitive left variance on the same h=1 source, using the [joint-z reconstruction](FirstBoxFactoredEllLowH1JointZPrimitiveLeftNorm.md) and its [uniform zero-energy annex](FirstBoxFactoredEllLowH1JointZUniformZeroEnergy.md). Fix an actual signed c in its source aperture, any fixed separated original real modes, and two distinct true right primes \(p_1,p_2\) in their genuine roles at scale S. Put \(m=p_1p_2 M\), where \(M\asymp S^2\) is the product of the other two actual right primes. The reconstructed left coefficient normalized by \(J_0\) satisfies
\[
     \sum_{M\ {\rm actual}}\! |\mathscr L(c,p_1p_2 M)|^2
                         \ll_* S^2 J_0 (B+J_0).                \tag{1}
\]
There is **no average over c, p₁ or p₂** in (1). Original \(c_1=c/f\) unit conditions are retained in the left records. The result uses the same actual \(h=1\) dyads up to \(B\le A^{.2903}\) and its original high \(J_0\). Section 3 gives the stronger genuine weighted A-row operator, allowing the first two right roles to vary together at fixed c and common left modes. Neither remaining right prime's signed digit table is inserted inside the positive M norm. This is not a joint bound on those weighted arms, a spectral transfer, or a first-box closure.

## 1. Transfer inversion only on complete pair periods

At fixed true real modes, the exact left additive reconstruction before reciprocity has phase \(e_d(\nu A'c_1\overline{a be z p_1p_2 M})\), actual \(w=T d,\ T=fj_v m_0H,\ a\mid T\), signed \(z=s u_z\ne0,\ s=(z,m_0)\), and actual nonzero \(\nu\). Its only dependence on M after the original log-product separation is through this unit phase and the right unit gates. In the **whole positive** squared left norm extend M to integer \(M\asymp X=S^2\) under a fixed nonnegative smooth majorant \(\Omega(M/X)\), setting *each w-record* to zero unless \((M,w)=1\). Each genuine original M is unchanged, since its two prime factors exceed w. Both fixed primes also exceed w. One may omit any extra \((M,c)=1\) restriction only on the resulting positive square. This is not a replacement of the signed right coefficients, and no arithmetic smoothing of an original p table is required.

After expanding the **whole** square, fix the two left records with actual \(w,w'\). Their common period \(L_*=[w,w']\) both controls the exponent and carries both original w-unit gates, even if \(d\mid w,\ d'\mid w'\) are proper divisors or the two w's overlap. In that period, \(M\mapsto M^{-1}\) permutes \(U_{L_*}\) and leaves the common supported set exactly fixed. Consequently the complete mean of the pair term is identical to the complete mean with the M inverse replaced by an **additive dummy integer \(t\)**; in the latter retain \(1_{(t,w)=1}\) in each individual summand. We do **not** apply inversion to a short incomplete weight or identify the Fourier coefficients frequency by frequency.

For a bounded periodic function of period \(L_*\), smooth Poisson on the full \(M\) or t line gives its complete mean times \(X\int\Omega\), with any power error \(O_D(X(L_*/X)^D)\) by the decay of \(\widehat\Omega\) in the nonzero rational frequencies. Here
\[
       X/L_*\gg S^2/W^2\ge A^{.01968}
\]
up to fixed constants, and both signs and all actual records have polynomially bounded scales. With the same truncation of the original Schwartz tails by sufficiently large derivative order, the summed replacement error is arbitrarily small. Thus the resulting positive norm is the same, up to this error, as the t-square in which only the inverse of M has been changed to t. The original c₁ and the \(z\), a and fixed-prime inverses are untouched, and this transfer is uniform for any fixed actual c.

## 2. The true effective widths after opening the t-unit gates

We can now use actual unit expansions on the positive t-square. At fixed c, merge only divisor-many f|c by divisor Cauchy. Apply Minkowski to the true fixed \(j_v,m_0,H,a,s\) tags. For each term open \((t,w)=1\) with \(h\mid(t,w)\). Pointwise divisor Cauchy over \(h\mid t\) is legitimate on the smooth positive t interval (which is away from zero). Then group \(b_1=(h,d)\) using only divisor-many tags at each h. Write \(t=h t_1,\ d=b_1 d_1\). Since \(h\mid T d\), the true \(h/b_1\) divides T (prime-power assertion); it is also coprime to \(d_1\). Across the actual d records the effective denominator width is \(R=W/(Tb_1)\), and t₁ length is \(X/h\). Crucially
\[
           \frac{X/h}{R^2}\gg \frac{S^2}{W^2}\,T b_1\gg1 .
\]
Thus the additive rational large sieve on the **whole original smooth t₁ window** costs \(O(X/h)\): distinct effective fractions have spacing \(\gg R^{-2}\), and their Gram row sums after ordinary smooth Poisson are \(O(X/h+R^2)\). This works for composite effective denominators and the modulus-1 residue; no fake t₁ unit condition is added.

The individual effective fraction is \(\nu\overline{u_z}/d_1\) multiplied by the fixed scalar \(A'c_1(h/b_1)\overline{a be s p_1 p_2}\) in the appropriate finite units. These are units of its actual \(d_1\) by \((c_1,w/f)=1\), \((a,d)=1,(A'be,w)=1,(z,d)=1\), \(p_i> w\), and the definition of \(b_1\). For any two actual denominators the scalar cancels in their equality (multiply by the single fixed denominator, and its numerator is a unit modulo the combined reduced denominator). Thus the exact frequency collision is precisely the [uniform zero-energy annex](FirstBoxFactoredEllLowH1JointZUniformZeroEnergy.md) condition \(\nu\overline{u_z}/d_1\equiv\nu'\overline{u_z'}/d_1'\pmod1\), with actual widths \(R,\ V=J_0a/T,\ U_z=W/(fBs)\). Its absolute energy bound is \(O_*(R V U_z+V^2 U_z^2)\), including all legitimate wraps and true nonzero numerators. The same estimate includes subunit apertures by the original smooth tail truncation: if no nonzero integer is inside the effective enlarged interval, there is no such term.

Multiply this energy by \(X/h\) and the square of the exact left weight bound \((B/W) f s/(m_0 a)\). The two resulting terms are
\[
  \ll_* X B J_0\, \frac{f s}{m_0^2 a T^2 h b_1}
      \;+\; X J_0^2\,\frac{f}{m_0^2 T^2 h}.
\]
They are summed over \(h,b_1\) by \(h=b_1h_0,\ h_0\mid T\): the first uses \(\sum b_1^{-2}\), the second the harmonic sum. Then take the square root and the original Minkowski sums over \(j_v,m_0,H,a,s\). Here \(T=fj_vm_0H,\ a\mid T,\ s\mid m_0,\ s\le m_0\), so the factors are \(\sqrt f/(m_0 T)\) with at worst a factor \(\sqrt{s}\) in the B term, summable in \(m_0\) and harmonic in \(j_v,H\). The remaining f are divisor-many at the **fixed** original c, not an independent ambient f sum. All actual z and \(\nu\) tails are included through the same smooth dyads. This proves (1) with the same physical units, no c average, and no assumption on either remaining right signed coefficient inside the norm.

## 3. Actual weighted A-row and its off-equality gain

At fixed c and the original modes, let \(A_1\) run through products of two actual right primes in its two disjoint role colors. Fix the role colors independently before the norms (the usual exact finite coloring average if starting from the ordered genuine four-distinct sum); both row colors are disjoint from the two M-role colors. Compress any repeated factorization into a single coefficient \(\alpha(A_1)\) (there are only boundedly many; with ordered disjoint sets there is at most one). The row weights may depend arbitrarily on the fixed actual c,x and the row's original prime/digit labels and modes, but not on M or the left summation records. All original row prime deletions can therefore be retained. Original M-independent caps and any separated phase \(A_1^{it}\) can be put inside \(\alpha\); the common M phase has modulus one outside. The true estimate is
\[
 \sum_{M\ {\rm actual}}\left|\sum_{A_1}\alpha(A_1)\,
                     \mathscr L(c,A_1 M)\right|^2
       \ll_* S^2 J_0\left(B\|\alpha\|_2^2+J_0\|\alpha\|_1^2\right).   \tag{2}
\]
At a fixed true M its own two colors keep **every** participating row product disjoint from it. The subsequent smooth integer M majorant enlarges just this already-defined positive square; no assertion about assigning primes to artificial values of M is used.

The pair-period transfer above works on the two actual rows \(A_1,A_2\): all their primes exceed w and w′, so the real \(\overline{A_1},\overline{A_2}\) unit factors stay in their own phases while only the common M inverse is replaced on complete paired periods. Every \(m\)-independent c and left cap remains, and the positive error can be summed against the polynomial-sized row weights (or first rescale \(\|\alpha\|_1\) to at most 1). The same \(h,b_1\) and rational large sieve therefore apply. This time the exact effective frequency is \(\nu\,\overline{u_z A_1}/d_1\) after stripping only the common unit scalar. We need its weighted collision count, not two independent factor moments.

Write \(d_1=\gamma D,\ d_1'=\gamma D'\), \((D,D')=1\), and then \(\nu=D n,\nu'=D'n'\) as forced by reducing the true frequency equality in the two separate denominator factors. The remaining exact congruence is
\[
                \gamma\mid n A_2 u_z'-n' A_1 u_z .
\]
All four signed integers \(n,n',u_z,u_z'\) are nonzero. Their effective magnitudes are \(|n|,|n'|\ll_* J_0 a/T\le J_0 A^{o(1)}\) and \(|u_z|,|u_z'|\ll_* W/(fBs)\), with nonempty actual \(B\gg1\). Thus even after the fixed subpower tail enlargement all four magnitudes are strictly less than **every actual right prime**: \(J_0\le A^{.027835+o(1)}\), \(W\le A^{.29005+o(1)}\), and the right primes are at least \(A^{.29989+o(1)}\). This true order of heights is used only after making the original Schwartz tails arbitrarily small. Both signs may be present; equality of prime valuations uses absolute values of the nonzero products.

If the integer carrier is nonzero, freeze \(D,D',n,n',u_z,u_z',A_1,A_2\) first and recover \(\gamma\) by divisors. There is no A-role coprimality assumption between the two records in this step. At fixed \(D,D'\), the true nonzero n lists have sizes \(O_*(V/D)\), \(O_*(V/D')\) (empty when the enlarged interval has no nonzero integer), and \(d_1,d_1'\) are determined as soon as \(\gamma\) is recovered. Sum \(D,D'\) harmonically. This contribution is \(O_*(V^2 U_z^2\|\alpha\|_1^2)\).

If the carrier is zero, \(n A_2 u_z'=n' A_1 u_z\). Any actual prime in one \(A_i\) cannot divide a smaller nonzero \(n,n',u_z,u_z'\). Consequently comparison of every prime valuation forces \(A_1=A_2\) exactly. This includes zero, one, or both cross-row prime coincidences: sharing only one prime is insufficient, and with fixed ordered disjoint roles equality also identifies each prime's own role. After canceling the matched product, the remaining equality is the genuine signed product equality \(n u_z'=n' u_z\). For fixed \(\gamma,D,D'\), the \(O_*(V\gamma U_z/R)\) possible nonzero product values each have divisor-many factorizations; summing over \(O((R/\gamma)^2)\) denominator cofactors and then \(\gamma\) gives \(O_*(R V U_z)\) per matched row. Multiply by \(\|\alpha\|_2^2\). Thus the actual weighted collision bound is
\[
                O_*(R V U_z\|\alpha\|_2^2
                      + V^2 U_z^2\|\alpha\|_1^2).
\]
Putting the same positive large sieve \(X/h\), exact normalized weight and j/primitive-support dyadic sums around these two terms gives (2); the coefficients of the two row factors are respectively \(S^2 B J_0\) and \(S^2 J_0^2\). Neither the nonzero count nor the zero term introduces M dependence into \(\alpha\).

For instance, on a true one-spectator physical spike row in the near-wavelength range, there are divisor-level many r factors at each actual integer x and \(O_*(L)\) p hits, so \(\|\alpha\|_1^2\ll_* L\|\alpha\|_2^2\); the second term of (2) is then strictly smaller than the first (\(J_0 L/B\ll A^{-.11+o(1)}\)). This is a genuine row gain relative to independent fixed-A triangle. It still does not bound the counterpart with both remaining signed digit waves: their separate absolute second norms can cost the factor \(K\sqrt{H_1}/\sqrt S\) in the angular comparison at full j. No cancellation in that final two-wave correlation is claimed.
