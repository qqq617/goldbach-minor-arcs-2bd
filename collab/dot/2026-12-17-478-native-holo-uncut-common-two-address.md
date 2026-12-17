# #478 common mixed ordinary row: two translated addresses and a strict near-address strip

This addendum applies to the same native \(\kappa=2\), unit physical b, formal \(d=E=1\), trivial terminal/no auxiliary, original Hecke-divisor-one common mixed chart as [the ordinary unit reduction](2026-12-17-478-native-holo-uncut-common-ordinary-unit.md). The \(b\) used below is the **second Hecke divisor**, as in that note. Keep the full unchanged compact real weights, the true actual distinct primes \(r,s,r',t\), all original f/c geometry and Hecke labels, and \(Z<A^{.002000}\). We use the remaining \((f\varkappa h_1h_2,L)=1\) and \(\varkappa\ne0\), \(L=rsr't\). No hard \(f_0\), character, or previously unrelated X-mask is used. This proves only the near-address strip in §3; the generic new ordinary signed estimate is open.

## 1. Exact two-address chart

Put \(w=tf\), \(\Delta=(|h_2|,|\varkappa|)\). Then \(\Delta\mid A_b\) and the exact integer equation is
\[
 h_2 h_1-\varkappa w=A_b,\qquad A_b=A/(\delta b).
\]
Write \(a=h_2/\Delta\), \(c=\varkappa/\Delta\), and choose the unique base \((w_0,h_{10})\) with \(0\le w_0<|a|\) and \(a h_{10}-c w_0=A_b/\Delta\); this uses \((a,c)=1\) and includes \(a<0\). Put
\[
 W(k)=w_0+a k,\qquad J(k)=h_{10}+c k,\qquad
 V_u(k)=\delta u J(k)+bW(k).
\]
The left address \(i\) satisfies \(W(i)=w,\ J(i)=h_1\); the right address is \(j=i+\varepsilon\Delta g\), for the actual smooth positive g and true sign \(\varepsilon=\pm1\). Then the **same two forms** give
\[
 \begin{array}{c|cc}
 &i&j\\\hline
 \text{neutral prime}&t\mid W(i)&r'\mid W(j)\\
 \text{left digit prime}&s\mid V_v(i)&r\mid V_v(j).
 \end{array}
\]
Indeed \(g h_2+\varepsilon tf=\varepsilon W(j)\) and the original r carrier is exactly \(\varepsilon V_v(j)\). Also \(J(i)W(j)-J(j)W(i)=\varepsilon gA_b\). The relation \(t|W(i)\), with the positive true quotient f and its original dyad/weights, is not a new independent choice or a smoothing of the divisors of \(W(i)\).

## 2. Exact centered residue factors and the auxiliary zero mode

For a true p-prime \(P\in\{r,s\}\) define, for the specified address \(k\),
\[
 \mathfrak c_P(u,k)=
  1_{P\nmid J(k)W(k)}
     \big(1_{P\mid V_u(k)}-1/P\big).
\]
These are precisely the two local digit arms summed at this prime; the \(-1/P\) is the literal original unit-digit Poisson IE weight, not a change to averaging over \(P-1\) points. To check, \(P\) cannot divide both \(J(k)\) and \(W(k)\) since \(h_2J(k)-\varkappa W(k)=A_b\) and \(P\nmid A_b\). A unit \(v_P\) solving \(V_{v_P}(k)=0(P)\) exists uniquely exactly when both are units. Then the retained arm requires \(v_P=u(P)\) and its original \(\widehat F(-Hu/p)\); the omitted arm has the same Fourier factor and weight \(-1/P\), with no extra residue multiplicity. This holds for any integer u, including an auxiliary zero.

For completeness, the **common z unit** and original two congruences also match, not just the displayed necessary divisibilities. On \(r'|W(j)\), the original h₂ congruence gives one \(z=(h_2+\varepsilon tf\bar g)/r'\pmod C\), \(C=rtf\). The division is in its exact integer coset; the inverse has modulus \(rr'\). At primes of \(tf\), this residue is unit exactly when \((h_2,tf)=1\). At r, it is unit exactly when \(r\nmid W(j)\), already forced by existence of the unit digit solution. Here \((f,L)=1\) and the geometric \((f,sr')=1\). With this unit z, the h₁ congruence modulo C follows by multiplying by \(r'z\) and using \(h_1h_2-\varkappa tf=A_b\); the remaining divisibility is precisely \(r\mid V_v(j)\). Modulo s, it is exactly \(s\mid V_v(i)\); \((C,s)=1\). Thus the genuine signed arithmetic factor is
\[
  1_{r'|W(j)}\,1_{(h_2,W(i))=1}\,
       \mathfrak c_s(u,i)\mathfrak c_r(u,j),
\]
still with the original four distinct prime labels, geometrical conditions, h-unit masks, actual \(W(i)/t\), and real weights. In particular this formula does **not** make the two prime-divisor arrays smooth or independent.

A check on the lower arms: with both digit primes omitted, and all exterior selections independent of u, the entire Fourier-mode sum is exactly zero. At fixed other labels its only u dependence is \(\widehat F(-Hu/p)\), \(p=rs\), so Poisson gives
\(\sum_u\widehat F(-Hu/p)=(p/H)\sum_{m}F(mp/H)=0\);
the original compact signed digit support avoids 0 and \(H\ll p\). This is equivalently the no-digit-multiple-of-p case before Poisson. The identity is exact with the original untruncated u sum, or with negligible Schwartz correction after a legitimate cutoff. It is **not** asserted for an added mask depending on u, such as first deleting \(V_u(j)=0\).

## 3. Actual strict near-origin right-address strip

Retain the native subfamily
\[
     |W(j)|=|tf+\varepsilon g h_2|\le tf\,A^{-.005000}.
\]
The carrier \(W(j)\) never vanishes: otherwise \(t\mid g h_2\), with both factors t-units. Fix t,f and signed nonzero \(\varkappa\) first on the genuine ordinary envelope; the nonzero shifted product \(A_b+tf\varkappa=h_1h_2\) supplies both h labels at divisor cost as in the parent proof, before g is read. Since \(g\asymp G\), a nonempty strip forces \(|h_2|\asymp tf/G\). Its g lie in an interval of length \(O(GA^{-.005000})\) about the actual real point \(-\varepsilon tf/h_2\), even if the centre is outside the smooth g interval. With the true \(O_*(1/G)\) g weight their mass is \(O_*(A^{-.005000}+G^{-1})\). This also shows \(|j|\ll 1+\Delta G A^{-.005000}\) in the base used above.

Only afterward read \(r'\) from the nonzero \(W(j)\), then read/free-reimburse s and r using precisely the actual ordinary proof's two digit arms and same u envelope. Retained-r integer zero \(V_u(j)=0\) is independently paid there by its unchanged nonzero hyperbola factorization; retained s has no integer zero. In the ordinary nonzero baseline the new absolute relative estimate is
\[
  \ll_* \frac{A_b}{A}\max(1,Z)^{1/2}
                       \big(A^{-.005000}+G^{-1}\big).
\]
Indeed no interval restriction is asserted after recovering r/r′ or changing real weights. The known true \(G\ge A^{.027191+o(1)}\), \(Z<A^{.002000}\) and \(A_b\le A\) leave a strict .004000 power before arbitrarily small fixed losses. The independently paid carrier-zero envelope remains more than sufficient. The strip can be separated from the same Poisson signed expression, including all original omitted arms, because this estimate is on its actual absolute majorant. The complementary translated covariance with general \(W(j)\) is unestimated.

[Exact translated CRT/arm checker](check_478_uncut_common_two_address.py).
