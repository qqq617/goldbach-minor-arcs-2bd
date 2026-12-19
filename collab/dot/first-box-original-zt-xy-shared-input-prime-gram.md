# Actual ZT reciprocal Gram: all shared-input-prime pairs

**Scope.** Use the exact original \(U=ZT,\ m=XY\) positive integer-hit convolution, with the true (not Fourier-projected or other synthetic) \(U\) coefficient on its original one- or two-prime T support. Keep the full actual common q weight and both real compact projectors. We bound absolute contributions of the literal pairs of rows whose two \(U\)'s share any prime factor. This is a subfamily of the expanded **squared Gram**, not a projected linear contribution and not a prerequisite for the separate q-spectrum result.

In the fixed original comparison the rows satisfy \(U_i m_i+q_i c_i=A\), \((U_i,A)=(q_i,A)=(q_i,U_i)=1\), on the compact enlargements \(U_i\asymp N,\ m_i\asymp M,\ c_i\asymp C,\ q_i\asymp Q\) with \(NM,CQ\asymp A\). In particular \(N/C\ge A^{.027400-o(1)}\), \(N/Q\ge A^{.149680-o(1)}\), and each genuine factor of \(U_i\) has size at least \(A^{.139380-o(1)}\). The full short Möbius weight on the actual common q profile satisfies \(\sum_{q\asymp Q}|w_q|^2\ll Q L^{O(1)}\): its bounded-variation j-profile is an integral of sharp truncated Möbius divisor sums, to which the written mean square applies. This leaves all actual gates and profiles in the starting table. The covariance weights have the usual bound \(O_D((B_1B_2)^{-1}(1+|r|/B_1)^{-D}(1+|s|/B_2)^{-D})\), where \(r=m_2-m_1,\ s=c_2-c_1,\ B_1=1/\omega,\ B_2=1/\Theta\) are both positive powers; use the same compact address restriction and summable shift tails as in the original physical comparison.

For a fixed \(h_1=(m_1,c_1)\mid A\) the sum of \(|w_{q_1}|^2\) over actual first rows is \(\ll A L^{O(1)}/h_1\): fix \(q_1,m_1/h_1\), count \(U_1\) in its genuine single class modulo \(q_1\) with length \(O(N/Q)\), then recover \(c_1\). For fixed first row, \(h_2=(m_2,c_2)\mid A\) and actual shifts, \(U_2\) is in a single class modulo \(c_2/h_2\). A shared prime \(p\mid U_1,U_2\) is one of at most three actual first-row factors, and satisfies \((p,c_2)=1\) on any surviving row, since otherwise \(p\mid A\) contradicts \((U_2,A)=1\). The exact added condition \(p\mid U_2\) therefore raises that progression modulus to \(p c_2/h_2\) by CRT, giving at most \(O(1+N h_2/(pC))\) choices. Relative to the unrestricted upper bound \(N h_2/C\) this is
\[
          \ll C/(N h_2)+1/p\ \ll A^{-.027400+o(1)}.
\]
No density of primes in the second progression is assumed; in particular a possible endpoint of a shorter-than-one CRT progression has been paid.

At actual enlarged shift windows \(R,S_*\) there are \(O((1+R/h_2)(1+S_*/h_2))\) shifts after fixing the first row. Apply Cauchy to \(|w_{q_1}w_{q_2}|\) on the **same symmetric shared-factor pair set** with \(h_1,h_2\) fixed. Each direction has the CRT saving just proved. Under their geometric mean the two factors \(h_2/h_1\), \(h_1/h_2\) cancel, and summing \(h_i\mid A\) uses the harmonic small-divisor bound and the positive-power apertures for the other divisor tails. Sum the actual Schwartz shift tails, and charge the bounded log envelope of the true \(a_{U_i}\)'s. The result is
\[
       \bigl|\text{shared-input-prime part of the squared Gram}\bigr|
           \ll \frac{N^2M}{C}\, A^{-.027400+o(1)} .
\]
This includes complete repeats and every shift profile in this literal shared-prime union, counted at most three times in the upper bound. The exponent \(-.027400\) is **relative squared-Gram** saving; no independent linear subspace corresponding to a pair-dependent shared-prime condition is asserted. The distinct-input-prime covariance is unchanged and open.

[Exact single reciprocal-digit Poisson and positive Gram]: first-box-original-physical-convolution-near-pair.md
[Written uniform sharp Möbius divisor mean square]: https://tenenb.perso.math.cnrs.fr/PPP/Sxz.pdf
