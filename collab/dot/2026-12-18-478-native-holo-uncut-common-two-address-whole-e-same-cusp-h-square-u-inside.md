# #478 clean bounded-X h-square: geometric modulus inside Cauchy

This is an alternative sufficient square for the same clean natural transported holomorphic transition in [shared-r, s, t1 centered square](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-h-square-t2-inside.md). Keep its true lower/upper natural scales, original restorations, literal subtraction of the original \(h=0\) term before Cauchy, \((u,L)=1\) and original smooth geometric \(u\)-dyad. No subsequent \(n',\Theta\) selector is transported through these completions. We change the positive comparison, not the original linear projection.

Let \(S=A^\sigma\), \(G=A^g\), \(C=rs\), \(U=J_0/G\asymp \sqrt{A/(SG)}\); the actual dyad is \(u\asymp U_0=U/X\), \(0<X\le 1\) or a fixed bounded transition enlargement. The genuine primes \(r,s,t_1,t_2\asymp S\) are distinct within each copy. Frequencies and scalar conventions are exactly those of the parent h-only square. We bound the entire relative zero-carrier parts, and the large shared divisor \((u_1,u_2)\ge A^{.150000}\), in the new exact square. This includes all \(u_1=u_2\) without a \(\lambda\) restriction. True distinct small-gcd with all relative carriers nonzero is not estimated.

## 1. Changing the order of the actual comparison

At fixed \(r,s,t_1\) put **both** the original geometric \(U^{-1}\sum_u\) on its smooth dyad and the true \(t_2\) average inside \(h\)-Cauchy. This is legitimate before any h-square: the outer coefficient really is \(\widehat{\mathcal W}(hS/C)\), independent of geometric \(u\) and \(t_2\); after the exact \(\ell\mapsto\Theta\) integration each actual source Fourier weight \(W_{u,t_2}(H_0,k,J)\) is independent of \(h\). The outer geometric prime weights need only be bounded; tuple-dependent factors stay inside the exact terms. The comparison can take Cauchy over the normalized outer \(r,s,t_1\) average after Cauchy in \(h\). There is no claim of an estimate for arbitrary restrictions of the linear expression.

The linear source multiplier for each \(u\) is \(S/(G^2u)\), hence the new pair has
\[
 \frac{1}{U^2}\frac{S^2}{G^4u_1u_2}.
\]
The h-Cauchy costs \(O_*(S)\) and supplies \(\psi_0(hS/C)\) for the second factor, excluding \(h=0\), exactly as in the parent. Here \(O_*\) allows arbitrarily small fixed power losses from the common smooth modes and tails. The entire j-Poisson cost is \(C/S\asymp S\). The product of original bounded prime scales contributes \(S^{-5}\): shared \(r,s,t_1\), independent \(t_2^{(1)},t_2^{(2)}\). It is legitimate under a fixed u-dyad to use the uniform bound \(|W_{u_a,t_2^{(a)}}|\ll_*\min(1,X)\) including the exact two original Fourier kernels. The resulting absolute accounting factor on any genuine sector of the centered j expansion is
\[
  O_*\left(\frac{\min(1,X)^2}{S G^4 U_0^2 U^2}\right).
  \tag{1}
\]
In particular \(1/U^2\) stays in the two-copy comparison; the count of u-pairs is not in (1).

Let
\[
 H_i^{(a)}=H_0^{(a)}+i u_a k_a,\quad
 N_i^{(a)}=\frac{H_i^{(a)}J_a-A}{u_a},\quad
 b_a=\frac{J_a-A\bar y_a}{u_a}\pmod C .
\]
The four actual local source conditions are \(t_1\mid N_0^{(a)},\ t_2^{(a)}\mid N_1^{(a)}\), with \(H_i^{(a)}\) units at each incident true prime, \(H_i^{(a)}\bmod u_a\) a unit, and both J's units at both their neutral primes. Moreover \(N_i^{(a)}\ne0\) on this actual source: if one vanished, the other would equal \(\pm k_aJ_a\), impossible at its true neutral prime since \(k_a\ne0\) with \(|k_a|\ll_*G\ll S\). Thus each true \(t_2^{(a)}\) may be read back from its own nonzero carrier at divisor cost, with its original coefficient. After choosing \(u_a,H_0^{(a)},k_a,t_1\), each \(J_a\) is in a unique class modulo \(u_a t_1\) because the moduli are coprime and the source \(H_0^{(a)}\) is a unit at both. The actual \(|J_a|\ll_* S U_0\) gives \(O_*(1)\) choices.

Poisson in \(h\) in the square, with the literal \(-\psi_0(0)\) term, works without \(u_1=u_2\). For \(i=0,1\) put
\[
\begin{split}
 \Delta&=u_2J_1-u_1J_2+j u_1u_2,\\
 M_i&=H_i^{(2)}N_i^{(1)}-H_i^{(1)}N_i^{(2)}
                   +j H_i^{(1)}H_i^{(2)}\\
 &=\frac{\Delta H_i^{(1)}H_i^{(2)}
                  -A(u_2H_i^{(2)}-u_1H_i^{(1)})}{u_1u_2}.
\end{split}
\tag{2}
\]
At \(p=r\) for \(i=0\), and at \(p=s\) for \(i=1\), the original source gives \(b_a\equiv N_i^{(a)}\overline{H_i^{(a)}}\pmod p\): first use \(\bar y_a\equiv\overline{H_i^{(a)}}\) and divide by the \(p\)-unit \(u_a\). Consequently \(j\equiv-(b_1-b_2)\pmod C\) is exactly \(r\mid M_0,\ s\mid M_1\), with no assertion that the two original CRT moduli \(B_a\) coincide.

For every pair the r progression has one root \(j_r\bmod r\), since the slope of \(M_0\) is an r-unit. Exactly as before, on it
\[
\frac CS\sum_{j\equiv j_r\ (r)}\hat\psi_0(j/S)=s\psi_0(0).
\]
The support \(|hS/C|\le 2\eta'<1/C_*\) kills every nonzero \(h\) divisible by \(s\); \(\psi_0\) and that support depend on neither geometric modulus. The exact two-copy signed kernel is therefore
\[
 \frac CS\sum_{j:r\mid M_0}\hat\psi_0(j/S)\left(1_{s\mid M_1}-\frac1s\right).
 \tag{3}
\]
An arithmetic selector in (3) is made only in this already centered expansion. Both actual \(t_2\) source coefficients remain in it. As usual \(|j|\ll_*S\) and \(|H_i^{(a)}|\ll_*G U_0,\ |k_a|\ll_*G\) by uniform bounded-X Schwartz tails. At fixed signs and dyads the tails are removed with arbitrary fixed power saving before paying the indicated \(A^\varepsilon\) losses.

## 2. Counts at fixed u pair

In all rows below a nonzero digit carrier recovers its passing digit prime by the divisor bound, or for the exact \(1/s\) branch costs \(O_*(1)\) over the true eligible s primes. A zero digit carrier may leave that prime free for cost \(O(S)\). Readbacks retain all original prime restrictions; ignoring a restriction is only an absolute upper bound inside (3).

* For \(\Delta M_0 M_1\ne0\), choose \(H_0^{(1)},H_0^{(2)},k_1,k_2\) in \(O_*(G^4U_0^2)\) ways and the shared \(t_1\) in \(O(S)\) ways, then the two actual J classes and individual \(t_2\) readbacks as above. Choose j (\(O_*(S)\)); r and positive s read back, and the weighted s-mean also costs \(O_*(1)\). This gives \(O_*(G^4U_0^2 S^2)\).
* If \(\Delta\ne0\) but \(M_i=0\), there is an exact signed product
\[
 (\Delta H_i^{(1)}-A u_2)(\Delta H_i^{(2)}+A u_1)=-A^2u_1u_2.
\]
At fixed u pair choose both factors at divisor cost, then recover nonzero \(\Delta\) as a divisor of the first factor plus \(A u_2\), which is exactly \(\Delta H_i^{(1)}\ne0\). Thus both signed H's follow. The k's cost at most \(O_*(G^2)\), the common \(t_1\) costs \(O(S)\), the two J classes and \(t_2\) readbacks as above; j is uniquely fixed by \(\Delta\). One zero carrier allows its prime free. This gives \(O_*(G^2S^2)\) for exactly one zero. If both are zero repeat the factorization for the other H pair at the already fixed \(\Delta\); now both k's are fixed. Both digit primes may be free, giving \(O_*(S^3)\). The argument allows any \((A,u_a)\), and only divisor counts of nonzero integers.
* If \(\Delta=0\), then \(J_1/u_1+j=J_2/u_2\), so j is fixed by the two J's. Write \(u_a=g_0v_a\), \((v_1,v_2)=1\). The exact equation gives \(v_a\mid J_a\), and the true \(u_a\mid H_i^{(a)}J_a-A\) then shows \(v_a\mid A\), **not** \(v_a=1\) unless justified separately. Hence there are \(O_*(U_0)\) u pairs in this whole sector. If both M's are nonzero, the first count without the j choice gives \(O_*(G^4U_0^2 S)\) per pair. If exactly one M vanishes, (2) gives \(u_2 H_i^{(2)}=u_1 H_i^{(1)}\); choose one H (\(O_*(G U_0)\)), both k's and \(t_1\), then the two J's, uniquely j, and at most one free digit prime. Count \(O_*(G^3U_0 S^2)\). If both M's vanish, the two H equations also give \(u_2^2 k_2=u_1^2 k_1\), hence only one k is free. The count is \(O_*(G^2U_0 S^3)\) with both digit primes free. Nonexistent classes contribute zero; no divisors of \(\Delta=0\) are used.

## 3. Genuine summation and thresholds

For \(D_*\ge 1\), the number of actual u-pairs with \((u_1,u_2)\ge D_*\) is
\[
 \ll\sum_{D_*\le d\ll U_0}(1+U_0/d)^2\ll U_0^2/D_*,
\]
with an empty sum if \(D_*\) exceeds the actual u bound. This uses all positive \(d\), no primeness of \(u\), and is valid for arbitrary \((A,u_a)\). The number with \(u_1=u_2\) is \(O(U_0)\) as a separate expression. Since \(U_0/U=1/X\) and \(\min(1,X)/X\le1\) (up to the fixed transition constant), insertion into (1) gives the following squared normalized costs, with the stated \(\Delta=0\) divisor count already included:
\[
\begin{array}{c|c}
 \text{sector of (3)} & O_*\text{ squared relative bound}\\ \hline
 \Delta M_0 M_1\ne0,\ (u_1,u_2)\ge D_* & S/D_*\\
 \Delta M_0 M_1\ne0,\ u_1=u_2\quad\text{(sharper, subset)}& S/U\\
 \Delta\ne0,\ \text{exactly one }M_i=0 & S/(G^2U^2)\\
 \Delta\ne0,\ M_0=M_1=0 & S^2/(G^4U^2)\\
 \Delta=0,\ M_0M_1\ne0 & 1/U\\
 \Delta=0,\ \text{exactly one }M_i=0 & S/(G U^2)\\
 \Delta=0,\ M_0=M_1=0 & S^2/(G^2U^2)
\end{array}
\]
For \(D_*=A^{.150000}\) the seven exact worst numerators (in the table's order) with denominator \(2\cdot10^6\) are \(-4690,-528785,-1463780,-1277270,-824095,-1409380,-1168470\). The native exponent after the square root is at most \(-4690/(4\cdot10^6)\) before the common \(A^\varepsilon\) losses, with ample room to choose them smaller. The true diagonal \(u_1=u_2\) lies inside the high-gcd selection on the entire stated u scale; its stronger row is not added a second time. The actual split is first \(\Delta=0\), then \(\Delta\ne0\) with at least one \(M_i=0\), then the large-gcd part of the all-nonzero sector. These are absolute estimates on exact signed components of the new positive comparison, not claims of positive components or equivalent restrictions in the old common-u square.

The true \(\Delta M_0 M_1\ne0\), small \((u_1,u_2)\) signed remainder with independent geometric moduli and both actual \(t_2\) weights is open. No Hecke or Weber composition is used here.

[Finite carrier, zero-product and rational-corner checker](check_478_uncut_common_two_address_whole_e_same_cusp_h_square_u_inside.py).
