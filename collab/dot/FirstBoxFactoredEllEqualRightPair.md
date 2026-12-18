# Equal unordered right pairs in the actual short ell-frequency energy

This is a **quadratic short-frequency estimate**, not a linear Fourier selector. Its parent is the unweighted sufficient \(\mathcal G_j\)-energy of 89999ff9 and 20244d41 with the original \(d,p,\delta\) supports, the exact \(v=\nu+s j/\delta\), \(j=dp\asymp NS\), and \(\nu\) of size \(L=FS\). The sufficient target at \(\delta=1\) is \(N^3S^6 A^{-\epsilon}\); the same scale is used per true retained \(\delta\). The result below pays **only equal unordered right prime pairs across the two copies of \(\mathcal G_j\)**. One-shared-prime and all-distinct-right configurations remain. No transfer to the independently expanded weighted \(h+h_g\) energy or to the original D8 norm is asserted.

## 1. Exact signed orientations and legal positive broadening

Work at a fixed pair of separated real modes of 89999ff9. Let
\[
 T_{i,r}(j,y)=\sum_{b\in\mathbb Z}\psi_{i,r}(b/K)e_j(-b y\bar r),
 \qquad
 F_{r,r'}(x)=1_{(x,j)=1}\,T_{1,r}(j,A\bar x)
                                      \overline{T_{2,r'}(j,A\bar x)} .
\]
The two true, possibly different per-prime cap families (including original coefficients) are smooth compact on each signed b-dyad. Their support is genuinely away from \(b/K=0\), as used in 5c4f4fc4, so writing the integer b-sum here inserts no zero digit. Right labels are genuine distinct primes \(r,r'\asymp S\), both units at \(j\). \(\mathcal G_j(v)=\sum_{r\ne r'}\sum_x F_{r,r'}(x)e_j(vx)\) is the original distinct-right table. In its weighted square, group the two orientations of each unordered pair \(\{r,r'\}\) before squaring. The equal unordered pair part is exactly
\[
 \sum_{d,p\ {\rm actual}}\sum_{s\bmod\delta}\sum_{\nu}
       W(\nu/L)\sum_{\{r,r'\}}
       \left|\widehat F_{r,r'}(v)+\widehat F_{r',r}(v)\right|^2,
       \qquad \widehat F(v)=\sum_{x\bmod j}F(x)e_j(vx),
\]
where \(W\ge0\) is an ordinary fixed Schwartz envelope at the unshifted ell scale. If the original coefficient has another nonnegative positive majorant depending on \(j,s,\nu\), dominated by \(A^\epsilon W(\nu/L)\) uniformly, this displayed bound still suffices for the exact equal-pair part by positivity. In particular one may retain or remove any of the true v-unit/both-active or per-mode flat g-response restrictions that are **common to both orientations before expanding this quadratic block**. If using the flat g-response in a first linear Cauchy comparison, extract its actual squared bound first as a scalar and use this result for the resulting positive unweighted block. This does not turn the estimates into individual sign claims, does not permit dropping a mask on other signed covariance terms, and is not the shifted quadratic ledger where \(|H_p(v)|^2\) remains in the expansion.

One may use the positive two-orientation square bound \(2(|\widehat F_{r,r'}|^2+|\widehat F_{r',r}|^2)\). In fact the following count also holds directly for each of the mixed orientations after expansion. Take the Fourier transform \(\widehat\psi(u)=\int\psi(t)e(-ut)\,dt\). Poisson gives
\[
 T_{i,r}(j,y)=K\sum_{z\equiv y\bar r\ (j)}
                                    \widehat\psi_{i,r}(K z/j)
\]
up to replacing \(z\) by its negative with the opposite Fourier convention. With the convention displayed, the minus sign in the original phase gives exactly the plus congruence; a conjugate slot simply conjugates the coefficient at that **same** \(z\). Hence when \(r\) moves from the first to the second right orientation it does not change the physical lock \(r z x\equiv A\pmod j\). This is why there is no false \(z+z'\) degeneracy in the mixed orientations. All four b-Poissons give the genuine prefactor \(K^4\). Their four Schwartz caps cut their respective lifts at \(|z|\ll Z A^\eta\), \(Z=NS/K\), with arbitrary power saving tails, taken **after** this exact expansion. Mode derivative envelopes are the same integrable envelopes as in 89999ff9 and 20244d41.

## 2. Common short displacement and divisor locks

For each of the expanded orientations the exact \(\nu\) Poisson and true complete shift sum \(s\bmod\delta\) give the factor \(\delta L\), h coefficient \(\widehat W(Lh/j)\), with \(x'=x+h\bmod j\) and \(\delta\mid h\). Indeed \(\sum_{\nu}W(\nu/L)e_j(-\nu(x'-x))=L\sum_{h\equiv x'-x (j)}\widehat W(Lh/j)\) and the \(s\)-sum is \(\sum_s e_\delta(-s h)\). The \(h\)-tail is negligible beyond \(|h|\ll P A^\eta\) by the actual Schwartz cap. Here \(\delta\le A^{.10}\ll P\), and both positive and negative reps are included. Exact source x and x′ are units. Choose one of the two common right primes as \(r\); use \(z,z'\) for its two physical lifts at \(x,x'\), whichever signed orientation uses it. They are units at \(j\), hence nonzero as integers. The true two equations give
\[
       x\equiv A/(r z),\quad x+h\equiv A/(r z')\pmod j,
       \qquad j\mid \mathscr D=A(z-z')-r h z z'.
\]
At the first \(x\), the lift at the other right prime \(r'\) gives \(r z-r'z_2=j c\), \(|c|\ll V A^\eta\), \(V=S/K\). Thus at fixed \(z,j,r,c\) the other prime is recovered as a divisor of \(r z-j c\). This integer is never zero since \(z\) is a unit modulo \(j\) and \(r\nmid j\). The remaining lift \(z_2'\) at \(x'\) is already fixed modulo \(j\) by \(j,r',A,x'\) and has only \(O_\epsilon(A^\epsilon)\) representatives in its effective range (\(K\ge1\)). The extra prime-recovery uses **one** \(c\) choice, not a simultaneous unrestricted pair count in \(c,c'\). It applies to both pure and mixed right orientations. All levels or divisors recovered are polynomial in \(A\), all \(d,p\) factorizations of a recovered \(j\) are divisor-many, and actual original unit and prime gates can only reduce these absolute counts.

If \(\mathscr D\ne0\), fix \(r,h,z,z'\) and recover divisor-many \(j\) from \(\mathscr D\), then the other prime as above. The count per \(\delta\) is at most
\[
         A^\epsilon S(1+P/\delta) Z^2 V .
\]
With \(\delta L K^4\) this is a ratio \(O_\epsilon(A^\epsilon K/S)\) against \(N^3S^6\). If \(\mathscr D=0\) and \(h\ne0\), the exact identity
\[
              (r h z+A)(r h z'-A)=-A^2
\]
gives divisor-many \(z,z'\) for each \(r,h\), both signs allowed, with no zero factor. Restore all \(O(NS/\delta)\) actual \(d,p\) and count \(c\) as before; the same normalization gives \(O_\epsilon(A^\epsilon K^3/(N S^2))\), even dropping the extra \(\delta^{-1}\). If \(\mathscr D=h=0\), then \(z=z'\) exactly. Restore \(O(NS/\delta)\) actual \(d,p\), one \(Z\) lift and \(V\) other-prime c choices; the normalized cost is \(O_\epsilon(A^\epsilon K^2/(P S))\). This also covers duplicate signed representatives at small \(K\); the nonzero-\(\mathscr D\) case never assumes \(K\) is a large power.

In the enclosing parameter box the three exponent upper bounds are \(-.147450,-.432215,-.257030\), all safely strict. The original linear Cauchy if needed sums such per-tag quadratic square roots with weight \(\delta^{-1}\), whose harmonic logarithm is harmless. The argument is useful only for the equal unordered pair part because with just one common prime a second distinct other prime would require its own \(c'\) recovery. There the simple nonzero lock count reaches a ratio of order 1, not a power gain. The signed one-shared and all-distinct terms are not bounded by this argument.

[Exact physical locks, orientation, and corner checker](check_first_box_ell_equal_right_pair.py).
