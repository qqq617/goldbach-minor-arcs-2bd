# Prime-column sixth comparison: exact and thin sample-determinant atoms

Keep the actual first-box sample and the prime-column sixth comparison [in the previous note](2026-12-17-first-box-prime-column-sixth.md). In this note only, use an **integer outer column** enlargement of a positive mixed matrix norm. The actual true-prime \(B_c=K_cK_c^*\) stays unchanged, on the original sample rows \(X=A g\overline d\bmod c\), \(d\) a true prime. Thus \(M=\sum_c\operatorname{Tr}(B_c^3)\) is the original true-column sixth norm. No widening is made inside an already signed distinct-three term.

The exact, thin, and nonunit signed pieces below of the mixed outer correlation are paid. The two narrow determinant pieces are:
\[
  W=0,\qquad
 0<|W|\le A^{.06595},\qquad W=a g_Xd_Y-b g_Yd_X .
 \tag{1}
\]
This is a separate alternative sufficient comparison, not a claim that (1) can be inserted in the original distinct-three trace or in any high-projected D8.

## 1. Positive integer outer mode only

For a common smooth cap \(\psi\) on the outer column, let \(k_p(X)=\sum_{a\ne0}\psi(a/H)e_c(aX\bar p)\). Choose a fixed smooth nonnegative function \(w\) supported on a fixed positive enlargement of \([1,2]\), at least one on the original prime-slot window. On the original scale \(p\asymp S\), define
\[
 L_c=\sum_{\substack{p\in\mathbb Z\\(p,c)=1}}w(p/S) k_p k_p^* .
 \tag{2}
\]
Extra prime omissions outside \((p,c)=1\) may be released only in this positive upper norm. Formula (2) is positive and dominates the original outer-column contribution for a common cap. More explicitly,
\(\operatorname{Tr}(B_c^3)=\|B_c K_c\|_F^2\).
If the original fixed caps depend on the prime \(p\), expand on the common digit variable \(a/H\) by smooth compact modes \(k_p^{(j)}\) with bounded prime factors \(b_{p,j}\), \(|b_{p,j}|\le D_j\), and rapidly decaying integrable common-mode envelope. The fixed caps and the smooth support in [517 §2] allow exactly this separation. Triangle in the original \(\ell^2(c,p,X)\) for \(B_c K_c\), followed by Cauchy in \(j\), gives
\[
 M\le \Big(\sum_jD_j\Big)\sum_j D_j\sum_c\operatorname{Tr}(B_c^2 L_{c,j}) .
 \tag{3}
\]
Here every \(L_{c,j}\) is (2) for the common cap of that mode; \(B_c\) has not been separated or changed. Equivalently one can prove the uniform mode bound and integrate the envelope, choosing the arbitrary preliminary powers much smaller than the final margin. Rapid tails from the two outer digit caps can be cut at \(O(A^\epsilon H)\) in the estimates below without changing any of the signed terms beyond arbitrary Schwartz error. No positivity of those terms follows from (2).

