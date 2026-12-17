# Composite true levels: joint native low spectral legs

Companion to [the native right low-conductor estimate](2026-12-17-native-d8-right-low-conductor-projection.md). Same fixed original weights, true levels \(c=uR\) (positive smooth \(R\asymp S\)), hard right prime unit restrictions, angle \(d\ne0\), and existing \(\Pi_u\) full additive projection. Same use of Dirichlet GRH on actual smooth prime weights, not arbitrary colored subsets. All projections below are contractions on the **same positive** native Schatten norm; no old signed-term comparison is assumed.

At the left prime \(u\), let \(P_{u,\mathrm{pr}}\) be the rank-one orthogonal projector whose additive-frequency vector is the normalized constant on the \(u-1\) nonzero residues and zero at residue zero. On the right, split the additive frequency residues by their reduced denominator \(b=R/(\mu,R)\mid R\); on the \(\mu=(R/b)\nu\) stratum with \(\nu\) unit modulo \(b\), take the ordinary multiplicative character basis. For \(B\le A^{.0152}\) let \(P_{R,\Gamma\le B}\) collect those characters with effective parameter
\[
         \Gamma=(R/b)\operatorname{cond}(\chi)\le B.
\]
This includes the right-unit statement (\(b=R\)) without imposing a new unit gate on the remaining matrix. Since \(R\gg B\), additive frequency zero (\(b=1\)) is not part of this projector. Then
\[
\begin{split}
 \sum_{u,R}\|P_{u,\mathrm{pr}}\, U_c\|_{S_4}^4
                 &\ll A^\epsilon N S^9 H^2,\\
 \sum_{u,R}\|U_c P_{R,\Gamma\le B}\|_{S_4}^4
                 &\ll A^\epsilon B^2 N^3 S^7 H^2 .
\end{split}                                                       \tag{1}
\]
Relative to \(\mathcal V_4=N^2S^7H^4\) the two exponents are at most \(+.005350\) and \(+.015870\) at \(B=A^{.0152}\), respectively, before arbitrarily small mode losses. Thus a sufficient remaining norm on the unchanged true levels is
\[
       (I-P_{u,\mathrm{pr}})\Pi_u U_c(I-P_{R,\Gamma\le B}).
 \tag{2}
\]
No bound on (2) is asserted.

## 1. Left principal at composite true \(R\)

The physical vector of \(P_{u,\mathrm{pr}}\) is
\(\sqrt{u/(u-1)}(\delta_{x=0}-\mathbf1/u)\).
The total physical constant from a separate additive numerator \(n=0\) convention is annihilated by it, as also by \(\Pi_u\), so work with the original physical nonzero-angle \(U_c\) before that convention.

First the actual \(x=0\) row satisfies
\(\sum_{y\bmod R}|U_c(0,y)|^2\ll A^\epsilon R S^3 H\).
The combined angle at the physical origin is arbitrarily small by its true Poisson representatives, and \(B_0\) off the origin on this row is also arbitrarily small: its representative \(n\ne0\) must satisfy \(u\mid n\) but has true scale \(N/H_0\ll u\). For the full-angle table, reduce the single sum to modulus \(R\). We claim
\[
              \sum_{y\ne0\bmod R}|T_R(y)|^2\ll A^\epsilon RSH.
 \tag{3}
\]
For each actual hat \(L=H,H_0\) handle the nonzero digit terms separately; the two \(a=0\) coefficients originally cancel in the true high pass. Write \(m=R/(R,y)\), then \(m>1\), and \(y\) with this \(m\) runs once over the unit space modulo \(m\). If \(m<L A^{-\epsilon_0}\), full digit Poisson at the unit phase (whose distance to an integer is at least \(1/m\)) is uniformly arbitrary negative power. Deleting the deliberately reinserted \(a=0\) term leaves at most \(O(A^\epsilon S)\) pointwise, so the cost on these units is \(\ll A^\epsilon m S^2\le A^\epsilon L S^2\). Take any preliminary common-mode and truncation exponents smaller than this fixed \(\epsilon_0\), which can itself be chosen arbitrarily small.

For the other \(m\), partition \(a\ne0\) by \(g=(a,m)\), reduce to \(m_1=m/g\), and use the actual smooth prime-character GRH estimate as in the right projection proof. Digit orthogonality has multiplicity at most \(1+L/m\) up to the chosen effective cutoff, hence at most \(A^{O(\epsilon_0+\epsilon)}\), also when \(m_1\) is small. The reduced nonprincipal moment is \(\ll A^\epsilon m_1 S L/g\); multiplying by the unit-lift factor \(\varphi(m)/\varphi(m_1)\le g\) gives at most \(mSL\,A^\epsilon\). The reduced principal Gauss is \(\mu(m_1)\), so after this lift the principal bound is \(\ll A^\epsilon S^2 L^2/m\le A^{O(\epsilon+\epsilon_0)} S^2L\). The divisors \(m,g\) and actual two scales cost at most \(A^\epsilon\) after shrinking preliminary losses. Since \(R\asymp S\), this proves (3). Additional primes omitted by \(p\nmid uR\) are true divisor-level omissions; no modulus-dependent arbitrary prime subset is introduced. With one pointwise \(S^2\) factor as in the right projection proof, (3) gives the claimed row norm, including the same-prime correction.

