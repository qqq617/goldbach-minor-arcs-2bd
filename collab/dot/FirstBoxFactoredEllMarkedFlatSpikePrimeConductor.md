# One-spectator conductor pooling for the single spike-prime term

In the [flat-unit centered small-δ comparison](FirstBoxFactoredEllMarkedFlatUnitCentered.md), consider the exact single Möbius term \(h=r\), where r is the true post-j spike prime and still multiplies the numerator in all three other right slots. On genuine smooth content dyads \(A^{.3484}\le B\le A^{.3670}\), this term is strict in the original linear normalization under Dirichlet GRH. We apply GRH only to smooth signed-arch integer v-sums against **nonprincipal Dirichlet characters of actual conductors**, not to a prime sum. The other single-prime terms already have the separate [independent-slot estimate](FirstBoxFactoredEllMarkedFlatSingleNonspikePrime.md). Thus this gives the whole nonlinear band starting at \(B\ge A^{.3484}\) in this specific comparison, but not its smaller gaps or a general first-box theorem.

## 1. Exact independent real mode in one spectator prime

Keep all genuine gates and notation from the flat-unit comparison: \(d=(a,\Delta)\asymp B\), \(a=d a_0,\ \Delta=d c\) with \(c=\Delta_0\) and signed nonzero primitive \((a_0,c)=1\), \(m_1=r'pp'\), \(m=r m_1\), \((c,m)=1\). In this exact Möbius term write \(d=r v\), \(V=B/r\asymp B/S\); v remains a genuine positive integer, not presumed a unit at w. There is no other v gcd restriction after the already-reduced finite right functions are evaluated on the true \(c\)-units. Fix the actual spike r, the primitive pair, r′ and p′ and outer real modes, and put \(\kappa=r'p'\). Then the original left coefficient is
\[
       \widehat P^\circ_w(-v c\,\overline{\kappa p}) ,
\]
at the genuine w modulus throughout. Here \(P^\circ_w\) has support on \(U_w\), total sum zero, \(\sum |P^\circ_w|\ll_*wJ_0\), and \(\sum |P^\circ_w|^2\ll_*wJ_0^3\). If \(w\mid c\), this coefficient vanishes identically. All real cap factors, including the original \(QT/m\), the \(d/B\) cutoff and both \(\widehat U(r v a_0 Q/m_1)\) and \(\widehat V_0(r v c T/(w m))\), retain their true p dependence.

Separate these real factors only in \(\log(p/S)\) with a fixed compact shell. After extracting \(QT/S^4\), the resulting p multiplier has modulus one and the remaining \(\Phi_{\xi,w}(v/V)\) is actually smooth in v/V on its fixed positive dyad, with uniform derivative bounds and integrable decay in the separation mode \(\xi\). The coefficients may depend on r, r′, p′, c, \(a_0,w\) and the frozen common modes, not on p. This follows by derivatives of the original smooth hats on their effective apertures; with smooth larger-tail partitions, any fixed loss in such derivatives is absorbed by stronger original Schwartz decay. No prime gcd or noncompact hard cutoff is included in this separation. The actual h=r has not been made an independent prime slot; only the genuine spectator p, whose right table is independent of v, will be averaged.

## 2. The v nonunit split and exact zero of the principal Mellin term

