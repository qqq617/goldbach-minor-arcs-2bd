# Native J common-digit map: remove the small real reciprocity phase

Scope: this is the independent common long-digit operator of the shared-level manuscript (published \(\texttt{b7dbf9e0}\)), not the later ordinary \(y\)-mask comparison. This replacement is valid in the entire actual positive \(p\)-nonprincipal norm at the canonical lift. It does not give cancellation in the remaining pure operator.

Use \(c=ur\asymp C_0=NV,\ b=jp\asymp B,\ S=BV,\ v=e s,\ x_0=A g\bar d_0\bmod c\), and the actual common smooth right input \(z_{s,a}\) with \(s\asymp V,\ |a|\lesssim H\). The same \(b/B\) row normalization and same \(p\)-unit nonprincipal projection are used throughout. Write \(W=\|M z\|^2\), \(\mathcal D=C_0NS^2\). For \(y=x_0/e\bmod c\) and \(\alpha=[y\bar b]_c\), additive reciprocity gives
\[
 e_c(a\alpha\bar s)=e_s(-a\alpha\bar c)\,e((a/s)(\alpha/c)).
\]
Let \(M_0\) be the exact same analysis map with just the local factor \(e_s(-a\alpha\bar c)\) on each short-\(e\) summand. Representatives are canonical, so \(|\alpha/c|\le1\), \(|a/s|\lesssim H/V\); all subsequent masks in this note refer to this same canonical address, not to a different rational lift.

## 1. A fixed-\(b\) bound for the pure long squares

First Cauchy on the actual short \(e\) summands, with cost \(O_*(B)\), and use orthogonal contraction to replace the projected tail/character squares by the full \(\gamma\bmod b\) squares of the long rows, still in the same reference lift. Multiplication of \(\gamma\) by a true \(e\)-unit simply permutes this full set; it also permutes \(t\bmod j\) before the contraction. At fixed \(c\) the samples \(y=x_0/e\) have the true union count \(O_*(N B)\) and \(O_*(1)\) multiplicity. Indeed \(g e' d_0'\equiv g'e d_0\bmod c\) gives integer equality by \(FBN\ll c\), either left denominator prime is larger than every \(e,g\), so \(d_0=d_0'\), and then \(g=g'\) by the unique large \(\ell\) at fixed \(u,d_0,\delta\), hence \(e=e'\). We only need the weaker divisor-multiplicity form. For estimating the nonnegative long squares we can use the union over all actual \(b\) and \(e\) and retain \((s,c b)=1\), with no enlargement of a signed sum.

At fixed \(b\), two long labels \(s,s'\) and digits \(a,a'\) in a full \(\gamma\)-square require
\[
 \Delta=a s'-a's=b k.
\]
For \(s\ne s'\), put \(Q=ss'\). The pure phase is
\[
 e_Q(-b k\alpha\bar c)
   =e_c(k y\bar Q)\,e(-b k\alpha/(cQ)).                         \tag{A}
\]
The same formula applies for \(s=s'\) after replacing \(Q\) by \(s\) and \(k\) by \((a-a')/b\). In the first case \((k,Q)=1\) if the digits are nonzero and \(\ll H<s,s'\); the zero-difference case is then impossible. For \(s=s',k\ne0\), \((k,s)=1\) also. For fixed \(b\) and given \(Q,k\) in the first case, the two prime labels have only two orderings and CRT recovers the two short digits by residues modulo the two long primes. Thus the fixed-\(b\) nonzero-template coefficient norms satisfy
\[
 \|\beta_{\mathrm{dist}}\|_2^2\lesssim V^2 H^2/B,\qquad
 \|\beta_{\mathrm{same}}\|_2^2\lesssim V H^3/B .
\]
The first count is \(O(H^2/B)\) digit pairs per ordered \((s,s')\) since \(H\gg B\) and one digit is one \(b\)-class. The second uses \(O(H)\) representations for each \(s,k\), with \(O(H/B)\) available \(k\). The projected original input has \(a\ne0\): in using full \(\gamma\) as a contraction bound keep its zero coefficient at \(a=0\); the extra projection has not added any digits.

In (A) Taylor-expand the smooth arch factor \(e(-b k\alpha/(cQ))\) at fixed \(b\). Each term is a sample multiplier \((\alpha/c)^m\) of modulus at most one times a column multiplier \((b k V/(H Q))^m\) bounded by \(O(1)^m\), with coefficient \(O(1)^m(H/V)^m/m!\). This is why we do not pool \(b\) before applying [#578 §1](../codex/578-rational-differences-in-primitive-characters.md): \(\alpha=[y\bar b]_c\) still depends on \(b\). Rational support \(Q\lesssim V^2,\ |k|/Q\lesssim H/(B V)\) gives shape \(V^3H/B<C_0^2 A^{-.09708+o(1)}\); same-long shape is smaller. Sample Cauchy and #578's pre-character additive bound therefore give \(O_*(C_0\sqrt{C_0N}\,V H)\) for the fixed-\(b\) nonzero part. The zero part is at most \(O_*(C_0 N B V H)\). The \(b/B\) multiplier is bounded. Summing at most \(O(B)\) possible \(b\)'s, and including the initial \(O_*(B)\) Cauchy cost, proves
\[
  \|M_0 z\|^2/\mathcal D
      \ll_* BH/V+H/\sqrt V.                                    \tag{B}
\]
This is a deliberately weaker estimate than the native J full bound: the distinct fixed-\(b\) energy argument did not exploit pooling \(b\).

## 2. Power-paid replacement in the actual positive norm

For the difference \(M-M_0\), Taylor-expand \(e((a/s)(\alpha/c))-1\) on each short-\(e\) summand. At the \(m\)-th term, \(m\ge1\), the multiplier \((\alpha/c)^m\) is independent of \(s,a\) at the fixed row and \(e\), and may be discarded after the very same positive e-Cauchy. The new *common* long input \(z_{s,a}(aV/(Hs))^m\) satisfies the same (B) estimate with an \(O(1)^{2m}\) cost. Use Minkowski on the projected positive norm and sum the factorial series. This yields
\[
 \|(M-M_0)z\|^2/\mathcal D
       \ll_* (H/V)^2(BH/V+H/\sqrt V).
\]
Use (B) again and the identity between the two squared norms. In the exact parameter frame of \(\texttt{b7dbf9e0}\), the maxima of \(BH/V\), \(H/\sqrt V\), \(H^3/V^{5/2}\), and \(H^2/V^{3/2}\) have exponents \(-.05245,+.0351425,-.1947575,-.0798075\). The corresponding diagonal error is smaller. Thus
\[
 |\|Mz\|^2-\|M_0 z\|^2|/\mathcal D\ll_* A^{-.0798075}.
\]
In particular the independently proved full native J estimate \(\|M z\|^2/\mathcal D\ll_* A^{.0178025}\) carries to the *same full* \(M_0\) norm on the actual common input. No arbitrary restricted signed piece uses this comparison. Only now can a mask on individual pure local addresses be imposed by defining a new positive subspace map.

A finite exact arithmetic and exponent checker is shared with the low-rational-address note. It audits reciprocity and exact parameter arithmetic, not the proof of #578 or the frozen statement.


[Exact common checker](check_first_box_native_j_common_digit_pure_address.py).
