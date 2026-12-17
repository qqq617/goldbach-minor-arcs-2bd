# First-box 56: original digit gcd with a row integer

This extends [the actual marked-prime quotient](2026-12-17-first-box-marked-prime-digit.md) in the very same original first-square nonzero \(m\)-Poisson term. A divisor used to shorten the digit need not divide \(\ell\); it is enough that it come from a bounded-size integer on the true row. In particular all native \((k,A(u-d))\ge A^{.0079}\) are paid. The genuinely large unit digit contribution is not bounded here.

## 1. Exact selection on the original row

Use [517 §2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) after its original mean and mixed compensations, equivalently equation (1) of [the exact pre-absolute comparison](2026-12-17-first-box-pre-abs-double-centered-determinant.md). The original scales are \(MN\asymp_{\log} A,\ P,\ S,\ C=NS,\ F=N/P,\ H\asymp_{\log}P S^2/M\). The true primes \(u,d\asymp N\) and \(p,r\asymp S\) do not divide \(A\), \(u>d\), \(p\ne r\), and \(u-d=g\ell\), \(1\le g\ll F\), \(\ell\asymp P\). Keep all original row gates, including the refined real \(\ell\) support when it is used. The other orientation exchanges copies.

Let \(Q=Q(u,d,g,r)\) be any nonzero integer with \(|Q|\le A^K\) for a fixed \(K\), independent of the active \(p\) and original digit \(k\). One may use a row threshold \(Y_{\rm row}\ge Y\ge1\), likewise independent of \(p,k\). At each true row the exact integer identity is
\[
  1_{(k,|Q|)\ge Y_{\rm row}}
    =\sum_{\substack{b\mid |Q|\\b\mid k}} c_{\rm row}(b),\qquad
  c_{\rm row}(b)=\sum_{\substack{a\mid b\\a\ge Y_{\rm row}}}\mu(b/a).
 \tag{1}
\]
Indeed on summing in the opposite order, the inner sum over divisors of \((k,|Q|)/a\) vanishes except when \(a=(k,|Q|)\). The coefficient is supported on \(b\ge Y_{\rm row}\), with \(\sum_{b\mid |Q|}|c_{\rm row}(b)|\le\tau(|Q|)^2\). It stays as an actual outer row coefficient. In particular we do not expand a mask in a new Gram or replace the original signed coefficient by a positive divisor density.

For the signed normalized contribution \(\mathcal R_Q\), and also for the sum of absolute values of the specified inner \(p,k\) sums on each original row, take first a row sign independent of \(p,k\). Then apply (1) and split \(b\asymp B\) on dyadic ranges. The signs and the coefficients \(c_{\rm row}(b)\) are all independent of the new digit \(j\) and of \(p\).

## 2. Exact quotient for a non-divisor of \(\ell\)

