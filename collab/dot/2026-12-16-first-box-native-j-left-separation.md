# First box native J: separated physical right coordinates in the true left table

This is an additional **left-sample support cut** in the same original centered b-lift pairing as [the true left Fourier fourth](2026-12-16-first-box-native-j-true-left-fourth.md), §§1–2. It is not a bound for the remaining signed form or for a Schatten norm of the right table. It does not use any masks from the completed-\(\ell\) Gram.

## 1. Actual circular collisions

Keep the fixed native modes and all their original true left labels
\[
 u,d\asymp N,\quad r\asymp V_b,\quad \ell\asymp P_\ell,\quad
 u-d=\ell g,\quad 1\le g\ll F=N/P_\ell.
\]
The four letters \(u,d,\ell,r\) are true primes, \(c=ur\asymp C_0=NV_b\), and \(x=Ag\bar d\bmod c\) is a unit. The fixed logarithmic factors and divisor profiles in the previous comparison are unchanged. The argument allows arbitrary bounded weights on the actual left tuple support; any harmless \(A^\varepsilon\) envelope is absorbed in \(\ll_*\). Define
\[
 L=\lfloor A^{.0315}\rfloor,\qquad x_r=Ag\bar d \bmod r .
\]
At fixed \((u,r)\) a tuple is called bad if another distinct tuple in the same true support has circular \(r\)-distance from its \(x_r\) at most \(L\). The two tuples have the same \(u,r\), but need not have the same \(\ell,d,g\). Every marked pair admits a unique signed representative \(j\in[-L,L]\) of \(x_r-x'_r\), since \(2L<r\). Hence
\[
       r\mid M_j=A(gd'-g'd)-jdd'.                                      \tag{1}
\]
This includes \(j=0\), and never assumes that the two least nonnegative residues can be subtracted without wraparound.

For distinct left tuples at fixed \(u\), the reduced positive fractions \(g/d\), \(g'/d'\) cannot be equal: \(d,d'>g,g'\) are primes in the native scale, so equality gives \(g=g'\), \(d=d'\), and then \(\ell=(u-d)/g=\ell'\). Therefore
\[
        |A(gd'-g'd)|/(dd')\ge A/(C N^2)>L,
\]
with a fixed exponent gap; (1) has \(M_j\ne0\), independently of the sign of \(j\) and of any congruence with \(A\). At fixed \(u\) there are \(O_*(P_\ell F)=O_*(N)\) possible \((\ell,g,d)\) before any \(r\)-dependent restrictions. Fix \(u\), an ordered pair of such triples and the signed \(j\). By (1) only divisor-many \(r\)'s are possible; \(M_j\) has polynomial height in \(A\). The total bad tuple count is thus \(O_*(N^3(1+L))\), because each bad tuple has an ordered witness. This count does not assume uniform residue distribution for any prime label.

Each fixed \(c=ur\) admits only one ordered factorization in the disjoint true \(u,r\) scales. The whole CRT sample \(x\) at fixed \(c\) is injective: congruence implies \(c\mid gd'-g'd\), whose magnitude is \(O(FN)\ll c\); rational equality forces all three labels as above. If any of the fixed original label profiles are summed by divisor multiplicity exactly as in the previous comparison, that costs \(A^{o(1)}\), not an extra power of the sample count. Let \(E_{\rm bad}\) denote the additive Fourier vector of these actual bad tuples. Parseval therefore gives
\[
 \sum_{c,t\bmod c}|E_{{\rm bad},c}(t)|^2
       \ll_* C_0 N^3(1+L)
       = C_0^2 N\,\frac{N(1+L)}{V_b}.                                 \tag{2}
\]

## 2. One signed comparison and the high-left gate

Both \(E_{\rm bad}\) and \(E_{\rm sep}=E-E_{\rm bad}\) have zero sums separately in each complete additive coordinate, since each true \(x\) is a unit. Thus they use **the same** right table \(\mathcal B=P_uP_r\mathcal A\) of the prior proof, whose full norm is \(\sum_c\|\mathcal B_c\|_2^2\ll_* C_0 R V^2 H^2\). Nothing is changed in the preceding removal of raw zero and shared true long labels or the two packed parts of that norm. By (2) and Cauchy, the signed \(E_{\rm bad}\)--\(\mathcal B\) pairing (including the original factor \(B\)) is bounded, relative to \(C_0 N R B V^2\), by
\[
       \ll_* H \sqrt{\frac R{B S}}\sqrt{\frac{N(1+L)}{V_b}}.            \tag{3}
\]
The same bound holds when both sides of this Cauchy use **any one common subset** of \((c,t)\); no positivity of the opened term is used.

For the exact exponent write \(n=\log_A N,\ r_0=\log_A V_b,\ b=\log_A B,\ a=b-\log_A R,\ q=\log_A(P_\ell S)\), with \(\log_A S=r_0+b,\ \log_A H=n+r_0+b+q-1\). The exponent in (3), after replacing \(1+L\asymp L\), simplifies to
\[
       \frac32 n+q-1+\frac{b-a+.0315}{2}
\]
and is at most \(-.000425\) at the same 64 rational corners as the prior note. In particular the losses can be fixed smaller than the margin. The simpler independent product of the old worst baseline and the deletion factor gives \(-.0002775\), also negative.

There are two consistent ways to combine with the old high-left cut. First, retain the original exact gate \(|E|\le\sqrt N A^{.0042}\) after its old high complement was paid. On that gate replace \(E\) by \(E_{\rm sep}\) using (3) on the same set. The gate in the unresolved sum is still a function of **the old \(E\)**. Alternatively, use (3) on the full centered pairing before an amplitude cut. The fourth-moment proof in the preceding note allows any true-tuple restriction independent of \(t\), so it applies to \(E_{\rm sep}\) itself. Apply its high complement to the literal \(|E_{\rm sep}|\) gate and keep the actual low part of that table. Neither option uses monotonicity of the signed pairing.

## 3. What the support condition gives

At each \((u,r)\) the surviving \(x_r\)'s, taken across all rows \(x_u\), are pairwise circularly separated by more than \(L\). The physical supported matrix has row \(x_u=-A/\ell\bmod u\) and column \(x_r\); every column is supported in at most one row. Thus its rows are orthogonal, and its nonzero singular values are their \(\ell^2\) norms. In particular the rank is at most the number of actual \(\ell\)'s and this statement is for the **uncut** Fourier matrix of the cleaned support, not an entrywise high/low restriction of that matrix.

There is also a one-coordinate restriction estimate useful if a later right calculation supplies a genuine family of short frequency intervals. Use character coordinates \(t=r\lambda+u\gamma\bmod ur\) so \(e_c(t x)=e_u(\lambda x_u)e_r(\gamma x_r)\). Circular separation refers to these \(\gamma\) frequencies, not an arbitrary dilate of their ordered representatives. At fixed \((u,r,\lambda)\) and any \(M\)-term interval \(I\) in \(\gamma\bmod r\),
\[
 \sum_{\gamma\in I}|E_{{\rm sep},ur}(r\lambda+u\gamma)|^2
      \ll \left(M+\frac{r}{L}\log(2r)\right)
                               \sum_{\text{surviving tuples}} |w|^2.  \tag{4}
\]
The diagonal Dirichlet kernel is \(M\), and an off-diagonal kernel is at most \(O(\min(M,r/\|x_r-x'_r\|_r))\), where \(\|\cdot\|_r\) is the least circular distance. At either sign there are \(O(1)\) surviving points in each interval of distances \([jL,(j+1)L)\). Thus the row sums of absolute kernel values give (4), by \(2|a_i a_j|\le |a_i|^2+|a_j|^2\); interval translations only change phases. Nothing here changes the original right table or asserts that it is supported on such intervals. The genuine unequal signed term remains open.

[Exact finite circular/CRT support and correlated exponent audit](check_first_box_native_j_left_separation.py).