For the \(1/u\)-mean part of the physical vector, we need the simple full bound
\(\|U_c\|_F^2\ll A^\epsilon C S^3H\), \(C=NS\).
The full-angle contribution off origin follows from (3) on \(x=0\) and the previous reduced-level moment with \(b=R\) on \(x\ne0\). For \(B_0\) off origin fix \(n\ne0\), write its two-prime product times \(n\) as \(pqn=X+c k\) with \(0<X<c\), and note the number of \(k\)'s is \(O(1+|n|S/N)\). For each \(k\) the nonzero integer \((X+ck)/n\), when integral, has only divisor-many \(p,q\). Summing in \(n\) at its actual scale \(N/J\), \(J=\max(L_p,L_q)\), gives
\[
 \|B_0\mathbf1_{X\ne0}\|_\infty\ll A^\epsilon N S,\qquad
 \|B_0\mathbf1_{X\ne0}\|_1\ll A^\epsilon N S^2 H.
\]
The first follows from \(L_pL_q(N/J+N S/J^2)\ll NS\); for the second each \(p,q,n\) has just one \(X\bmod c\). Their product bounds the squared Frobenius by \(A^\epsilon N^2 S^3H\le A^\epsilon C S^3H\). As before this does not separately bound either summand at the origin, whose genuine combined angle is negligible.

The squared left rank-one norm is at most a constant times the squared norm of the \(x=0\) row plus \(\|U_c\|_F^2/u\) by Cauchy on the \(1/u\)-mean vector. Both are \(\ll A^\epsilon R S^3H\). Squaring and summing \(O(NS)\) true levels gives the first part of (1).

## 2. Effective right parameter outside just the unit stratum

At fixed \(b\mid R,\ f\mid b\), the physical vectors of this exact additive stratum are
\[
 v_{b,\chi}(y)=\frac1{\sqrt{R\varphi(b)}}\sum_{\nu\bmod b}^{*}\chi(\nu)e_b(\nu y).
\]
They are orthonormal for different characters and different \(b\), since their unitary additive-frequency supports are disjoint strata for different \(b\). In the progression formula apply unit inclusion–exclusion modulo \(b\) instead of \(R\): for each divisor \(d\mid b\), \((d,f)=1\), put \(D=b/(df)\). The contribution of this divisor to \(v_{b,\chi}\) is
\[
 \frac{\tau_f(\chi^*)}{\sqrt{R\varphi(b)}}\,
       \mu(d)\chi^*(d)D\,\mathbf1_{D\mid y}\overline{\chi^*}(y/D).
\]
After multiplying by the table, average \(y=D t\) over its actual \(t\bmod R/D\), not modulo \(df\). This length equals \((R/b)df\), a multiple of \(f\), and its product with \(D\) is \(R\). Thus the squared scalar factor on these averages is \(R f/\varphi(b)\ll A^\epsilon (R/b) f\). Treat the overlapping \(d\)-progressions first by divisor Cauchy. At each fixed \(d\), character orthogonality is only modulo \(f\), with \(R/(Df)\) representatives per \(f\)-class, so the grouped character estimate of the right projection proof is unchanged. In particular the true off-origin \(B_0\) part costs at most \(A^\epsilon f N S^2H^2\) inside the family mean, smaller than \(N S^3H\) because \(f\le\Gamma\le B\). The left row permutation and the same origin treatment for each actual progression \(D\mid R\) are unchanged. Thus the Frobenius square of the entire \((b,f)\)-projection is \(\ll A^\epsilon \Gamma N S^3H\). There are only divisor-level pairs \((b,f)\) for each \(R\), and projecting onto their orthogonal sum proves the second bound of (1).

## 3. Combining the actual two legs

The left projector \(P_{u,\mathrm{pr}}\) lies in the range of \(\Pi_u\). The difference between \(\Pi_u U_c\) and (2) is exactly
\[
     P_{u,\mathrm{pr}}U_c
          +(I-P_{u,\mathrm{pr}})\Pi_u U_c\,P_{R,\Gamma\le B}.
\]
The second factor before \(U_c\) is a contraction. Triangle inequalities in Schatten and then in the level \(\ell^4\) sum have no power loss. Finally \(S^2/(N H^2)\) has exponent \(2-3z-2q\le .005350\); the second bound uses \(B^2N/H^2\) with exponent \(.015870\) at \(B=A^{.0152}\). Choose the total losses far below the latter .000130 gap against the existing allowance. This is an exact comparison of positive norms with two spectral legs removed, not a finite union of signed eight-corner events in an older expansion.

[Repeated-stratum and exact scale audit](check_native_d8_joint_low_spectral_legs.py).