At each \(c\), with row \(X=(d,g)\), row \(Y=(d',g')\) and outer digits \(a,b\ne0\), the exact outer phase numerator agrees modulo \(c\) with
\[
 \Delta=aX-bY\equiv A W\,\overline{dd'}\pmod c,\qquad
 W=a g d'-b g'd .
 \tag{4}
\]
True \(d,d'\) are \(c\)-units. The conditions (1) define Hermitian signed restrictions on the outer matrix (2), by swapping the two rows and conjugating the two digit factors. They do not select physical sample support after any projection.

## 2. Exact diagonal and thin nonzero determinant

For \(W=0\), since \(d,d'\) are prime and \(0<|a g|,|b g'|\ll A^\epsilon HF<\min(d,d')\), necessarily \(d=d'\) and \(a g=b g'\). For each fixed \(d\) this is exactly common reduced short coordinate \(t=a g\). It can be written as a positive sum of rank-one vectors indexed by \(d,t\) in the outer correlation; equivalently use its absolute row and column sums. For a fixed row and \(a\), \(g'\) divides the same nonzero short \(a g\) and \(b\) is then fixed. Thus the row and column sums, including the number of outer integers \(p\), are \(\ll A^\epsilon S H\), and the corresponding operator norm is that small.

Next fix \(0<|W|\le T\) and a source row \((d,g)\), and its digit \(a\). The congruence \(ag\,d'\equiv W\bmod d\) pins one \(d'\) residue since \(d\nmid ag\). There are \(O(1)\) representatives \(d'\asymp N\), and each fixes the integer \(b g'=(a g d'-W)/d\). Only nonzero values are relevant, because \(b\ne0,g'>0\). There are divisor-many choices of \(g'\) and hence of \(b\). The sample row is fully determined by \((d',g')\) at the fixed \(c\). The same argument holds with rows exchanged. Taking \(1\le T<A^{.06595}+1\ll\min(u,r)\), a nonzero \(W\) here is a unit modulo \(c\), so is (4).

The smooth integer outer sum at fixed (4) is exactly
\[
 J_c(\Delta)=\sum_{(p,c)=1} w(p/S)e_c(\Delta\bar p)
             =\frac{S}{c}\sum_{h\in\mathbb Z}\widehat w(S h/c)S_c(h,\Delta).
\]
For unit \(\Delta\), CRT and prime Weil bounds give \( |S_c(h,\Delta)|\le4\sqrt c\), including nonunit \(h\) (at a local zero \(h\) and unit second argument the prime sum is \(-1\)). The \(h\)-weight has total \(O(c/S)\), so \(|J_c(\Delta)|\ll\sqrt c\). This is exactly where the outer integer widening in (2) is used; a smooth prime-weight incomplete inverse sum is not being completed. Summing the \(O(T)\) signed determinant choices merely gives absolute row/column sums \(\ll A^\epsilon\sqrt C\,H T\). Thus the two operators have norms
\[
     \|L_{W=0}\|_{\rm op}\ll A^\epsilon S H,\qquad
     \|L_{0<|W|\le T}\|_{\rm op}\ll A^\epsilon\sqrt C\,H T .
 \tag{5}
\]
The thin cut's sign has not been changed; (5) bounds its contribution, not its positive domination by a new spectral mask.

## 3. Exact absorption against the unchanged true norm

For any Hermitian signed outer term \(L'\) of maximum operator norm \(D\), absolute trace over the genuine levels is bounded by
\[
 \sum_c |\operatorname{Tr}(B_c^2 L'_c)|
    \le D\sum_c\operatorname{Tr}B_c^2
    \le D\left(\sum_c\operatorname{Tr} B_c\right)^{1/2} M^{1/2}.
\]
The published true-column diagonal proof gives \(\sum_c\operatorname{Tr}B_c\ll A^\epsilon C^2 H\). Young absorbs any specified small multiple of \(M\), paying relative to \(C^4\) the quantity \(A^\epsilon D^2 H/C^2\). For the two pieces in (5), these are \(H^3/N^2\) and \(T^2H^3/(NS)\). Their worst exact exponents at \(T=A^{.06595}\) are, respectively, \(-.121895\) and \(-.000130\). In (3) use the same \(\ell^1\) mode envelope and choose the preliminary tiny losses below the strict second margin. In particular a power bound on the **remaining signed level sum** in this same mixed comparison suffices (original \(M\) on the left), after paying (1). In estimating that remaining term, a true positive whole \(L_c\) cannot be replaced by a signed part inside an unlicensed monotone inequality. No estimate for the generic nonzero determinant or a conjunction with actual distinct-label masks is proved here.


## 4. The remaining nonunit numerator or Poisson axes

These are extra paid pieces *inside the same integer outer comparison*. No h-mask is applied until after both numerator components and the thin cut have been separated. Every retained outer \(p\) interval has the same genuine smooth weight \(w(p/S)\) from (2), with no arbitrary integer coefficients or moving support. The global size bound \(|W|\ll A^\epsilon H F N<c\) makes the two nonzero numerator cases below disjoint; \(c\mid W\) forces the exact zero already paid.

* **\(u\mid W,\ W\ne0\).** Since \(d=u-\ell g,\ d'=u-\ell'g'\), the congruence reduces to \(b\ell-a\ell'=0\bmod u\), using \(u\nmid g g'\). Fix a row and its two digits \(a,b\). The actual \(\ell'\)-window has span \(O(P)<u\), and \(a\) is a unit, so it selects at most one \(\ell'\); there are at most \(O(F)\) possible \(g'\), and \(d'\) is then fixed. Hence each row or column has at most \(O(A^\epsilon F H^2)\) digit-neighbor labels. In \(J_c(\Delta)\) the phase now uses only modulus \(r\), with a unit residue there. The full smooth \(r\)-unit integer sum is \(O(\sqrt S)\) by prime Poisson/Weil, since \(S/r\asymp1\); removing the \(O(1+S/u)\) multiples of \(u\) costs less. Thus the Schur operator bound is \(O(A^\epsilon\sqrt S\,F H^2)\), with Young relative \(F^2H^5/(N^2S)\), worst exponent \(-.061140\).
* **\(r\mid W,\ W\ne0\).** For fixed source, digits \(a,b\), and \(g'\), the congruence \(a g d'\equiv b g'd\bmod r\) pins \(d'\) in its actual short interval (\(d'\ll N<r\)). This gives the same row and column budget \(O(A^\epsilon F H^2)\). The outer phase uses only modulus \(u\), with unit residue. Smooth Poisson modulo \(u\) has zero Fourier coefficient \(S\widehat w(0)S_u(0,\Delta/r)/u\) with \(S_u(0,\Delta/r)=-1\). The nonzero coefficients have arbitrarily small tail because \(S/u\gg A^{.00984-o(1)}\); the omitted \(p\) multiples of \(r\) cost \(O(1)\). The resulting Schur bound \(O(A^\epsilon(S/N)F H^2)\) has Young ratio \(F^2H^5/N^4\), worst \(-.341055\).
* **Unit \(W\), then \(u\mid h\) in the actual outer Poisson.** On this remaining numerator set use the exact complete formula for \(J_c(\Delta)\). The \(u\)-local factor of \(S_c(h,\Delta)\) is \(-1\) and the \(r\)-factor is at most \(2\sqrt r\). In particular the genuine \(h=0\) value is the product \((-1)(-1)=1\); no nonexistent unit \(h\) is used. Since \(\sum_{k\in\mathbb Z}|\widehat w(S k/r)|=O(1)\), with prefactor \(S/c\) the restricted kernel is \(O(\sqrt S/N)\) for every digit pair. The unrestricted row-digit count is \(O(A^\epsilon N H^2)\), making Schur \(O(A^\epsilon\sqrt S H^2)\). Its Young ratio \(H^5/(N^2 S)\) has worst exponent \(-.116610\). Nonzero \(r\)-multiples \(h\) have arbitrary Schwartz decay, because \(S r/c=S/u\) has a fixed positive power; they may be paid separately, without counting the origin twice.

Thus a single sufficient signed remaining target in this mixed comparison uses both \(W\) and \(h\) units at \(c\), and the genuinely broad determinant \(|W|>A^{.06595}\). The nonunit \(h\) cuts are on the Poisson expansion of that particular remaining numerator component, not on an alternate mixed norm.

[Exact congruence and corner audit](check-first-box-prime-column-outer-thin-W.py).
