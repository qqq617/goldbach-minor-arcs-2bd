# Small relative denominator in the genuine both-nonprincipal Frobenius

**Scope.** Start with the both-nonprincipal residue of [the single-\(p\) determinant reassembly], on its *literal primitive first rows* and after the exact named principal removals. No auxiliary column peel or primitive-row Möbius expansion is undertaken here. We give an upper bound for one part of an independent positive Frobenius comparison, not a signed deletion from the original single-\(p\) diagonal. The small part is measured by the denominator \(b\) of \(M'M^{-1}\) in the opened square, and is paid for \(b\le A^{.111}\). High \(b\), the full Frobenius, and ordinary switched-unit m remain open.

## 1. Exact diagonal inequality and permitted positive enlargement

In the determinant reassembly the three right primes \(r,r',p'\) are fixed and the remaining amplifier \(p\asymp D\) has outside weight \(\beta_p/p\). Keep the same actual \(H^2\) outside, primitive \((w,\nu)=1\), \(w\)-unit at \(rr'p'\), retained \((g,w)=1\), and the same two nonprincipal local projections (input \(r\), output \(p'\)). The exact finite inputs at \(r,r',p'\) are \(([p:ag],[p:ag],\infty)\), outputs \((\infty,[p:-\Delta],[p:-\Delta])\).

Fix the common normalized real Fourier modes so that the real kernel is a single compact smooth \(f(X^{-1}MY/\sqrt A)\), independent of \(p,g,\Delta\). This is allowed **before** any new Cauchy: on the true compact normalization \(\nu/(DB),w/N,Z_1/M_a,g/G,\Delta/J,p/D\), all derivatives of the original coupled real tests are bounded by the usual soft allowance. The original \(p\)-mode becomes an outside bounded scalar; the \(g,\Delta\) modes are fixed bounded weights. Take the reference scales with \(p\) replaced by the dyadic \(D\), so the real output frame \(X\) is the lower cusp with height \(\tau=J/D\) and \(Y\) is the corresponding upper frame \(D/F\). Test \(w\asymp N,\nu\asymp DB,|Z_1|\ll M_a,\det M=A\) on both matrices. The Fourier mode costs are summed only after Cauchy/triangle with their original bounded integrated envelope.

Define \(C_{s,t}\) for new input and output parameters \(s,t\asymp D\), using the identical fixed real mode and arithmetic table, and its fixed \(g,\Delta\) weights. Replace \(p\) by \(s\) only in the inputs and by \(t\) only in the outputs; the actual diagonal is \(s=t=p\). For offdiagonal parameters this definition is merely a new matrix, not a claim about original signed summands. Use \(s,t\) units at the fixed three right primes, exactly as for the original genuine \(p\), and retain all actual finite centered vectors (no made-up local unit wave). For the actual diagonal,
\[
 \left|\sum_{p\ \mathrm{original}}\frac{\beta_p}{p} C_{p,p}\right|^2
 \ll_* \frac1D\,
         \sum_{s,t\in\mathbb Z}^{*} W(s/D)W(t/D)|C_{s,t}|^2 .       \tag{1}
\]
Here \(W\ge0\) is smooth, at least one on the original dyad, and the star means stated unit gates. Indeed \(\sum_p|\beta_p/p|^2\ll_*1/D\). We first take the diagonal squared Cauchy on actual primes, then extend the squared sum to all pairs of integers with a smooth outside majorant in the **full nonnegative square**. We never broaden the signed original prime diagonal itself. All four true right primes remain distinct on the original diagonal; the original arithmetic unit tests required for the det-A return have already been exactly handled in the preceding note.

Open the right side of (1) and partition by the actual primitive denominator \(b\) of \(C=M'M^{-1}\). Denote the sum of its \(b\le A^{.111}\) terms by \(F_{\rm low}\), without asserting its sign, and the other terms by \(F_{\rm high}\). We bound \(|F_{\rm low}|\) absolutely and may use the resulting sufficient bound \(|C\text{-diagonal}|^2\ll_*D^{-1} (|F_{\rm low}|+|F_{\rm high}|)\). No relative-denominator condition is commuted through the original diagonal or through a previous signed spectral sum. Primitive rows and all actual arithmetic remain literal here: there are no hidden determinant-divisor IE pieces to transfer. In an absolute upper bound we may forget \((g,w)\) and w right-unit gates, but below the finite projected holes are still treated correctly.

## 2. Relative lattice, with the actual primitive top-row condition

There is a denominator \(b\mid A\) because \(M,M'\) have determinant \(A\). The matrix \(B_C=b C\) is integral with determinant \(b^2\) and \(\gcd\) of its four entries is one: every prime in that gcd would divide \(b\) by the determinant and would contradict the primitive denominator. The lattice
\[
 \Lambda_C=\{x\in\mathbb Z^2:Cx\in\mathbb Z^2\}
           =\ker(B_C\bmod b)
\]
has index \(b\), by the Smith form \((1,b^2)\). Write its one primitive defining equation modulo \(b\) as \(\alpha x+\beta y=0\), with \(\gcd(\alpha,\beta,b)=1\). Both columns of \(M\) lie in it. If any prime \(l\mid b\) divided \(\beta\), it would not divide \(\alpha\), so both **top** entries \(w,\nu\) of \(M\) would be divisible by \(l\), contrary to the actual primitive first row. Thus \(\beta\) is a unit modulo \(b\), or this \(C\) has no such pair. The lattice is a graph \(y=t_0x\bmod b\).

At fixed primitive \((w,\nu)\), the determinant-\(A\) second row \((c,z)\) runs along \((c_0,z_0)+j_0(w,\nu)\). In the actual compact real support it has \(O_*(1+\tau)\) positions, since its \(z\) width is \(O(M_a)\) and \(\nu\asymp DB\). Requiring each column in the graph \(\Lambda_C\) fixes at most one \(j_0\bmod b\): a difference of two choices satisfies \(b\mid w(j-j')\) and \(b\mid \nu(j-j')\). Use \((w,\nu)=1\); existence is not assumed. Hence for each \(C\) there are \(O_*(A/b+A/\tau)\) matrices \(M\), from \(O_*(NDB)\) top rows and \(\tau\asymp M_a/(DB)\). The matrix \(M'\) is then fixed. This counts the actual primitive row before any determinant-divisor IE.

On both real tests, \(X^{-1} C X\) lies in a fixed compact set (product with inverse of the other normalized real matrix). In \(B_C=\begin{pmatrix}a_1&u_1\\v_1&a_2\end{pmatrix}\) this gives \(a_i=O(b), u_1=O(b/\tau), v_1=O(b\tau)\). For \(u_1=0\), \(a_1 a_2=b^2\) leaves divisor-level choices and \(O_*(b\tau)\) overall matrices. For fixed \(u_1\ne0\), \(a_1a_2=b^2\bmod u_1\) fixes a unique \(a_2\)-class modulo \(|u_1|/\gcd(a_1,u_1)\) if compatible, and then \(v_1\) is fixed. Group by \(\gcd(a_1,u_1)\mid b^2\); because \(|u_1|\ll b/\tau\ll b\), even the endpoint \(a_1=0\) is covered by \(O(b/\gcd(a_1,u_1))\). The count is \(O_*(b^2/|u_1|+b)\) for each \(u_1\ne0\). Summing only the nonempty \(u_1\) range gives \(O_*(b^2)\), without creating an endpoint penalty if the range is empty. Thus at each fixed \(b\)
\[
 \#(M,M')\ll_* A(b^2+b\tau)(1/b+1/\tau)
                 \ll_* A(b^2/\tau+b+\tau).                       \tag{2}
\]
Restriction to right-unit and original arch supports only reduces this absolute count.

## 3. Three powers from the actual projected residue holes

Write \(M=[w,\nu;c,z]\) on the same determinant chart. At the input \(r\), subtracting the torus principal projection of the centered delta gives the exact finite factor, on actual unit \(s\),
\[
 1_{M[s:ag]=\infty}
 -\frac{1}{r-1}1_{M^{-1}\infty\ \text{in the nonfixed affine orbit}} .
\]
If the inverse flag is fixed at \(0\) or \(\infty\), the projected coefficient is identically zero for all \(s\); otherwise its hit selects one true residue of \(s\bmod r\). Thus the sum over the \(O(D)\) interval of \(s\) of the absolute value from **one** matrix is \(O(1)\). The \(r\)-factor for the other matrix can be bounded pointwise by one, consuming no second density for the same \(s\). This remains valid if a genuine arithmetic unit gate deletes some \(s\)'s. Neither a zero carrier nor a lost prime label is used as a divisor here.

At the output \(p'\), if \(p'\mid\Delta\) the flag \([t:-\Delta]\) is torus-fixed and its nonprincipal projection is exactly zero. If the image \(M\infty\) is a fixed line, the projected coefficient is likewise zero on the nonfixed orbit. Otherwise the factor is the one actual residue condition \(M\infty=[t:-\Delta]\), minus \(1/(p'-1)\), for \(t\) unit at \(p'\). At **fixed** \(t\) this selects at most one \(\Delta\bmod p'\), with actual \(|\Delta|\ll J\), and the total absolute charge is \(O_*(J/D)\); the interval is longer than \(D\) by a fixed power. The other matrix's \(\Delta'\) has its own independent grid range and identical absolute bound. Their product saves \(D^2\) without identifying \(\Delta,\Delta'\). The two \(r'\) factors are simply bounded by one. There is no fictitious \(p'\)-density on \(t\) as well.

For each fixed pair \((M,M')\), we can therefore bound the whole absolute \((s,t,g,g',\Delta,\Delta')\)-sum by
\[
    O_*\!\left(1\cdot D\cdot G^2 \cdot (J/D)^2\right)
       =O_*(G^2J^2/D).
\]
All mode weights and remaining center amplitudes are bounded and the original \(g,\Delta\) supports remain. This was after (1) on the positive full square, not an enlargement made after detecting \(b\). Combining with (2) and the divisor-level \(b\mid A\) sum proves the stated low-part square bound.

The actual return to the original normalization, after the factor \(D^{-1/2}\) from Cauchy, the outside \(H^2\), and the three other right prime labels \(O(D^3)\), is
\[
 \frac{P H^2 D^3}{N^2D^4}\,\frac1{\sqrt D}
   \sqrt{\frac{A G^2J^2}{D}
           \max_{\substack{b\mid A\\b\le A^{.111}}}(b^2/\tau+b+\tau)}
\ \ll_*\
 D^2 A^{-1/2}
   \sqrt{\max_{\substack{b\mid A\\b\le A^{.111}}}(b^2/\tau+b+\tau)} .
\]
Here \(PG\ll_*F=N/B,\ J\asymp_* A/(NB)\), and \(HJ\asymp_*D^2\) are the actual original scales. The largest exponent on the 32 correlated corners is **\(-.002580\)** (the \(b^2/\tau\) branch), leaving room for soft and mode losses. This is not a comparison to an artificial Hecke squared proxy. High relative denominator remains the real arithmetic midpoint/coupled-sign problem and is not estimated by this argument.

[the single-\(p\) determinant reassembly]: first-box-primal-v-single-p-torus-principal.md
[exact frame and primitive graph checker]: check-first-box-single-p-frobenius-small-relative-denominator.py