At actual w and fixed nonzero integer c set \(f=(c,w)>0,\ w_1=w/f,\ c_1=c/f\), so \(c_1\in U_{w_1}\). Split v by its **whole** gcd \(j=(v,w_1)\), put \(v=j v'\), \(w_2=w_1/j=w/(fj)\); precisely \((v',w_2)=1\). These integer j are unrelated to the prior archimedean j-train. The reduced w-frequency reads
\[
       {1\over w}\sum_{x\in U_w}P_w^\circ(x)
            e_{w_2}(v' c_1 x\,\overline{\kappa p}).
\]
If \(w_2=1\) it is identically zero. Otherwise the function in \(p\in U_{w_2}\) with \(v'=1\), call it \(L_{w,f,j}\), has zero **global multiplicative principal** coefficient: at every x-unit the complete p-average of the indicated additive phase is the same Ramanujan scalar, independent of x. The true \(\sum_xP_w^\circ(x)=0\) then gives zero. No local principal/nonprincipal assertion at each prime of this composite modulus is needed.

Use unit-group Parseval with normalized counting measure. Frequencies of \(L_{w,f,j}\) as additive left arguments are the distinct elements \(f j\,c_1\bar\kappa\bar p\bmod w\) with \(p\in U_{w_2}\). The full additive energy of \(\widehat P^\circ_w\) therefore gives
\[
    \sum_{\chi\bmod w_2}|\widehat L_{w,f,j}(\chi)|^2
       \ll_* J_0^3/w_2 = f j J_0^3/w .
\]
In the v′ convolution an eigenvalue at χ is
\(\sum_{v'>0}\overline{\chi(v')}\,\Phi_{\xi,w}(j v'/V)\). The zero extension handles the exact \((v',w_2)=1\) condition, even when \(j,w_2\) share a prime. All actual nonempty j have \(j\ll V\). For each nonprincipal χ smooth Mellin under Dirichlet GRH gives \(O_*(\sqrt{V/j})\), with uniform integrable \(\xi\) decay. Indeed use the primitive inducing nonprincipal character and its finite removed Euler factors, or equivalently the exact divisor expansion over missing unit primes, with a divisor-level loss; shift the Mellin line to \(1/2+\epsilon\). There is no pole for the inducing nonprincipal character. The conductor and support heights here are polynomial in A, fixed logarithmic modes are absorbed by the mode decay, and \(V/j\asymp1\) is covered by the bounded-length sum. This proves a bound \(O_*(V f J_0^3/w)\) for the total squared character energy of this component after the v′ sum. The cancellation of j in this estimate is exact.

The preliminary single-w p bound would follow by lifting \(U_{w_2}\) to \(U_w\) with uniform fibers, using \(O(S/w)\) copies per actual p-residue, and summing w with \(\sum_{w\asymp W} (c,w)\ll_*W\). Below we improve this by pooling actual inducing conductors **before** the positive completion.

## 3. Exact primitive pooling and the left second moment

On the genuine spectator primes \(p\asymp S\), every p exceeds the w modulus, so an induced \(\chi\bmod w_2\) agrees with its primitive inducing character \(\chi_*\) at every such p. This equality is asserted on true primes first; only after exact grouping do we enlarge the p square to all integers in that range. Keep f fixed among the divisor-level choices \(f\mid c\). For primitive conductor \(q_0\asymp F_0>1\), pool over (w,j) before applying the dual Dirichlet large sieve. There are at most
\[
 \sum_{\substack{j\ll V\\f j q_0\le O(W)}} O(W/(f j q_0))
       \ll_* W/(f F_0)
\]
possible (w,j) for a fixed \(\chi_*\), since \(f j q_0\mid w\) and w is in its true dyad. This upper bound does not assume coprimality of these three factors. For each w,j the inducing primitive character determines at most one actual character at \(w_2\). Actual bounded W_w tests and its true w gates stay inside the pooled coefficients. The left finite auxiliary \(\kappa\) is a unit at every original w; its dependence in coefficients has no effect on the following uniform estimates.

The total unpooled squared mass at fixed f is \(O_*(VJ_0^3)\) by the previous bound, actual divisor-level j, and at most \(O(W/f)\) w-multiples of f. Cauchy on each pooled coefficient followed by the ordinary dual primitive Dirichlet large sieve yields a positive p square \(\ll_* (S+F_0^2)\,(W/(f F_0))\,VJ_0^3\). Relative to \(W S V J_0^3\), this is
\[
                      O_*\!\left(\frac{1/F_0+F_0/S}{f}\right).
\]

At the smaller conductors use also the exact induced Gauss factor. In \(\widehat L_{w,f,j}(\chi)\), expanding the left P° gives, at each x-unit, an additive Gauss sum at **unit** frequency modulo \(w_2\), divided by \(\varphi(w_2)\). If \(\chi\) has conductor \(q_0\), its magnitude is at most \(\sqrt{q_0}/\varphi(w_2)\): writing \(w_2=q_0 m_0\), the induced Gauss sum is zero unless \(m_0\) is squarefree and \((m_0,q_0)=1\), and otherwise has magnitude \(\sqrt{q_0}\). For clarity, open the extra unit condition with Möbius over factors coprime to \(q_0\). The complete sum at reduced modulus \(w_2/a\) has period \(q_0\) in its character term; with unit frequency the other full periods cancel unless \(w_2/a=q_0\), leaving exactly the stated Möbius choice \(a=m_0\) and primitive Gauss sum. This covers shared prime powers as well. The original L¹ bound \(w^{-1}\sum|P_w^\circ|\ll_*J_0\) implies total character square at conductor dyad \(F_0\) of \(O_*(F_0^2 J_0^2/w_2^2)\); at most divisor-many conductors divide \(w_2\), each with \(O(F_0)\) characters. After the actual GRH eigenvalue, this becomes \(O_*(Vj f^2 F_0^2 J_0^2/W^2)\). Summing w and its divisor-many \(j\ll V\), then pooling with the same count \(W/(fF_0)\), makes the p square at this dyad \(\ll_* (S+F_0^2) V^2 F_0 J_0^2\). The alternative relative bound is therefore
\[
                  O_*\!\left((1+F_0^2/S)\frac{V F_0}{WJ_0}\right).
\]

For \(F_0^2\le S\), take the better ratio. It is \(\ll_*\sqrt{V/(WJ_0)}\) from the geometric mean, and is \(\ll_* W/S\): indeed \(V S^2/(W^3 J_0)\ll A^{-.19}\) on these B dyads, with \(J_0\gg1\) on the nonempty effective source. For \(F_0^2>S\), the first ratio is \(\ll_*F_0/(f S)\le_* W/S\), since \(F_0\le w_2\ll W/f\). Triangle in the positive p second norm over conductor dyads and \(f\mid c\) now gives
\[
 \sum_{p\asymp S}^{\rm true}
   \left|\sum_w W_w\sum_v
       \Phi_{\xi,w}(v/V)\widehat P_w^\circ(-v c\,\overline{\kappa p})\right|^2
            \ll_* W^2 V J_0^3 ,
\]
with the integrable real-mode envelope retained. The enlargement after inducing and this dual large sieve are only a second-moment upper bound; no substitute all-integer p is used in the original signed expression.

## 4. Right gates and final charge

The genuine spectator p array at the primitive sample \(c,\ x=r a_0\) has \(\ell^2_p\) mass \(O_*(S K)\). This is its pointwise \(O_*(K)\) bound times the absolute one-digit divisor sum \(O_*(S)\) at genuine nonzero carriers \(r a_0-\ell c\); a zero would force \(|c|=1\) and \(|\ell|\ge r\), outside the stated short frequency range. The finite q-principal subtractant is controlled by the same true p divisors of \(x\ne0\) and harmonic mass. The mask \(p\ne p'\) is kept in this positive Cauchy; dropping it only in the completed left square is harmless. No removed-prime inversion is performed. Hold the two opposite right role labels r′,p′ fixed until this p Cauchy, then their independent absolute prime sums are \(O_*(S)\) each by the same nonzero carriers. They are not made uniform vectors inside any prime sum; the completed left estimate is simply uniform in their actual \(\kappa\).

Thus, at fixed r and primitive pair, the actual one-p-left sum costs \(O_*(W \sqrt{S K V}\,J_0^{3/2})\), instead of the raw \(S WJ_0\) from the v-Poisson divisor bound. The relative squared improvement is the factor \(\sqrt{V K J_0/S}\). Sum true outer r and primitive signed pairs with their original apertures \(D_\Delta X_1/B^2\), keep \(K^2(J_1/S)(QT/S^4)\). The remaining relative squared quantity is
\[
   \ll_*\frac{b^2J_1 S^2}{B^2}\sqrt{\frac{B KJ_0}{S^2}},
       \qquad  V\asymp B/S .
\]
On taking its square root with the **natural unmarked** small-δ norm and restoring the exact b weights, the relative original linear cost is, after discarding only nonpositive e,g,G powers,
\[
 \ll_* b^{-1}\sqrt{P/N}\ \frac{S (J_0/K)^{1/4}}{B^{3/4}},
\]
using \(J_1\ll_*S/K\). With \(J_0\ll_*F\) and \(K\ge \sqrt S\), its numerator has largest exponent
\((q_*-\sigma-z)/2+\sigma+(z+\sigma-q_*-\sigma/2)/4
=q_*/4+5\sigma/8-z/4\le .255753125\).
The summed exponent at \(B=A^{.3484}\) is \(-.005546875\), strict by .000146875 against the target \(-.0054\), with only a harmonic b sum and controlled real-mode/scale losses. This is a genuine correlated h=r bound in the given corridor, not treating r as an independent bare slot, and neither covers its lower content nor alters any original q/δ mask.
