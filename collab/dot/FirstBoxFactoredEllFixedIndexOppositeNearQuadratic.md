# True opposite-cusp nonquadratic part with a small genuinely nonquadratic conductor factor

In the corrected \(b=1\) signed opposite-cusp return of b8b0453e, with the same full-input Gauss expansion and quadratic argument arithmetic of 8bae2cb9, split the **actual primitive conductor** \(w\) of its geometric character into its coprime local parts \(w=w_Q w_N\). At every prime put the **entire** local prime power of w in \(w_Q\) precisely when the local primitive character has principal square, and put the entire local prime power in \(w_N\) otherwise. The globally quadratic case \(w_N=1\) was already obtained. Here take \(w_N>1\) and use complete smooth dyads \(w_Q\asymp W_Q,\ w_N\asymp W_N,\ h\asymp\Sigma\) for the exact full-input reduced h of b8b0453e. If
\[
                         W_N^3/\Sigma\le A^{.4059},
\]
the signed part is strict under Dirichlet GRH, **including all nonunit inputs and both original signs**. In particular this pays \(W_N\le A^{.1353}\) at all reduced h. It does not assume any bound for a generic short-cofactor or large genuinely nonquadratic conductor, and does not project an inactive \(\mathcal L\)-prime in the corrected geometry.

## 1. The exact local split and signed quadratic-factor average

Write \(\chi=\chi_Q\chi_N\) with both factors primitive on their respective coprime conductors. The \(\chi_Q\) factor is quadratic. At every odd prime therein its conductor is that prime to exponent one. For its 2-primary factor the possible actual exponents are \(0,2,3\), with the true primitive choices (two at exponent 3). If the original 2-primary character instead has nonprincipal square, keep **its whole actual conductor** on the \(w_N\) side; no reduction of its power or a hybrid 2-part is imposed. In the original primitive Gauss normalization CRT gives exactly
\[
 \frac{\tau_w(\chi)^2}{w\varphi(w)}=
 \frac{\tau_{w_Q}(\chi_Q)^2}{w_Q\varphi(w_Q)}
 \frac{\tau_{w_N}(\chi_N)^2}{w_N\varphi(w_N)}
                      \chi_Q(w_N)^2\chi_N(w_Q)^2.
\]
The \(\chi_Q(w_N)^2\) factor is one on the actual coprime support. The \(\chi_N(w_Q)^2\) stays inside the signed \(w_Q\)-average; it is also zero for a nonunit \(w_Q\). The full nonunit input \(g_0,g_1\) expansion of b8b0453e retains \(g=(g_0,g_1)\), \(g_0=g a,g_1=g b_1\), \(D_0=[g_0,g_1]\), \(s=D_0h\), exact Möbius factors, original signs, and the original external \(\mathcal L^{-1/2}\). The factor \(\chi^2(h)\) splits into the true \(w_Q\)-unit gate on h and the fixed \(\chi_N^2(h)\). All reduced argument character factors at \(w_N\) are kept fixed.

