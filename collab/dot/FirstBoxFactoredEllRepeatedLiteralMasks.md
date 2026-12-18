# Literal active and unit frequency masks for the repeated-right short energy

This is a separate annex to the unweighted short-frequency comparison and its true equal-unordered and exactly-one-shared right blocks. Keep the same original \(j=dp\), true prime \(d\) and actual smooth integer \(p\), \((d,p)=(A,j)=1\), true \(\delta\mid p\) with \(\delta\le A^{.10}\), \(v=\nu+z_s,\ z_s=sj/\delta,\ s\bmod\delta\), and the genuine unshifted nonnegative Schwartz \(\nu\)-envelope \(W(\nu/L)\). The two exact allowable masks are either \(d\nmid v,\ p/\delta\nmid v\) or \((v,j)=1\). Since \(p/\delta>1\) on these actual levels, the combined mask of these two conditions is just the unit mask (if \(p/\delta=1\) is ever admitted the combined mask is empty). This annex does **not** move a flat-g selector, other arbitrary sampled mask or nonlinear weighted shift across signed expansions. The all-four-distinct signed contribution is not covered.

## 1. Poisson on the shifted true multiples, not on \(\nu\)-multiples

For the two-axis mask expand inclusion-exclusion \(k\in\{1,d,p/\delta,dp/\delta\}\) with the usual signs. For the true unit mask use \(\sum_{k\mid j}\mu(k)1_{k\mid v}\). In either case fix \(k\mid j\), \(q=j/k\), and write the actual **\(v=k n\)**, so \(\nu=k n-z_s\). This matters for the unit mask, since \(k\) need not divide \(z_s\). The conjoined frequency \(x'-x\) is the integer residue \(\lambda\bmod j\). Exact additive Poisson over \(n\in\mathbb Z\) gives
\[
 \sum_{k\mid v} W((v-z_s)/L)e_j(-v\lambda)
       =\frac{L}{k}\sum_{h\equiv\lambda\ (q)}
               \widehat W(Lh/j)e_j(-z_s h).
\]
Indeed write \(W((k n-z_s)/L)e_q(-n\lambda)\) and use the Fourier transform with negative sign. The y-shift \(z_s/k\), including when nonintegral, gives the displayed phase because \(h=\lambda+q\ell\). It follows that summing the complete actual \(s\bmod\delta\) gives precisely
\[
 \frac{\delta L}{k}\sum_{\substack{h\equiv\lambda\ (q)\\\delta\mid h}}\widehat W(Lh/j).
\]
There is no additional condition \(\delta\mid\lambda\) in this identity. In the both-active case it follows since \(\delta\mid q\), but the unit expansion generally does not have that equivalence. **The h restriction \(\delta\mid h\) nevertheless holds for every k**, with no factor of \(\delta\) lost at general composite p. In both cases each \(x'\) is now \(x+h+\ell q\bmod j\) with \(\ell\bmod k\); the kernel bound uses weight \(1/k\). Only after this exact formula take \(|h|\ll P A^\eta\) by the true uniform Schwartz cap and take absolute values of the local IE signs. The discarded tails are negligible given all polynomial-size intervals and divisor-many k.

## 2. The precise 1/k-weighted displacement count

Let \(r\) be a true common right prime, and \(z,z'\) its physical unit lifts at x and x′ from the original b caps, \(Z=NS/K\) the corresponding size. Keep the same modulo-j inverse relations \(x\equiv A/(r z),\,x'\equiv A/(r z')\). The orbit \(x'=x+h+\ell q\bmod j\) implies, and for fixed lifts is equivalent to,
\[
                     q\mid \mathscr D=A(z-z')-r h z z'.
\]
This equivalence uses r,z,z′ units at j and hence q. If it holds, there is **exactly one** \(\ell\bmod k\) for these residues \(x,x'\) and actual h, since the \(k\) steps \(\ell q\bmod j\) are distinct. In a weighted count with fixed \(r,h,z,z'\) and nonzero \(\mathscr D\), choose divisor-many \(q\mid\mathscr D\). Then the actual levels \(j=q k\asymp C_*=NS\), with all their true factorization witnesses \(d,p\), satisfy
\[
  \sum_{\substack{k\ge1\\q k\asymp C_*}}
       \frac1k\,\#\{d,p:\ dp=qk,\ {\rm actual}\}
                           \ll_\epsilon A^\epsilon .
\]
This is just \(\sum_{k\asymp C_*/q}k^{-1}=O(1)\), including the bounded-length endpoint, times the divisor multiplicity of each factorization. No p primality is used. Positive counting may ignore \(\delta\mid p\) in this nonzero-\(\mathscr D\) bound. For the genuine \(\mathscr D=0\) branches, keep \(\delta\mid p\) when restoring the at most \(O(C_*/\delta)\) true levels with witnesses. At a fixed restored j, \(\sum_{k\mid j}1/k\ll_\epsilon A^\epsilon\), and the orbit for each k still has at most one usable \(\ell\): no k-period repeats restore a cardinal factor \(k\). If \(h\ne0\), use \((r h z+A)(r h z'-A)=-A^2\) to count the lifts by divisors. If \(h=0\), then \(z=z'\) exactly and the reconstructed x′ equals x, forcing \(\ell=0\). Both signs, including the possible h-tail wraps, are accounted for by actual representatives.

For equal unordered right pairs, apply this weighted count directly in place of the old unweighted \(\mathscr D\)-lock. The other prime is still recovered from the **first** physical coordinate as a divisor of \(r z-j c\ne0\), with \(c\) on its actual \(V=S/K\) scale, after choosing j from the pooled \(qk\). The fourth lift is fixed modulo j and contributes only the inherited \(A^\epsilon\) multiplicity. Consequently the three ratios of b17735f6 are unchanged: \(K/S\), \(K^3/(NS^2)\), and \(K^2/(PS)\). The orientation proof there is unchanged, including sign of each b-hat.

## 3. Exact difference multiplicities in the one-shared second norm

Keep precisely the one-share inclusion–exclusion and \(\mathfrak A_j(x)\), \(U_r(x)\) of the companion unweighted one-share argument. The opposite sums are aggregated first; the subtracted equal-unordered orientation is bounded by §2 under the same literal mask. The new positive comparison is \(\delta L\sum_{j,x}\mathfrak A_j(x)\mathfrak W_\delta(j,x)\) up to subpower factors, where
\[
 \mathfrak W_\delta(j,x)=
 \sum_{k\in\mathcal K(j)}
   \sum_r U_r(x)\,\frac1k\sum_{\substack{|h|\ll P A^\eta\\\delta\mid h}}
                             \sum_{\ell\bmod k}U_r(x+h+\ell q).
\]
Here \(\mathcal K(j)\) is either the four both-active IE integers or the actual divisor set at j. This comes from the same AM–GM on the two genuine opposite sums as before, using the symmetric \((h,\ell)\mapsto(-h,-\ell)\) positive envelope. The \(U_r\)'s are padded at their own true nonunit coordinates and the fourth bound on \(\mathfrak A\) stays on those units of the original x-coordinate; no arbitrary projected support is asserted.

By Cauchy over the divisor-many \(k\) at each j, then the original \(\sum_r U_r(x)^2\ll_\epsilon A^\epsilon SK\), bound the \(\mathfrak W_\delta\)-square using
\[
  \sum_{j,r,x,k\in\mathcal K(j)}
           \left(\frac1k\sum_{h,\ell\bmod k}
                               U_r(x+h+\ell q)\right)^2 .
\]
After these positive steps x may run over its complete residue group. Expanding each square, translate by its first \(h+\ell q\). The multiplier on each \(\alpha=h'-h\) is exactly the number \(c_H(\alpha)\) of ordered differences in the actual h-window, at most \(O_\epsilon(A^\epsilon P/\delta)\). For each \(m=\ell'-\ell\bmod k\), there are exactly \(k\) ordered \((\ell,\ell')\) witnesses, so the squared weight \(1/k^2\) becomes exactly **\(1/k\)**. Thus the last display equals
\[
 \sum_{j,r,x,k}\frac1k\sum_{\alpha}c_H(\alpha)
                              \sum_{m\bmod k}U_r(x)U_r(x+\alpha+m q).
\]
Here \(\delta\mid\alpha\), \(|\alpha|\ll P A^\eta\), and physical x and \(x+\alpha+m q\) are the only unit slots kept after translation. Use the two actual b-Poissons (weight \(K^2\)) and §2 with h replaced by \(\alpha\); the residue m is unique exactly as there. The same \(q\)-divisor argument for nonzero \(\mathscr D\) and the exact restored-level bounds for the two zero cases therefore yield
\[
 \sum_{j,x}\mathfrak W_\delta(j,x)^2
    \ll_\epsilon A^\epsilon C_*^2 S^2 K(P/\delta)^2
                    \left(1+\frac{K^2}{C_*\delta}+\frac KP\right).
\]
The #522 factor \(\sum\mathfrak A_j^2\ll_\epsilon A^\epsilon C_*^2 (SK)^2\) and \(\delta L\) give the same relative \(K^{3/2}/S\) and the same \(-.0710825\) corner as in the unweighted argument. All k-support and δ-shift operations are taken before any sampled unit/v fluctuation dependent on other labels; the allowed unit/v support here is **exactly** one of the two literal algebraic masks at the start.

[Finite shifted multiple CRT, exact difference counts, and level-orbit uniqueness checker](check_first_box_ell_repeated_literal_masks.py).
