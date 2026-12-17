# Actual Type I inverse-row strip: distinct integer denominators and nonzero rational difference

Status: additional **sufficient-condition** cleanup on the smooth-long \(U=Z\) comparison in 4c805874. The resulting fully mixed signed term is not estimated. These removals take place in a right Gram upper bound, not by deleting arbitrary signed terms of the original linear variance or termwise omissions from the old \(|P_\mu|^2\).

## 1. Full-right Parseval, then the real Newton inequality

Use exactly the \(\rho,R,u,\ell,\delta,x_u\) chart and common mode coefficients from 4c805874, with \(\rho=(g,r)\), \(R\asymp V/\rho\), \(x_u=-A/(\ell\delta\rho)\bmod u\). Write
\[
 Z_s(x_R)=\sum_{0<|h|\ll H} b_{s,h}\,e_{uR}(x h\bar s),\qquad
 T=\sum_{\substack{s\asymp V\\(s,uR)=1}} Z_s .
\]
Extend \(b_{s,h}\) by zero in \(h\) outside the common cap, and extend \(Z_s\) by zero when \(s\) is not permitted (including the unit gates). Original common-mode coefficients are bounded, may depend on fixed \(R,\delta\), and retain the previously required commonness in \(u,\ell,g\). The representative at \(R\) runs over a **full** additive residue system in the Parseval identity, even though physical left samples are units.

For the original \(P_\mu\) in that chart,
\[
 \sum_{\mu\ne0}|P_\mu|^2
 \le \frac1R\sum_{x_R\bmod R}|T|^4
 \le \frac2R\sum_{x_R\bmod R}[(\Re T)^4+(\Im T)^4].                 \tag{1}
\]
This is a new upper bound for the original nonzero-\(\mu\) right norm and does not assert separate positivity for any signed repeated-denominator mask in it. In each of the two real tables, replace \(b_{s,h}\) by
\((b_{s,h}+\overline{b_{s,-h}})/2\) or
\((b_{s,h}-\overline{b_{s,-h}})/(2i)\). They satisfy \(b_{s,-h}=\overline{b_{s,h}}\) and keep the original bounds and fixed-mode dependence. Work with either real table below. Put \(B=\sum_s Z_s^2\), and \(E_4=\sum_{s_1,s_2,s_3,s_4\ {\rm distinct}}Z_{s_1}Z_{s_2}Z_{s_3}Z_{s_4}\), over ordered labels. The real pointwise identity and inequality are those of #584 §3:
\[
 E_4=T^4-6T^2B+3B^2+8T\sum_s Z_s^3-6\sum_s Z_s^4,\qquad
 T^4\le 2E_4+126 B^2.                                             \tag{2}
\]
Indeed \(|T^4-E_4|\le10T^2B+13B^2\le T^4/2+63B^2\). The real factor is exact, including when coefficients before symmetrization have unequal signs or signed Fourier modes.

## 2. Integer denominators may repeat or have common factors in the B² error

Expand \(B^2\) as two squared absolute values. For its denominators \(s,t\) and the two short differences \(i,j\), a full \(x_R\) average gives precisely \(R\mid it+js\), since permitted \(s,t\) are units at \(R\). The average has unit magnitude on a surviving term, not an extra factor \(R\). At fixed \((i,j)\) the two original short pairs have \(O(H^2)\) choices. If \(it+js=0\), the solutions for fixed \(s,t\) are integer multiples of \((s/(s,t),-t/(s,t))\), so there are \(O(1+H(s,t)/V)\). Thus per \(R\) their total is \(O_*(V^2H^2)\), using \(\sum_{s,t\asymp V}(s,t)\ll V^2\log(2V)\). It includes \(s=t\), \(i=0\), and \(j=0\). For \(it+js\ne0\), first fix \(s,t,i,j\) and their lifted digits: possible \(R\asymp V/\rho\) are divisors of a nonzero polynomial-height integer, even for composite \(R\). This part costs \(O_*(V^2H^4)\) across all \(R\). True \(u,\ell\) rows have \(O(NP)\) choices per \(R\); original bounded masks can only suppress the count on this absolute upper side. It follows that
\[
 \sum_{R,u,\ell} \frac1R\sum_{x_R} B^2
   \ll_* \frac{NP V^3H^2}{\rho}\left(1+\frac{\rho H^2}{V}\right).
                                                                    \tag{3}
\]
After Cauchy with actual left norm (4) of 4c805874 and division by \(N^2V^3\), (3) costs
\[
 \frac{H}{\sqrt{VF}\rho^2}
       + \frac{H^2}{V\sqrt F\,\rho^{3/2}},\qquad F=N/P.              \tag{4}
\]
Over the same independent enclosing frame \(q\in[.5624,.5625]\), \(n\in[.28995,.29005]\), \(p\in[.262265,.26306]\), \(\sigma=q-p,\ f=n-p,\ h=2q+f-1,\ 0\le w=\log_A\rho\le f\), the exact maxima in (4) are \(-.011225\) and \(-.0085575\). Apply the original outer sample factor \(N\sqrt V/\rho\) and sum over \(\rho\) harmonically, not by reopening a \(\rho\)-dependent signed mask. The already paid raw \(u\mid r\) and actual \(\mu=0\) in \(W_\rho\) are unchanged.

## 3. Simultaneous four distinct s and four distinct local λ