Using \(\tau_{w_Q}(\chi_Q)^2=w_Q\chi_Q(-1)\), the argument of \(\chi_Q\) is precisely
\[
   Z_q=-\varsigma\mathcal L A' n'R/g^2
\]
as in 8bae2cb9. Here the original fixed argument was \(A'\overline{\mathcal L}\) on the integer Kloosterman side; its reduced character contributes \(\chi_Q(\mathcal L)\). The two exact cofactor character factors supply \(\chi_Q(a b_1)\). Thus this exact numerator is nonzero and has valuation **one** at every retained \(p\mid\mathcal L\), regardless of sign. Fix actual \(w_N,\chi_N\), n', R, h and both divisors. Fix the true \(2^\eta\) part of \(w_Q\) and write its odd part \(w_{Q,o}\). The signed \(w_Q\)-sum is now weighted, up to its fixed 2-part scalar, by
\[
                   (Z_q/w_{Q,o})\,\chi_N(w_{Q,o})^2 .
\]
It is a nonprincipal Dirichlet character on the **odd** \(w_{Q,o}\) variable. Indeed at every retained p the Kronecker character has a nontrivial p-part, whereas \(w_N\) is prime to \(\mathcal L\) because \(w\mid v\) and \((v,\mathcal L)=1\). So \(\chi_N^2\) cannot remove the p-part, with either original sign or with any fixed 2-primary component. Keep both odd residue classes; there is no restriction to a selected class chosen by the sign of the primitive character. For \(\eta>0\) the true splitting requires \(w_N\) odd, and the extra \(\chi_N(2^\eta)^2\) is a fixed unit scalar. For \(\eta=0\) the possible large nonquadratic 2-component remains entirely at \(w_N\).

The overlap \(\varphi((w,D_0))/(w,D_0)\) splits as the product of the two actual corresponding w-parts by coprimality. On \(w_Q\) expand its odd part exactly into a sum over \(e\mid\operatorname{rad}(D_0),\,e\mid w_{Q,o}\) with coefficient \(\mu(e)/e\); the \(w_N\) part is fixed and bounded. All the h-dependent Euler factors from the original \(D_0h\) cofactor remain fixed. The exact \(w_Q\)-unit gates on h, the original \(v\)-unit gate at \(\mathcal L\), and the coprimality with \(w_N\) stay as true zeros or fixed Euler exclusions. The reduced input unit conditions are intrinsic to the nonzero character product, including any overlap of \(g_i,D_0\) with w. They are not replaced by \((D_0,w)=1\).

Use the same compact log separation of the original \(\phi\), now with \(w_Q/W_Q\) and \(w_N/W_N\) separate, so the \(w_Q\) dyad carries just one common smooth log power per mode. Smooth Dirichlet GRH for the above nonprincipal character on the true odd squarefree \(w_{Q,o}\), with exact \(e\mid w_{Q,o}\), costs \(\ll_*(W_Q/e)^{1/2}\). The Euler proof is identical to the one in 8bae2cb9, with the additional **fixed** \(\chi_N^2\)-twist and actual coprimality with \(w_N\): use its possibly imprimitive L-function and the finite unit-removed Euler factors. The \(1/\varphi(w_Q)\) and its \(1/e\) overlap weights give \(\ll_*W_Q^{-1/2}\) after summing e. Bounded \(W_Q\), including 1, obeys that bound by direct truncation. No GRH is simultaneously applied to the n-sum or to any arbitrary \(w_Q\)-dependent right packet.

## 2. The unchanged n/right/gcd ledger and corridor

Take absolute values of the remaining normalized \(\tau_{w_N}(\chi_N)^2/(w_N\varphi(w_N))\), of size \(\ll_*1/W_N\). There are at most \(O(W_N^2)\) actual \((w_N,\chi_N)\) in the dyad, even when the entire nonquadratic 2-power is retained; no smaller cardinality or independent density is assumed. This leaves the factor \(W_N\) multiplying the signed \(W_Q^{-1/2}\). Use the original \(a_1=(g_1,R)\), \(d_1=g_1/a_1\), true n-count \(J_*/d_1\), right \(\ell^1\) length \(\sqrt{Y/a_1}\), and weight \(\Sigma^{-1}\) from the whole reduced h-dyad. The bound per true tags is
\[
    \ll_* \frac{J_*\sqrt Y\,\|g_\mathcal L\|_2}
        {\sqrt{\mathcal L}\,\Sigma\,a b_1\,d_1\sqrt{a_1}}\,
                                    \frac{W_N}{\sqrt{W_Q}} .
\]
Since \(W_QW_ND_0\Sigma\asymp V\), \(V\) the actual whole integer modulus aperture of b8b0453e, \(W_N/\sqrt{W_Q}=W_N^{3/2}\sqrt{D_0\Sigma/V}\) up to fixed constants. Also \(D_0/g_1=a\) and \(d_1\sqrt{a_1}\ge\sqrt{g_1}\), so the final exact gcd price is bounded by \(1/(\sqrt a b_1)\). Sum with divisor multiplicity at \(g_0,g\) and \(a_1\mid g_1\), and harmonic b_1. The result is the same actual correlated factor of 8bae2cb9 multiplied by \(W_N^{3/2}\Sigma^{-1/2}\). In particular
\[
  J_*\sqrt{Y/(\mathcal L V)}
        \ll_*\frac{J\sqrt T}{\sqrt{N\mathcal L}}\,
                        (D_Av_n)^{-1/2}D_X^{-1}
\]
with the true cancellation of \(v_k\); true synthetic \(D_X\)-summation is separately summable. Against \(C^2(SK)^2\) this is at most
\[
         A^{-.208515+\varepsilon}\,W_N^{3/2}\Sigma^{-1/2}
             \ll A^{-.005565+\varepsilon}
\]
on the named corridor. The positive margin is .000165. This is a cut of complete original local-conductor factor dyads in the actual expanded linear geometry; it does not impose a fake selection on the old positive square, and does not pay a character with larger genuinely nonquadratic factor outside this corridor.

[CRT local factors, retained-prime character and exact corridor checker](check_first_box_ell_fixed_index_opposite_nearquadratic.js).
