# #478 clean natural same-cusp transition: matched base residue in the actual h-only square

Use the [clean natural transported holomorphic chart](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-high-x.md), with exactly its original restorations, physical and arithmetic tags, \(N=V^\vee\asymp L/G,\ T\asymp S^3,\ U=J_0/G,\ J_0^2\asymp AG/S\). As usual \(D=rt_1,P=st_2,L=DP,B=t_1t_2,C=rs\). Work at an actual geometric \(u\asymp U/X\) dyad, \((u,L)=1\), \(0<X\le1\) (or a fixed bounded transition enlargement). **Before the new square**, subtract the literal \(h=0\) term using the corresponding [true local axis comparison](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-local-frequency-axes.md). Keep the whole \(\ell\) coordinate, the whole \(n'\) coordinate, and no additional \(u\)-side \(n',\Theta\) mask. The previous arithmetic conductor or unilateral selections of those input indices are not transported through this square.

This note bounds the exact part of this new **positive sufficient h-only square** where the two base residues \(\lambda=H_0\bmod u\) match. It includes both the Poisson part and the exact h-mean correction on that match, and permits all neutral zero carriers. The matched component of the square need not separately be positive; we bound its absolute contribution. The distinct-\(\lambda\), zero-resultant sector of this same expansion is also paid below, disjointly. The genuine distinct-\(\lambda\), nonzero-resultant signed pair discrepancy still remains. This is not a bound for an arbitrary cut of the original linear geometric series.

## 1. Two integer Poissons, the literal square and its h=0 correction

