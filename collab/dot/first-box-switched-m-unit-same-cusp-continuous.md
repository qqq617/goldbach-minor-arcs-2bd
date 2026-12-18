# Wholly right-unit switched m: complete same-cusp continuous source

**Scope.** This is the continuous and residual part of [smooth unit], after the actual \((w,ag)=1\) squarefree Möbius expansion. It is not a cuspidal old/new normalization, a bound on the remaining cuspidal spectrum, or a result on the original \(k_{\rm d}\)-no-axis comparison.

## 1. The whole induced space at the actual levels

Use the notation and arch of [cuspidal old packets], §1. In particular \(R=rr'\), \(S=pp'\), the four right primes are distinct and \(\asymp D\), and each exact level is \(Q=RSd\), where \(d\mid ag\) is squarefree and \((d,RS)=1\). The character is trivial. The two same-cusp indices are \(M=Sk\ne0\), \(L=An\ne0\) with \(k,n,A\) units at \(RS\); \(n=q_2h_1-q_1h_2\) has the original two nonzero signed digit caps. Use the genuine smooth \(w\) dyad and the original factor \(BS/(RSw)\); \(\mu(d)\) changes only which actual level and \(g\) gate is present.

At level \(Q\), [Young] Theorem 6.1 and §10.2, the primitive inducing pairs have \(\chi_1\chi_2\) inducing the trivial character and \(\mathrm{cond}(\chi_1)\mathrm{cond}(\chi_2)\mid Q\). The primitive characters must be reciprocal and have equal conductor; squarefreeness forces both to be trivial of conductor 1. The lifts \(E_t(vz)\), \(v\mid Q\), of the level-one series \(E_t(z)=E(z,1/2+it)\) span the entire continuous space for real \(t\) (up to null Plancherel parameters). This is the full singular-cusp basis change, not just the Eisenstein series based at infinity. For the residual part, the same cusp expansion (6.1) has only the possible \(s=1\) pole in \(\Re s>1/2\): in the trivial pair the finite denominators are \(1-b^{-2s}\), and the level-one scattering denominator \(\zeta(2s)\) is nonzero there. Level one has just the constant residue at \(s=1\), as in the constant Fourier coefficient of Proposition 4.1; the lifts' residues are also constant. Thus all residual contributions to the nonzero Fourier indices vanish.

Young Proposition 4.1 gives the actual weight-zero coefficient at level one, with \(R_t(j)=\sqrt{|j|}\,\rho_t(j)\) in Whittaker normalization, proportional to
\[
 R_t(j)= \frac{\pi^{1/2+it}}{\Gamma(1/2+it)\zeta(1+2it)}
           \tau_{it}(|j|),\qquad
 \tau_{it}(l)=\sum_{ab=l}(a/b)^{it}.
\]
An absolute convention-dependent constant is immaterial. Thus the coefficients at both signs are equal (even Eisenstein parity). After the actual \(1/\cosh(\pi t)\) Fourier Plancherel weight, \(|\Gamma(1/2+it)|^2=\pi/\cosh(\pi t)\), and the normalized level-one continuous density is a constant times \(dt/|\zeta(1+2it)|^2\). Use the ordinary full-line \(dt/(4\pi)\) convention of Young (8.6), (10.2), absorbing fixed constants in the coefficient normalization; there is no discrete \(T^2\) contribution or exceptional Maaß measure here. The reciprocal zeta is subpower on the line and vanishes at \(t=0\).

## 2. Actual local contractions and multiplier

Use Young (10.6)–(10.9) for the formal continuous Gram pairing. Relative to level one the local block at \(b\mid Q\) is
\[
 (b+1)\begin{pmatrix}1&\alpha_b\\ \alpha_b&1\end{pmatrix},
 \quad \alpha_b=\sqrt b\,\tau_{it}(b)/(b+1).
\]
Indeed (10.6) diagonalizes the two lifts in the plus/minus basis; (10.7) gives the normalized cross, and (10.8) the exact diagonal index \(\prod_{b\mid Q}(b+1)\). The actual shifted Fourier evaluation in (10.9) is zero unless \(v\mid j\) and is \(\sqrt v\,R_t(j/v)\) if so. Thus (10.2) is the contraction of the two evaluation vectors against the inverse tensor Gram on this span with the level-one normalized measure. It is not the inverse Gram of a cuspidal eigenfunction.

