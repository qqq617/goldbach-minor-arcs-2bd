# Native smooth-p high lifts: large p-content when the opposite left primes coincide

Use the native signed opposite-prime variance of [3fa120f6](2026-12-18-first-box-native-opposite-smooth-p.md), the actual shifted k-Poisson and both compatible low-lift estimates of [70735e15](2026-12-18-first-box-native-smooth-p-low-lift.md), and the optional already-paid [left-unit cleanup](2026-12-18-first-box-native-smooth-p-left-unit.md). In the **same opposite left prime** layout \(d=d'\ne u\), the actual branch \((p,g(r'-r))\ge A^{.1255}\) is small in the unchanged signed comparison, including its centered high-lift portion. Here \(p\) remains the smooth integer outer variable, and \(r,r'\) remain genuine right primes. This note does not combine the independent k-dependent GRH small-conductor mask, does not pay \(d\ne d'\), and does not close the generic same-left high-lift discrepancy.

## 1. Exact reduced lift and effective shifted aperture

Use the wide three-active right pairs of the comparison: \(r\ne r'\) with \(r\not\equiv r'\pmod u\), or their already retained narrower complement in that comparison. The scopes below use actual full common signed k bands with weight \(W(k/K)\) compactly supported away from zero. Write \(g=(u-d)/\ell\ne0,\ B=g(r'-r)\ne0,\ c=u r r'\). The actual units \((p,c)=1,\ (d,c)=1\) are kept and one can also retain \((p,d)=1\) after the separate cleanup. The Poisson term has the weight from the earlier chart
\[
 K\widehat W\!\bigl(-K(w/c+\gamma_p)\bigr),\qquad
 \gamma_p=\frac{A}{u\ell p}\left(\frac1r-\frac1{r'}\right),\qquad
 n=(d p w-AB)/c\in\mathbb Z .
\]
The p-content predicate here is on \(b=(p,B)\), and is independent of both k and lifts. Since \((b,c)=1\), from \(d p w=AB+c n\) we obtain \(b\mid n\). Put
\[
 Z=A^{.1255},\qquad b\ge Z,\qquad m=p/b,\quad
 B_0=B/b,\quad n_1=n/b,\qquad d m w=A B_0+c n_1 .
 \tag{1}
\]
All \(g,B,B_0,w,n_1\) signs are allowed. After absorbing uniformly negligible Schwartz tails at any desired polynomial precision, \(|w|\lesssim A^\epsilon c/K\): the **true** center is \(-c\gamma_p\), and \(K|\gamma_p|\lesssim A^{o(1)}\) on the original effective bands since \(AK/(NP S^2)\lesssim A^{o(1)}\). To justify the tail uniformly, use sufficiently many Schwartz derivatives in \(\widehat W\), the \(c\)-spaced original w progression and the polynomial number of other labels, not a fabricated compact w support. Equation (1), the original p support \(p\asymp S\), and \(AFH\asymp_{\log}N^2 S^2\) imply
\[
    0<|B_0|\lesssim FS/Z,\qquad
    |n_1|\lesssim A^\epsilon NS/(K Z).
 \tag{2}
\]
For the latter the \(A B_0/c\) term is \(O_{\log}(NS/(H Z))\), no larger than the displayed scale on the allowed bands. In particular \(0<|B_0|<d\) with fixed slack since \(f+\sigma-.1255-z<0\) uniformly. Reducing (1) modulo the true prime \(d\) shows \(n_1\not\equiv0\pmod d\), so especially \(n_1=0\) is impossible in this content branch. The root-counting argument does not assume that \(|n_1|<d\).

## 2. Divisor harmonic averaging of the true right-prime pairs

Fix the actual \(\ell,t,u,d\) (hence \(g\)) and a possible signed pair \(B_0,n_1\) in (2). Put
\[
              j=r'-r,\qquad h_0=|B_0|/(|B_0|,|g|).
\]
The actual identity \(b B_0=g j\) forces \(h_0\mid j\). Thus the actual signed jump lies in \(h_0\le |j|\le C_0 S\). The exact signed AP count is \(O(1+S/h_0)\) (and empty if \(h_0>C_0 S\)); here \(h_0\le |B_0|\ll FS/Z\ll S\), so it is \(O(S/h_0)\). From (1) modulo \(d\), for each such integer \(j\),
\[
                 r(r+j)\equiv -A B_0\,\overline{u n_1}\pmod d.
 \tag{3}
\]
This is a monic quadratic at the true prime \(d\), with at most two residue roots. Therefore each integer \(j\) allows \(O(1+S/N)=O(S/N)\) actual \(r,r'\) pairs, counting all lifts in the right interval since \(N\ll S\) with a fixed power margin. This is only an **absolute upper count on the true supported pairs**; it does not replace prime coefficients by a complete quadratic root count in a signed expression. The two primes are determined by \(r,j\); there is no further factor counting ways to represent the total product \(u r r'\).

Once \(B_0,n_1,r,r'\) are fixed, the original positive \(b=g(r'-r)/B_0\) is determined, and \(m\) divides \((A B_0+c n_1)/d\). This is a nonzero integer on admitted tuples: \(r\nmid A B_0\), since \(r\nmid A B\) on distinct opposite right primes and \((b,r)=1\). It has polynomial height, so divisor-many \(m\)'s suffice even though the original \(p=bm\) extension is smooth integer. Given \(m\), both p and w are recovered exactly. All original p and opposite-prime gates may be kept, or discarded only in this positive upper count.

Finally, for either sign of \(B_0\),
\[
   \sum_{1\le |B_0|\lesssim FS/Z}\frac1{h_0}
      \lesssim \tau(|g|)\log(2A)\lesssim A^\epsilon .
\]
For example expand \((|B_0|,|g|)\le\sum_{a\mid g,\ a\mid B_0} a\) and sum \(a/|B_0|\) over its multiples. The count of signed \(n_1\)'s is \(O(1+A^\epsilon NS/(KZ))=O(A^\epsilon NS/(KZ))\), since \(NS/(K Z)\) grows as a power even at the maximal \(K\). Consequently the total \((r,r',p,w)\) count per fixed \(\ell,t,u,d\) on the true effective aperture is
\[
 \lesssim \frac{NS}{K Z}\,\frac{S^2}{N}
                 \sum_{B_0}\frac1{h_0}
 \lesssim \frac{S^3}{K Z}.
\]
There are \(O(P^2F^2)\) actual \(\ell,t,u,d\), because \(d=d'\) fixes the opposite second left role. Use the \(K\) prefactor of the original Poisson weight and its bounded absolute size. Relative to the very same squared target \(P^2F^3S^3/K\), the entire content branch has ratio
\[
                 \frac{K}{F Z}
                 \le A^{h-f-.1255+o(1)}
                 \le A^{-.000500+o(1)} ,
\]
since \(h-f=2q-1\le.125\) at the actual corner. Smaller ordinary digit bands only help; the permitted arbitrarily small powers can be chosen below the strict margin.

## 3. Compatibility with the centered high-lift term

At fixed actual p and opposite tuple, the predicate \(b=(p,B)\ge Z\) depends on neither k nor the lift. Its completed uniform scalar \(1/p\) therefore has exactly the same zero when all s-lifts are allowed: in the full sum from 70735e15 the only possible Poisson term is \(W(0)=0\), with the original real shift unchanged. To pass to the centered **high** term \(|n|>A^{.311}\) for this same-d layout, subtract the already bounded **true** and **uniform** low-lift intersections separately. The low-lift proofs were absolute after their exact lift selection; the extra p-content predicate only restricts those counts, and the low uniform count still uses \(\sum w_p(p/S)/p=O(1)\). One does not assert a separate scalar cancellation on the truncated range.

This is not a common statement with the k-dependent small artificial conductor flag; that older optional flag has additional real shifts. Nor does (3) give the distinct \(d,d'\) result: the numerator is then \(g d' r'-g' d r\), and a divisor of it does not force \(h_0\mid r'-r\) by the argument here.

[Exact arithmetic checker](check-first-box-native-smooth-p-same-d-content.py).