Use the simultaneous negative convention \(e_{Lu}(-n'y-A\Theta\bar y)\) in the actual Kloosterman, with \(y\mapsto-y\) justifying it. Keep the transported k phase \(e_P(\sigma_0 k_0\bar D n')\), with true \(k_0\ne0\) and common smooth \(G^{-1}w(k_0/G)\). Poisson \(n'\) first. Its frequency H is congruent to \(y-\sigma_0 k_0 D u\bar D\bmod Lu\), hence
\[
 H_0=H\equiv y\ (Du),\qquad H_1=H+u k\equiv y\ (Pu),\qquad k=\sigma_0 k_0 .
\]
Next Poisson the actual \(\ell\) in \(\Theta=B h+C\ell\) at the exact \(Bu\)-period. Its output \(J\) satisfies \(J\equiv A\bar y\ (Bu)\). Changing the real variable \(\ell\) to \(\Theta=B h+C\ell\) gives Jacobian \(1/C\) and the exact remaining h phase \(e_C(h b)\), where
\[
                   b=(J-A\bar y)/u\bmod C.
\]
Indeed \(e(-J\ell/(Bu))=e(-J\Theta/(Lu))\,e_C(hJ/u)\), and the original \(e(-A B h\bar y/(Lu))\) completes the displayed h phase. The class \(b\) is well-defined independently of the \(\bar y\bmod Lu\) representative. For fixed tuple/u, the CRT in \(H_0,H_1\) determines the unique actual unit \(y\). No passage through \(h=0\) in one Fourier sign or use of an incomplete \(\ell\) period occurs.

Writing the actual arch as the two-variable Fourier integral in \(n',\Theta\), it is independent of h after these exact changes, with signs and first holomorphic Voronoi test as in the parent. The output has the form
\[
 \mathcal F_h=\frac{S}{G^2u}
       \sum_{\mathbf x=(k,H_0,J)} W_u(\mathbf x)e_C(h b_{\mathbf x}),\qquad
 |W_u|\ll_*\min(1,X).
 \tag{1}
\]
Here \(N T/(G C L u)\asymp S/(G^2u)\) is the entire real Jacobian and first Poisson coefficient inside the geometric dyad. Outside (1) the original scalar is \(1/U=G/J_0\), with the normalized four-prime average; the first holomorphic Voronoi is not counted a second time. The Schwartz tails at bounded \(X\) can be cut at subpower factors in the actual caps \(|k|\ll_* G,\ |H_i|\ll_* G u,\ |J|\ll_* S u\). The arch value as well as fixed normalized derivatives are \(O_*(\min(1,X))\). Tails are negligible by increasing a fixed derivative order first; no new arithmetic mask is moved through a Poisson. Nonzero \(H_i,J\) and required local units at their incident true primes are forced by the displayed congruences and \(A\) being an \(L\)-unit.

For the exact sum over \(h\ne0\) weighted by \(\widehat{\mathcal W}(hS/C)\), apply Cauchy **only in h**, with a common nonnegative smooth \(\psi(h/S)\) large enough on the original compact h aperture that the first Cauchy factor is \(O_*(S)\). One may use the sum over all \(h\ne0\) for the second positive factor. The exact pair kernel thus is
\[
 \Gamma_C(x)=\sum_{h\ne0}\psi(h/S)e_C(hx)
    =S\sum_{\substack{j\in\mathbb Z\\ j\equiv-x\ (C)}}\widehat\psi(S j/C)
            -\psi(0).
 \tag{2}
\]
This \(-\psi(0)\) is required because h=0 was first removed in the linear expression; it is not a separate spectral \(\nu=0\) subtraction. In the square, (2) is multiplied by \(W_u(\mathbf x_1)\overline{W_u(\mathbf x_2)}\) and the scalar \(O_*(S^3/(G^4u^2))\) from (1) and first Cauchy. For the first term there is a further S and true \(|j|\ll_* S\). Smooth \(\psi\) tails can be truncated at arbitrarily small subpower enlargement with an arbitrarily high fixed power saving. Every coefficient inside the pair expansion remains the original exact one; bounds below only take absolute values on the stated matched piece.

## 2. Exact carriers, true common neutral primes, and zeros

Use superscripts \(1,2\) for the pair, with \(H_1^{(i)}=H_0^{(i)}+u k_i\), \(\lambda_i=H_0^{(i)}\bmod u\), and \(J^{(i)}\equiv A\bar y_i\ (Bu)\). The neutral primes are shared: \(t_1\) divides \(N_0^{(i)}=(H_0^{(i)}J^{(i)}-A)/u\) for both copies, and \(t_2\) divides \(N_1^{(i)}=(H_1^{(i)}J^{(i)}-A)/u\) for both. In the Poisson part let \(Z=J^{(1)}-J^{(2)}+u j\). Equation (2) is exactly equivalent to
\[
 r\mid M_0,\quad s\mid M_1,\qquad
 M_i=\frac{Z H_i^{(1)}H_i^{(2)}-A(H_i^{(2)}-H_i^{(1)})}{u}.
 \tag{3}
\]
To see this, \(j\equiv-(b_1-b_2)\pmod C\) gives \(Z\equiv A(\bar y_1-\bar y_2)\pmod{Cu}\). At each of \(r u,s u\) the correct \(H_i^{(j)}\) are the actual units, so multiplying by their product proves (3), in both directions. In particular its numerator is divisible by u before any division or recovery of a prime.

Now restrict \(\lambda_1=\lambda_2\). Write \(H_0^{(2)}=H_0^{(1)}+u a,\ |a|\ll_*G\), and \(Z=u z\) with \(|z|\ll_*S\), since both \(J^{(i)}\equiv A\bar\lambda_1\bmod u\). Thus
\[
 M_i=z H_i^{(1)}H_i^{(2)}-A a_i,\qquad
 a_0=a,\quad a_1=a+k_2-k_1 .
\]

At fixed u, count across all four actual prime tuples, **before** their original \(S^{-4}\) averaging:
- The ordinary Poisson piece has \(O_*(G^4 u)\) choices for \(H_0^{(1)},a,k_1,k_2\), then \(O_*(S)\) choices for \(J^{(1)}\) in its one class modulo u. If both \(N_i^{(1)}\ne0\), recover the two common \(t_i\) by divisor cost from this first copy. At fixed t's, the true two congruences for \(J^{(2)}\) combine modulo \(B u\), so its actual size \(O_*(S u)\) gives \(O_*(1)\) candidates. This is a genuine endpoint bound, not an asserted fractional density. Choose j (equivalently z) in \(O_*(S)\); if both \(M_i\ne0\) recover r,s by divisor cost. Thus \(O_*(G^4 u S^2)\).
- A neutral zero in the first copy forces \(H_i^{(1)}J^{(1)}=A\), hence divisor-many signed pairs. There cannot be two neutral zeros in that copy because \(k_1J^{(1)}\ne0\). Allow \(O(S)\) choices for the one free shared \(t_i\); still use both actual congruences for \(J^{(2)}\). The choices \(k_1,k_2,a\) now cost at most \(G^3\), then j costs S and both nonzero digit carriers recover their primes. This gives \(O_*(G^3 S^2)\). Neutral zeros in the second copy do not affect readback when the first copy has both carriers nonzero.
- Exactly one digit zero with \(z=0\) fixes \(a_i=0\), hence a for fixed \(k_1,k_2\); j is fixed by \(J^{(1)},J^{(2)}\). Its digit prime is free and the other reads back, giving \(O_*(G^3u S^2)\). With a simultaneous first-copy neutral zero the same argument gives \(O_*(G^2S^2)\).
- Exactly one digit zero with \(z\ne0\) gives
  \[
       (z H_i^{(1)}-A)(z H_i^{(2)}+A)=-A^2 .
  \]
  For fixed \(z\) this recovers both signed \(H_i^{(j)}\) by divisor cost. Choose \(k_1,k_2\) (G²), then \(J^{(1)}\) (S), recover the common neutrals, \(J^{(2)}\) in its short class (O(1)) and j from z. One free digit prime adds S; count \(O_*(G^2 S^3)\). A first-copy neutral zero also fixes \(J^{(1)}\) once the relevant H is known, compensating the one free shared t (same bound).
- If both digit carriers vanish with \(z\ne0\), use the same factored equation at both H coordinates after choosing z. This recovers the two H pairs and both k's before choosing \(J^{(1)}\) (S), then the t's and \(J^{(2)}\), then j. Two free digit primes now give \(O_*(S^4)\), unchanged on a first-copy neutral zero since it again trades the first J for a free t.
- Both digit zeros with \(z=0\) force \(a_0=a_1=0\), hence identical \(H_0,k\) in the two copies. Their exact \(J\) class modulo \(Bu\) is now the same; the common compact dyad width \(O_*(S u)\ll Bu\) makes \(J^{(2)}=J^{(1)}\) and \(j=0\). Both digit primes are free; \(O_*(G^2u S^3)\) after recovering the t's. A first-copy neutral zero replaces its H,J by divisor choices and allows one free t, giving \(O_*(G S^3)\). This is the actual geometric diagonal, not a generic off-diagonal claim.

All these are within \(O_*(G^4u S^2+G^2u S^3)\) in the actual \(u\) range. No divisor-count of zero is used. In the \(-\psi(0)\) term of (2), there is no j and r,s are both free. The first H pair, J and shared t readback still apply, with \(J^{(2)}\) in its genuine shared class. This gives \(O_*(G^4 u S^3)\), including the neutral zero alternative \(O_*(G^3 S^3)\).

## 3. Original scales and the precise open covariance

Multiply the Poisson counts by \(S^4/(G^4u^2)\) from (1)--(2) and h-Cauchy, the mean count by \(S^3/(G^4u^2)\), and the original prime-average \(S^{-4}\), retaining \(\min(1,X)^2\). The matched contribution has absolute square scale
\[
             \ll_* \min(1,X)^2
                    \left(\frac{S^2}{u}+\frac{S^3}{G^2u}\right).
\]
Upon the exterior Cauchy in the actual u and prime average, the outside \(1/U\) and \(u\asymp U/X\) give the linear relative majorant
\[
           \ll_* \min(1,X)X^{-1/2}
                    \left(\frac{S^2}{U}+\frac{S^3}{G^2U}\right)^{1/2}.
\]
The maximum in this bounded transition/small-argument range is at \(X\asymp1\); the true frozen corners give worst native exponent \(-36079/(8\cdot10^6)=-.004509875\). This is an upper bound for this selected component **inside** a sufficient square, not a claim of \(1/U\) times a signed pointwise contribution in the unexpanded original chart.

For orientation, the exact distinct-\(\lambda\) carriers have the \(Z\)-independent resultant
\[
 P_0 M_1-P_1 M_0=A R_0,\quad
 P_i=H_i^{(1)}H_i^{(2)},\quad R_0=k_1 H_0^{(2)}H_1^{(2)}-k_2 H_0^{(1)}H_1^{(1)}.
\]
The shared neutrals also give \(t_{i+1}\mid M_i-jP_i\). The same resultant holds after these shifts, but with four distinct true primes it does not force a common prime divisor of \(R_0\).

## 4. Disjoint zero-resultant addendum

Only here take \(\lambda_1\ne\lambda_2\) and \(R_0=0\). At fixed \(u,k_1,k_2,H_0^{(1)}\) the resultant condition is a quadratic equation for \(H_0^{(2)}\):
\[
 k_1 H_0^{(2)}(H_0^{(2)}+u k_2)
       =k_2 H_0^{(1)}(H_0^{(1)}+u k_1).
\]
Its leading integer coefficient \(k_1\) is nonzero (indeed it is a true unit at each of the four large primes); hence at most two actual integers \(H_0^{(2)}\) are possible, with no completeness argument modulo any prime. Thus the nonzero-carrier count has \(O_*(G^3u)\), rather than \(G^4u\), choices for the first H and the k's and both H coordinates. Use exactly the same J and t order as above, no common \(\lambda\) hypothesis in that order: \(J^{(1)}\) has its one class modulo u, recover the shared t's, \(J^{(2)}\) has its shared \(Bu\)-class and \(O_*(1)\) choices. The \(j\)-selection comes last, then r,s. A first-copy neutral zero again fixes the divisor pair \(H_i^{(1)},J^{(1)}\); for any fixed k's this reconstructs \(H_0^{(1)}\), and the quadratic gives at most two \(H_0^{(2)}\). Allow the one free shared neutral prime and keep the other congruences. The \(-\psi(0)\) term is handled identically to §2 with both digit primes free and no j; it is no larger than the matched mean budget.

It remains to count a digit zero on this disjoint selector. Since \(P_0,P_1\ne0\) and \(R_0=0\), either both \(M_i\) vanish or neither. If both vanish, \(Z\ne0\): at \(Z=0\), (3) would give \(H_0^{(1)}=H_0^{(2)}\), excluded. At \(i=0\) the factorization is now
\[
   (Z H_0^{(1)}-A)(Z H_0^{(2)}+A)=-A^2 .
\]
Choose the signed divisor pair \(b_1,b_2\) of \(-A^2\); \(Z\mid b_1+A\), and this is a **nonzero integer** since \(Z H_0^{(1)}\ne0\). Thus even \(Z\) has divisor-many possibilities, without assuming \(Z/u\) integral or short. It reconstructs both \(H_0\) coordinates. The analogous factorization at \(i=1\) then reconstructs both \(H_1\) coordinates at divisor cost, determining the k's by the actual difference quotients. \(J^{(1)}\) has \(O_*(S)\) choices, with neutral readback and \(J^{(2)}\) as before; then \(j\) is forced by Z. Both digit primes can now be free, so the count is \(O_*(S^3)\). A first-copy neutral zero fixes \(J^{(1)}\) and frees one shared t, leaving the same bound. These counts are within the budgets of §3, and the two staged selectors are disjoint by construction. The generic **nonzero**-resultant distinct-\(\lambda\) signed discrepancy with the \(-\psi(0)\) term retained is not estimated.

[Exact CRT, zero-carrier and native corner check](check_478_uncut_common_two_address_whole_e_same_cusp_h_square_lambda_matched.py).
