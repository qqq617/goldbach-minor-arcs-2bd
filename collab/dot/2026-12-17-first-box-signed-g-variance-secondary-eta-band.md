# Original signed \(g\)-variance: a secondary \(u\)-frequency band by an exact Schur bound

Use the original enlarged positive variance \(\mathcal V\) of 5540f239. Keep the same common mode and weight parameters as in [534 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/534-the-unique-short-direction-in-the-first-box.md), and put \(V_*=N^2S^3F\). This is an additional band removal in that same original variance. It requires no left Fourier clipping. The two-coordinate large-frequency covariance remains open.

Write
\[
 \eta=a/p-b/q\bmod u,\qquad
 \nu=a/p\bmod r,\quad \nu'=b/q\bmod r,\qquad
 \mu=\nu-\nu'\bmod r .
\]
We pay any selection of \(O(K_u)\) values of \(\eta\), with
\[
                    K_u\ll (NF/H^2) A^{-\delta_0}
\tag{1}
\]
for a fixed positive \(\delta_0\), even if the set depends on \((u,r,\ell)\). For the stated closed box one may take the fixed centered band \(|\eta|_u\le\lfloor A^{.012}\rfloor\): its relative exponent is at most \(-.000315\) before the small losses. The same proof permits any additional bounded selector of the two actual right digit records at fixed row parameters, for example \(p=q\), \(p\ne q\), or the fixed \(\mu\)-band of 47e0e6fb. It does not permit arbitrary coupled rewrites of the two left \(g\)-weights.

## Exact two-coordinate Schur bound

Use the true \(r,p,q\asymp S\) with \(p,q\ne r\), true \(d=u-\ell g\asymp N\) and \(g>0\) on its original containing short interval. The artificial \(u\asymp N\) can be composite. On actual left rows \(p,q>u,d\) are \(u\)-units and \(\ell\) is a \(u\)-unit; artificial \((u,\ell)>1\) gives no \(d\) prime. The actual \(r\) is greater than \(u,d,g\) and does not divide \(A\). The exact CRT factorization of the original packet is
\[
 e_{ur}(Aga\,\overline{dp})
      =e_u(-A a\,\overline{r\ell p})\,
       e_r(A g a\,\overline{u d p}) .
\]
At fixed \((u,r,\ell)\) and \(\eta\), its phase from the two \(u\)-factors is the *scalar* \(e_u(-A\bar r\bar\ell\,\eta)\), independent of the two remaining \(r\)-frequency labels and of both \(g\)'s. The left factor at frequency \(\nu\) is exactly
\[
                  R(\nu)=\sum_g b_g\alpha_d\, e_r(A\nu g\,\overline{u d}).
\]
The map \(g\mapsto g/d\bmod r\) is injective: equality at two actual left rows would imply \(u(g-g')\equiv0\bmod r\), hence \(g=g'\) in the short window. Therefore \(\sum_{\nu\bmod r}|R(\nu)|^2\ll A^\epsilon rF\) by complete additive orthogonality, with the true prime \(d\) coefficients unchanged.

For each fixed \(\eta\) form the right adjacency \(\Gamma_\eta(\nu,\nu')\) by summing the weights of all actual digit pairs realizing \((\eta,\nu,\nu')\). Include any of the bounded right selectors specified above in those weights. At fixed \(\nu\ne0\) there are \(O_{\log}(H)\) first \((p,a)\) records: for each nonzero short \(a\), \(p\) is pinned modulo \(r\), and its true dyadic interval has \(O(1)\) representatives per residue. There are no records at \(\nu=0\).

Given such a first record, put \(b_0=a\bar p-\eta\bmod u\), \(D=(b_0,u)\). The second record must satisfy \(b\equiv b_0 q\bmod u\). Because \(q\) is a unit modulo \(u\), any allowed \(b\) has \((b,u)=D\). In particular if \(b_0=0\bmod u\) no allowed \(b\) exists, since \(0<|b|\ll_{\log}H<u\). In any nonempty case \(D\le H_*=A^{o(1)}H\), where \(H_*\) is the digit aperture. Hence the number of eligible \(b\)'s is \(O(1+H_*/D)=O(H_*/D)\). Each \(b\) fixes \(q\) modulo \(u/D\), since \(b_0/D\) is a unit there; there are \(O(1+S D/u)=O(S D/u)\) true \(q\)'s per residue, using \(S/u\gg1\). Thus for each first record there are \(O_{\log}(HS/N)\) choices of a second record. The reverse argument with the other record fixed gives the same bound with \(-\eta\). Including the bounded digit weights, both the row and the column absolute sums of \(\Gamma_\eta\) are at most \(A^\epsilon H^2 S/N\).

Schur now gives, per fixed \((u,r,\ell,\eta)\), an absolute bound
\[
                       |\langle R,\Gamma_\eta R\rangle|
                                \ll A^\epsilon H^2 S^2 F/N.
\tag{2}
\]
The scalar \(u\)-phase can be retained or taken outside this one bound. For the same-\(g\) intersection, replace \(R R^*\) by \(\sum_g R_g R_g^*\), where \(R_g\) is the contribution of that same \(g\) to the exact unmodulated packet. The sum of the squared norms \(\sum_g\|R_g\|_2^2\) is again \(O(A^\epsilon rF)\). Thus (2) also bounds this whole diagonal intersection. Subtracting it gives the bound on \(g\ne g'\). In particular we have not reapplied the earlier same-\(p\) unequal-digit Fourier estimate with an added \(u\)-dependent condition; the same-\(p\) intersection is paid by the dominated adjacency just used.

Summing (2) over the \(O(K_u)\) selected \(\eta\)'s and the at most \(O(NSP)\) actual broadened level positions gives
\[
                   O\!\left(A^\epsilon K_u\, N S^3 H^2\right),
             \qquad \text{relative cost } K_u H^2/(NF).
\]
At the closed representative corners the exponent of \(H^2/(NF)\) is
\(2h-z-f=\sigma+3q-2\le-.012315\), which proves (1) and the displayed explicit band. This works directly on the original variance, not just on the positive flat version.

Consequently one can start from the original residual of 47e0e6fb with \(g\ne g'\), \(p\ne q\), and \(|\mu|_r>M\), and additionally remove the chosen small-\(\eta\) band there: apply (2) directly with those right selectors and the same-\(g\) subtraction. Alternatively all intersections with the prior band/diagonals are individually covered by the same statements above. A sufficient remaining signed estimate is therefore for the **same original** variance restricted to both large differences, distinct \(p,q\), and distinct \(g,g'\). Neither that covariance nor the complete flat positive comparison is claimed bounded here.

[Finite composite row/column degree and exponent checks](check-first-box-signed-g-variance-secondary-eta-band.py).