Use independent uniform four-color assignments to integer \(s\) (or their original unique integer labels after divisor-level grouping). For any ordered four-tuple,
\[
 \mathbf1_{s_1,s_2,s_3,s_4\ {\rm distinct}}
 =4^4\,\mathbf E_{\mathrm{color}}\prod_{i=1}^4\mathbf1_{\operatorname{color}(s_i)=i}.
\]
The coloring is frozen before estimating a mode; each color subtable satisfies the same pointwise/commonness bounds, and the constants are uniform in the assignment. For each color \(i\) use \(A_i(\lambda)=\widetilde L_{i,\lambda}\) defined by (2) of 4c805874, retaining the exact representatives and wraps. Its row mass \(F_i=\sum_\lambda |A_i(\lambda)|^2\) satisfies
\(\sum_{R,u,\ell}F_i^2\ll_*NP V^3H^2/\rho\), by the already audited estimates with an arbitrary bounded coefficient restriction to that color.

Each \(T_i\) is real pointwise, so in opening \(\prod_i T_i\) one may conjugate the second and third factors. Full \(x_R\) then imposes \(\lambda_1-\lambda_2-\lambda_3+\lambda_4=0\bmod R\). If two labels of opposite signs coincide, the complementary two must also coincide, and the sum of absolute color-aggregated products is at most \(\prod_i\sqrt{F_i}\) by two Cauchy inequalities. If two same-sign labels coincide at \(a\), the others \(b,b'\) satisfy \(b+b'=2a\bmod R\): at fixed \(a\), Cauchy in \(b\) gives the product of their two norms because \(b\mapsto2a-b\) is always a permutation. Cauchy for the two coinciding slots then gives \(\prod_i\sqrt{F_i}\) again. This works without inverting \(2\), even for even composite \(R\). An exact partition by the first repeated pair bounds their union by six such quantities, even with additional restrictions on the four *local residues*. Finally Hölder on \((R,u,\ell)\) gives the right mass \(NP V^3H^2/\rho\). In particular the whole \(\mu=0\) contribution of the **new** colored \(E_4\) expansion has \(\lambda_1=\lambda_2,\lambda_3=\lambda_4\) and is paid by this argument; it is not being confused with the old actual \(\mu=0\) term of \(W_\rho\).

## 4. Exact rational zero in the remaining fully mixed term

An independent counting consequence of #573 §1 is
\[
 \#\{(s_i,h_i)_{1\le i\le4}:s_i\asymp V,\;0<|h_i|\ll H,\;
 h_1/s_1-h_2/s_2-h_3/s_3+h_4/s_4=0\}\ll_*(VH)^2.                   \tag{5}
\]
This is an exact equality of rational numbers, not equality merely modulo \(u\) or \(R\). To prove it take the **unweighted full** single table with all integer \(s\) in an enclosing fixed dyadic interval and all nonzero signed \(h\) in an enclosing cap. No divisor truncation is needed in #573; thus it majorizes every actual truncated, colored, composite-denominator label table by a nonnegative count. Let \(C_*=V^{20}\) (for sufficiently large \(V\)), and average over primes \(C_*/2<c\le C_*\). They exceed all \(s\) and the height \(O(HV^3)\) of every possible numerator in (5), so no nonzero rational difference wraps to zero. Full additive orthogonality gives
\[
 c\cdot\#\text{ in (5)}=\sum_{x\bmod c}|T_*(c,x)|^4.
\]
For \(x\ne0\) the sum over these primes is bounded by the #573 estimate over all \(c\le C_*\) and all unit \(x\) with \(m=2\), namely
\(\ll_\epsilon V^{2\epsilon}(C_*^2+O(V^3H))(VH)^2\). The \(x=0\) terms cost \(O(C_*(VH)^4)\) trivially. Since \(\sum_{C_*/2<c\le C_*,\;c\ {\rm prime}}c\gg C_*^2/\log C_*\), dividing proves (5) with arbitrary small power loss. If smoothing truncation scales are fixed multiples or small logarithmic powers, enlarge the enclosing cap first; \(H\ll V\) has fixed power slack. This argument uses no assertion about prime labels in the original rows; the primes here only form an artificial testing family.

In the actual signed expansion, count the exact-zero subset by (5) at each \(R,u,\ell\), with bounded coefficients, dropping the \(\lambda\) and short-strip unit gates only on this absolute count. Its total is \(O_*(NP V^3H^2/\rho)\) and has the same normalized budget as the per-color repeated-residue terms.

Thus a **new sufficient condition** for the same short-strip proof is an upper bound on the real part of the sum after all four denominators are distinct, all four actual local residues are distinct, and the rational difference in (5) is nonzero, with the true short \(x_u=-A/(\ell\delta\rho)\) and original mode weights. Equivalently use the stated uniform colored mode version, which is sufficient after taking the above expectation. The required bound may allow a fixed loss of up to \(A^\gamma\) against \(NP V^3H^2/\rho\) for any fixed \(\gamma<.02245\) (with its square root in Cauchy and all other losses inside the remaining margin). No estimate for this generic signed term follows from the reductions.

Finite checker: `python -B collab/dot/check_first_box_vaughan_type_i_distinct_denominators.py`; 240 Newton comparisons, 625 exact color identities, 84 cyclic pair norms, 23,409 composite locks, 331,776 rational congruence comparisons, and 16 rational exponent corners.