On a summand of (1), put \(k=bj\ne0\) and \(g'=gb\). The exact normalized source before its original weights and mode separation is still
\[
 \frac{M w(\ell/P)}{\ell p r}
 \widehat\psi\!\left(\frac{b j M}{\ell p r}\right)
 e\!\left(\frac{A b j}{u\ell p r}\right)\,
 e_{ur}(A g'j\,\overline{dp}).
 \tag{2}
\]
In particular there is **no** assertion that \(\ell/b\) is integral, and no use of an inverse of \(b\) at any modulus. Extract exactly the original scale \(M/(P S^2)\). After conditioning on one shell \(b\asymp B\), the digit scale is \(H_B\asymp \max(1,H/B)\) up to freely small power and fixed log envelopes. The only change to the common real modes of 517 is the smooth positive coordinate \(b/B\); the \(\ell/P\) scale is the original one. On the effective cap the arch depends on \(b/B,\ell/P,u/N,p/S,r/S,j/H_B\) with the same allowance for sufficiently many derivatives. Separate these simultaneously with their common smooth cutoffs. All nonsmooth predicates on \(Q,b,\ell,g,u,d,r\) remain in the outer row coefficient, not in the table.

For clarity at \(B\) near or larger than \(H\), choose a smooth tail cutoff in original \(k\) supported on \(|k|\le O(H A^{\epsilon_0})\), with negligible discarded contribution by the original rapid \(m\)-tail and the divisor envelope in (1). This does not restore \(k=0\). If the \(b\)-shell has any terms then \(b\le O(H A^{\epsilon_0})\), since \(j\) is a nonzero integer. One can use the compact scale \(\max(1,H A^{\epsilon_0}/B)\) and retain \(j=0\) excluded, with small derivative losses by fixing \(\epsilon_0\) after the available margin. The finite endpoints \(j=\pm1,\pm2,\dots\) in the smallest scale are completely legitimate in 515. Thus the \(1\) floor in \(H_B\), not a digit of fractional length, is used. Large empty shells contribute zero.

Optional exact intersection with a literal original integer window \(|k|\le K_0\), or its complement, is also allowed here. Use the finite logarithmic Fourier separation of [the pooled short original-digit note](2026-12-17-first-box-pooled-original-digit.md), §2, on \(b|j|\le K_0\). Its modes factor into \(b\) and \(j\) independently of \(p\) and the row, so they introduce only log loss. This permits using the present cut concurrently with the original low-\(|k|\) cut by bounded inclusion–exclusion within the same displayed variance.

## 3. Counted row multiplicity before Hölder

For fixed \(B\), the true original rows \((u,d,g,r)\) have cardinality at most \(A^\epsilon N^2S\): \(g\mid u-d\ne0\) and \(\ell=(u-d)/g\) are determined up to divisors at fixed \(u,d\). Each original row carries at most \(\tau(|Q|)\) actual \(b\)-labels in (1). Therefore the number of original row-label records remains \(\ll A^\epsilon N^2S\). This step uses \(b\mid Q\) for the **forward** count, and does not assume \(b\mid\ell\), \(b\mid g\), or any independence of \(Q\) and the row.

Send an original record to
\[
            c=ur,\qquad x\equiv A g'\bar d\bmod c,\quad 0<x<c.
\]
All inverses are original units. For nonempty shells, \(g'\ll F H A^{\epsilon_0}\) and \(f+h=2z+2\sigma-1\le .180470\), where \(z=\log_A N,\ \sigma=\log_A S\). Hence \(0<g'\ll u,d,r\), making \(x\ne0\) and \(g'/d\) primitive. At \(c,x\) recover \(r,u\) at divisor cost; congruence of two fractions forces \(c\mid g'_1d_2-g'_2d_1\), a number of size \(O(NFH A^{\epsilon_0})<c\). The two reduced integer fractions coincide. Thus the lift yields unique \(g',d\) after \(u,r\) are specified. For this **inverse** count \(b\mid g'\) is automatic because \(g'=gb\), and each such divisor recovers the original \(g,\ell,Q\). There are only divisor-level many original records over \((c,x)\). The constraint \(p\nmid c\) in the table is the original \(p\ne r\), since \(p>u\).

Now apply [516 equation (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/516-simultaneous-multiples-in-the-fourth-moment.md) with full right size \(S\), level \(C=NS\), and digit \(H_B\), as in 517 §§3–4 and the marked-prime note. The \(1\le H_B<S^{1-\epsilon_1}\), \(SH_B<C<S^3\) inequalities follow from the original scales since \(H_B\le H A^{o(1)}\); their gaps are fixed. At one shell Hölder gives
\[
 \left(\frac{\mathcal R_{Q,B}}{C^2}\right)^4
   \ll_\epsilon A^\epsilon\left(\frac{H_B^2}{S}+\frac{H_B^2}{N}\right).
 \tag{3}
\]
The normalization on the true original variance is \(M C^2/(P S^2)=MN^2/P\). We do not reapply any upstream first-square theorem with a fictitious integral common modulus \(\ell/b\).

## 4. A simultaneous original gate and its actual margin

In the [enclosing first-box corners](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/534-the-unique-short-direction-in-the-first-box.md),
\[
 2h-z\le .015420,\qquad 2h-\sigma\le .005285,\qquad
 f+h-\sigma\le -.119715.
\]
With \(Y=A^{.0079}\), every retained \(B\) in (3) is at least a fixed multiple of \(Y\). The positive-\(H/B\) fourth-exponent maxima are \(-.000380\) and \(-.010515\); the \(H_B=1\) floor gives much stronger negative powers. After the fourth root the worst **linear** cost is \(A^{-.000095+\epsilon}\), with all loss parameters chosen after that fixed margin. Summing the dyadic shells and the convergent smooth mode envelopes preserves it.

Taking \(Q=A(u-d)\) therefore deletes all \((k,A(u-d))\ge A^{.0079}\) in the native signed comparison (or in its original selected absolute-row version). This includes the genuine marked \(P_0\mid k\) case since \(P_0\mid\ell\mid u-d\), as well as a composite large gcd formed jointly among \(A,g,\ell\), without separate overlap assumptions. The stronger marked-prime margin remains in its own note. The equality of normalization does not imply a bound for a later Cauchy or D8 mask. In particular the remaining large-\(|k|\) digits with small gcd can still contain the genuinely signed bulk.

[Finite Möbius, dual fibre and rational corner audit](check-first-box-original-row-gcd-digit.py).
