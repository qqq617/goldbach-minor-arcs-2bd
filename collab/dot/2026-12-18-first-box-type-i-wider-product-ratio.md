# First-box Type I: wider short rational product ratios

Status: strengthen the short rational product class of [7813ce5a](2026-12-17-first-box-type-i-product-ratio.md) from height \(A^{.038}\) to height \(A^{.0618}\), in the same independent 0968df85/ecff2cf2 physical inverse-row comparison. This is a bound on that class, not on all unequal product residues, nor a transfer to Selberg/Frobenius. One can replace the old short-height estimate by this one, or apply it only to the additional annulus after the old one.

Keep the exact original denominator and residue labels, \(\ell\)-majorant and mode coefficients of 7813ce5a. For a fixed primitive signed \(a,d\), \(0<|a|\le T,\ 1\le d\le T,\ (|a|,d)=1,\ T=A^{.0618}\), use its relation \(aQ_1\equiv dQ_2\pmod{uR}\). Both \(a,d\) are units modulo \(uR\) by coprimality and the actual denominator units. The exact-zero product difference \(aQ_1=dQ_2\) has raw gcd \(\gg V^2/T>A^{.470}\) so belongs to the previously paid gcd class; otherwise the nonzero difference recovers \(u,R\) divisor-level. The true right match gives \(R\mid ak-dk'\). Its left phase is the one in 7813ce5a and the zero left frequency is exactly \(ak=dk'\), since \(TH\rho<u\) with fixed slack. That axis is still paid independently by §3 of 7813ce5a, with no \(T^2\) loss and with \(T\ll H\). If applying this after the larger zero-left numerator-ratio cut of d9103a92, the exact axis here was already removed there, because its primitive numerator ratio height is at most \(A^{.0618}<A^{.159}\). In the separate high-pass rerun b7478997 the complete left axis was removed independently; no zero-left estimate from that rerun is needed here.

The strengthening is purely in the nonzero-left part, after the actual signed \(\ell\) sum \(O_*(\sqrt N)\). Dyadically fix the shortest vector length \(\lambda_1\asymp Z\) in the actual last-pair lattice \(\{(v,w):s_4v-s_3w\equiv0\pmod R\}\). For every fixed first digit pair the affine cap bound is
\[
          O_*(1+H/Z+H^2/R).
\]
The constant and area terms can use the naive \(O_*(V^4)\) denominator records, with \(u,R\) recovered from \(aQ_1-dQ_2\), and \(O_*(H^2)\) first digits. Their right ratios after all primitive witnesses are
\[
      O_*\!\left(\frac{\rho V T^2}{P\sqrt N}
                         \left(1+\frac{H^2\rho}{V}\right)\right).
\]

For the \(H/Z\) cap term, also use the actual short-vector integer geometry **in that same shell**:

* If the chosen shortest vector has \(s_4v-s_3w\ne0\), fix \(s_3,s_4,v,w\) in \(O(V^2Z^2)\) ways and recover \(R\) as a divisor. Then \(Q_1\equiv\bar a d Q_2\pmod R\) permits \(O(V\rho)\) first products, ordered factorizations at divisor level, and \(u\) comes from the same nonzero product difference as above. The two denominator bounds combine as \(\min(V^4,V^3\rho Z^2)\). Therefore
\[
        \frac1Z\min(V^4,V^3\rho Z^2)\le V^{7/2}\sqrt\rho ,
\]
which removes the need to use the \(O(H^3)\) digit fallback for the short vectors. Multiplying this by \(H^3\sqrt N\), dividing by \(\mathfrak B=NP(V/\rho)(VH)^2\), and summing \(O(T^2)\) witnesses gives the right ratio \(O_*(\rho^{3/2}\sqrt V H T^2/(P\sqrt N))\).
* If the chosen shortest vector has \(s_4v-s_3w=0\) over the integers, the exact primitive direction requires \((s_3,s_4)\gg V/Z\). There are \(O_*(VZ)\) last denominator pairs and \(O(V^2)\) first pairs; recover both moduli from the product difference, never from a zero short-vector integer. Thus \(V^3 Z\) cancels the \(1/Z\) of the cap term. The right ratio is \(O_*(\rho H T^2/(P\sqrt N))\).

No denominator bound for one type of shortest vector is used on the other type, and the argument is valid under all original cap/unit and prior complement masks independent of \(\ell\). The \(O(T^2)\) witness count is taken only after the actual left sum; select a witness canonically or use the displayed upper counts. The dyadic \(Z\) sum is logarithmic.

With the same correlated frame and actual prefactor \(H/(\sqrt{VF}\rho^2)\sqrt{E/\mathfrak B}\), the maxima at \(T=A^{.0618}\) are
\[
\begin{array}{c|r}
1\text{ in the cap}&-.0029525\\
H^2/R\text{ in the cap}&-.000285\\
H/Z\text{, nonzero short-vector integer}&-.00161875\\
H/Z\text{, exact-zero short-vector integer}&-.0766775\\
\text{exact left axis}&-.003465
\end{array}
\]
and every power decreases in \(\log_A\rho\). The cap height is imposed exactly at the stated exponent; no fixed power widening is absorbed in the narrow area-term margin. The high-height, nonzero-left signed covariance remains open.

[Exact arithmetic checker](check-first-box-type-i-wider-product-ratio.py): short-vector shell interpolation inequality, signed witness height margins, exact correlated endpoints.