For \(b\mid S\), exactly one \(b\) is present in \(M\), none in \(L\). The local vectors, after peeling the other factors, are \((\tau_{it}(b),\sqrt b)\), \((1,0)\). Their signed contraction is exactly
\[
 \frac{\tau_{it}(b)-\sqrt b\,\alpha_b}
 {(b+1)(1-\alpha_b^2)}
 =\frac{\tau_{it}(b)}{(b+1)^2(1-\alpha_b^2)}.
\]
For \(b\mid R\), the two local vectors are \((1,0)\), so the factor is \(1/((b+1)(1-\alpha_b^2))\). At \(b\mid d\), the two valuations may be arbitrary: the two evaluations at valuation \(v\) are \((\tau_{it}(b^v),\,1_{v\ge1}\sqrt b\,\tau_{it}(b^{v-1}))\). Since \(|\tau_{it}(b^v)|\le v+1\), their two possible \(\sqrt b\) factors are bounded by \(b\) and canceled by the level factor \(b+1\). Uniformly \(\alpha_b^2\le4b/(b+1)^2\le8/9\); the product of these inverse denominators and all the ordinary Hecke/digit divisor factors is \(A^{o(1)}\). Consequently the actual continuous pair, with the normalized level-one density left in the measure, is \(O_*(D^{-6})\). This argument allows every valuation of \(k,An\) at \(d\).

At fixed right tuple, \(g,d,k,n\) and the true weights, use the ordinary same-cusp weight-zero Kuznetsov test in \(Z=4\pi\sqrt{|Sk\,An|}/(Q_*w)\), \(Q_*=RS\). The smooth \(w\)-measure on its compact dyad gives a smooth test in \(Z/Z_0\) with bounded normalized derivatives, as in [cuspidal old packets], §1; the arithmetic phase \(e_R(-k\overline{ag})\) is independent of \(w\). At fixed same-sign or opposite-sign input use its own real Kuznetsov transform, and use the same multiplier on every vector in this even induced space. No basis-dependent real test is allowed; signed-index evenness is inherent to the Eisenstein column, not a replacement of the opposite-sign kernel by the same-sign one. For real \(t\) the standard weight-zero transforms of these compact smooth tests are rapidly decaying off the subpower \(t\)-range. For \(Z_0\ll1\) use the real-order normalized Bessel expansions: the \(Z^{\pm2it}\) coefficients are polynomially bounded after the hyperbolic Gamma normalizations, the \(t=0\) limiting difference has at most logarithmic growth, and integration by parts in \(\log Z\) gives the rapid decay for \(|t|\gg1\). In particular the \(t\)-integral of the absolute transform against the above density is \(O_*\!\left(1+Z_0^{-2\theta}\right)\) with \(\theta=7/64\); keeping this weaker exceptional-type enclosure is more than enough. For subpower large \(Z_0\) the original Schwartz and smooth cap bounds give the same subpower convention. One may apply the estimate at fixed \(k,n,g,d\) before summing, so no separability of the digit weights in that sum is needed.

## 3. Genuine scale

Let \(K_0=FD^2\), \(Y_0=HD^2\), \(F=N/B\), \(PG\ll_*F\). On signed dyads \(K,Y\), \(Z_0^2\asymp_*(K/K_0)(Y/Y_0)\). There are \(O_*(K)\) nonzero first indices and \(O_*(H^2\min(1,(1+Y/D^2)/H))\) digit pairs: fixing \(h_1\) confines \(h_2\) to an interval of length \(O(Y/D^2)\). The \(K\) count absorbs the \(K\)-loss since \(1>\theta\); the \(Y\ge D^2\) count absorbs the \(Y\)-loss by the factor \(Y/Y_0\), and below \(D^2\) use \(Y_0^\theta/H\ll_*1\), exact max exponent \(-.109580390625\). There is no \(K=0\) or \(Y=0\) dyad to add. Sum \(d\mid ag\) at divisor-level cost for each actual \(g\), and use \(O_*(D^4)\) for the right prime tuples. The complete continuous part, divided by the original target, is therefore
\[
 O_*\!\left( \frac{BS\,(FD^2)\,H^2\,G\,D^4\,D^{-6}}
                   {N^2D^4/P}\right)
 \ll_* O_*\!\left(\frac{FH^2}{ND^2}\right).
\]
Its exact closed-frame worst exponent is \(-.417240\). This uses the true common front \(BS\) of the \(1/c\) Kuznetsov kernel; no second \(H^2\) is inserted outside the true pair. The finite checker verifies the tensor-local contractions and exact frame. The remaining full-right-new cuspidal source (including auxiliary old packets retaining all four right primes) is not estimated here.

[smooth unit]: first-box-switched-m-unit-smooth-right-w.md
[cuspidal old packets]: first-box-switched-m-unit-same-cusp-old.md
[Young]: https://arxiv.org/pdf/1710.03624
[Checker](check-first-box-switched-m-unit-same-cusp-continuous.py)
