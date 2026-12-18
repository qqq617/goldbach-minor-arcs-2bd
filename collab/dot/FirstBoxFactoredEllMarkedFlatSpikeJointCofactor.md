# Forward/dual pooling at the true spike-prime Gauss cofactor

This is a strict continuation of the [actual spike-prime cofactor proof](FirstBoxFactoredEllMarkedFlatSpikeCofactor.md), under the same Dirichlet GRH and only in the [flat-unit centered small original delta comparison](FirstBoxFactoredEllMarkedFlatUnitCentered.md). Keep the true \(h=r\) single-prime Möbius term, with \(r\) still multiplying the common slope. We pay every original j band on its near-S contents \(A^{.2997}\le B\le A^{.3277}\). Together with the previous higher-content and independent single-prime results, this eliminates the near-S gap in that exact comparison. The unresolved low/transition \(h=1\) content at or below the left wavelength is untouched.

## 1. Complete real product mode and actual inducing coefficient

Use the same original high-J approximation, true \(f=(c,w)\), \(j=(v,w/f)\), and induced character conductor \(q_0\mid w_2=w/(f j)\) of the cofactor proof; the index j here denotes the v gcd, not the actual broad j-train. Write \(m_1=r'pp'\), \(m=r m_1\). In the real separation use the **whole product** scale \(\log(m_1/S^3)\), not just \(\log(pp'/S^2)\) with r′ fixed. The q/theta dual hats are precisely \(\widehat U(r v a_0 Q/m_1)\), \(\widehat V_0(r v c T/(w r m_1))\), and \(QT/(r m_1)\). Their dependence on these right primes in the real weight is thus only through this one positive product. The original left w modes, true smooth n profile and v-dyad are unchanged. The local active digit train itself retains its true \(r'\)-dependent \(\widehat V(J_1\ell/r')\) cap, the bounded \(S/r'\) scalar, and its own fixed real mode factors. Thus nothing is made smooth across arbitrary active prime coefficients. The integrable whole-product log mode factors exactly as the two spectators' product mode times the single active-prime mode.

In the actual induced Gauss formula the sole remaining arithmetic dependence on \(r'\), outside its original finite active table, is \(\chi_*(r')\): the unit additive argument \(c_1 x\overline{r'pp'}\) contributes \(\chi_*(r'pp')\), and all true primes exceed w. Everything in the signed cofactor coefficient is consequently as in the previous proof, independent of \(r',p,p'\). Retain fixed f, the genuine dyad \(j\asymp D_1\), the primitive conductor \(q_0\asymp F_0>1\), and the original real modes. The cofactor proof gives for each pooled coefficient
\[
       |\gamma_{\chi_*}|\ll_* D_1 J_0^{3/2}\sqrt{V f}/W,
       \qquad V=B/r,
       \qquad f D_1 F_0\ll W,
\]
and hence its square mass in this conductor band is \(\ll_* VJ_0^3/f\). Both are before taking any right-prime sum. The latter follows directly from the former and \(O(F_0^2)\) primitive characters in the band. This uses the **actual** signed Möbius-cofactor proof, including its zero aliases, not only the raw Parseval bound. If the v-dyad has no integer witness it is empty; otherwise \(V\gg1\) up to a bounded constant, adequate even at the lower content boundary.

## 2. Forward conductor norm of the actual active role, then dual spectator product norm

Work in each fixed true four-color expectation of the original distinct-prime table. The active and spectator prime pools are therefore disjoint in each table; all estimates are uniform in those pools. This justifies extracting the active sum without admitting any cross-role coincident prime.

At fixed true r and primitive signed \((c,a_0)\), set \(x=r a_0\). Absorb the genuine active column into the coefficient on the primitive spectrum:
\[
  R_{\chi_*}(c,x)=
       \sum_{r'\ {\rm true},\,r'\ne r}\chi_*(r')\,F_{r'}(c,-x).
\]
Its letter \(F_{r'}\) includes every original active digit coefficient and the separated active prime factors just specified. The actual \(r'\nmid c\) unit gate is kept. The sum has \(\ell^1\) slot bound \(O_*(S)\) and \(\ell^2\) slot bound \(O_*(S H_1)\), from the same true nonzero one-digit divisor carrier as in the hybrid proof, with the exact original pointwise bound \(O_*(H_1)\). Nothing requires character cancellation on independently colored primes. The absence of a carrier zero follows from \((c,a_0)=1,\ r\nmid c,\ x=r a_0\ne0\): a nonzero short line would force \(|c|=1\) and a digit-direction height at least r.

Apply the ordinary **forward primitive Dirichlet large sieve** to this exact active prime coefficient (zero at every other integer) on each \(F_0\) band:
\[
        \sum_{q_0\asymp F_0}\sum_{\chi_*\ {\rm prim}}
                  |R_{\chi_*}(c,x)|^2
           \ll_* (S+F_0^2) S H_1 .
\]
The exact same \(R_{\chi_*}\) is multiplied by \(\gamma_{\chi_*}\), so the following is a weighted bound on the **actual** shared primitive spectrum. If \(F_0^2\ge S\), the pointwise cofactor coefficient and \(f D_1 F_0\ll W\) give
\[
        \sum |\gamma_{\chi_*}R_{\chi_*}|^2
            \ll_* VJ_0^3 S H_1/f
            \le_* VJ_0^3 S H_1 .
\]
For \(F_0^2<S\) and \(f\le S/H_1\), use the same pointwise coefficient: the extra factor \(D_1^2 f S/W^2\) is at most
\[
         \ll_* V^2 S^2/(H_1 W^2)\asymp B^2/(H_1 W^2)\ll 1.
\]
The last inequality uses \(H_1\ge_*K\ge\sqrt S\), \(W\ge A^{.287200}\), \(B\le A^{.3277}\), with fixed power slack. For \(F_0^2<S\) and \(f>S/H_1\), instead use the cofactor aggregate \(\sum|\gamma|^2\ll_*VJ_0^3/f\) and \(\sup_{\chi}|R_\chi|\ll_*S\), giving the same \(O_*(VJ_0^3 S H_1)\). These three ranges and all divisor-level f and dyadic \(D_1,F_0\) partitions use the literal sets fixed before the final product Cauchy.

The remaining integer variable is the **actual spectator product** \(n=pp'\) at scale \(S^2\), retaining both true original cap tables on the same c,x and the exact p≠p′. Its right product coefficient has square sum \(O_*((SK)^2)\) by at most two ordered preimages and the genuine two individual \(\ell^2\) slot bounds. The actual product paired with the left transform is now \(\sum_{\chi_*}\gamma_{\chi_*} R_{\chi_*}\chi_*(n)\), with the same inducing primitive characters in the above weighted proof. Only after this exact identification enlarge the positive n-square using the **dual** primitive Dirichlet large sieve at length \(S^2\); \(F_0\ll W\ll S\), and the cost is \(O_*(S^2)\). Then Cauchy with the actual spectator coefficient gives the full remaining three-slot mass
\[
        \ll_* (S K)\,S\sqrt{VJ_0^3 S H_1}.
\]
This is a forward/dual use on a single pooled coefficient. It is not multiplying the two independent marginal gains of two alternate Cauchy arrangements.

## 3. Strict original budget on every near-S j band

Relative to the raw three-slot \(S^3 WJ_0\) of the previous actual h=r v-divisor argument, the gain just obtained is
\[
              {K\sqrt{H_1}\over W\sqrt S}\sqrt{VJ_0}.
\]
The original exterior \(K^2(J_1/S)(QT/S^4)\), true primitive-pair multiplicity and outer r sum are unchanged, so multiply the raw marked squared ratio \(b^2J_1 S^2/B^2\) by this actual gain. Finish with the same natural unmarked small-δ square and the original \(1/(e g\sqrt G)\) factor. With \(H_1=S/J_1,\ V\asymp B/S,\ L=S/K\), this yields relative linear
\[
 \ll_* \frac{b^{-1}\sqrt{P/N}}{e g\sqrt G}\,
        \frac{S K^{1/4}J_0^{1/4}}{\sqrt W\,B^{3/4}}
        \left(\frac{J_1}{L}\right)^{1/4}.
\]
The original harmonic b sum is legitimate. Use \(K\le H,\ J_0\ll_*F/G,\ W=N/g\), so that the net divisor factor \(1/(e\sqrt g\,G^{3/4})\le1\). At full \(J_1\ll_*L\), the largest exponent is
\[
        q_*/2+\sigma-z/2-1/4-3\log_A(B)/4
        \le .186460-3\log_A(B)/4.
\]
It is at most \(-.038315\) for \(B\ge A^{.2997}\), strict against the original \(-.0054\) with substantial margin. The earlier cofactor and hybrid results pay all larger B. This does not bound the genuinely smaller content bands where no nontrivial h is present and \(\widehat P_w^\circ\) must be paired directly before a long d-Poisson is available.
