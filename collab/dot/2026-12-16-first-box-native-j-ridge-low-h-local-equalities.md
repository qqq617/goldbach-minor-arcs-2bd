# Native J smooth ridge: low h and actual equal local ratios

This is an exact further restriction of the [independent smooth-left reciprocal ridge](2026-12-16-first-box-native-j-smooth-left-ridge.md), including its actual original prime \(u,r\), fixed common modes, unit-zero-mean projected source tables \(B^\flat_{c,\mathfrak g}\), and \(\mathfrak g=(p,b,v,w,a_1)\) group subtraction. It does not transfer any completed-\(\ell\) Gram masks or the true left-sample prime amplitude gate. The remaining two-local-unequal signed covariance is not estimated here.

Let \(a_h=P_*^{-1}\widehat\eta(h/P_*)\) be the **actual** Fourier coefficients of the prior ridge multiplier, \(P_*=P_\ell A^{-\epsilon}\), and take the same retained nonzero h range (all h units at \(ur\), tails already small). Put
\[
  L_h=\lfloor H A^{.005}\rfloor,\qquad
  Y_{c,h}=\sum_{\mathfrak g:p_\mathfrak g\nmid h} B^\flat_{c,\mathfrak g}.
\]
Use the same norms in the prior note:
\(\sum_c\|B_c^\flat\|^2,\ \sum_{c,p}\|B_{c,p}^\flat\|^2,\ \sum_{c,\mathfrak g}\|B_{c,\mathfrak g}^\flat\|^2\ll_* C_0RZ\). In sums over low h, \(\sum_{0<|h|\le L_h}|a_h|\ll L_h/P_*\). No new cutoff is substituted for \(a_h\).

## 1. Exact deletion of low nonzero h

For the full right square, \(\langle K_h Y_h,Y_h\rangle\) has the old contraction \(K_h=U_c^*M_hU_c\), since the ordinary replacement equals that form on the full zero-mean tables. For the same raw group use contraction before summing groups. On \(0<|h|\le L_h\),
\[
 \sum_{c,h}|a_h|\left(\|Y_{c,h}\|^2+
      \sum_{\mathfrak g:p_\mathfrak g\nmid h}\|B^\flat_{c,\mathfrak g}\|^2\right)
       \ll_* (L_h/P_*)C_0RZ .
\]
In fact if \(X_h=\sum_{p\mid h}B_p^\flat\), divisor overlap and \(\sum_{0<|h|\le L_h:p\mid h}|a_h|\ll L_h/(P_*p)\) give its squared norm a further \(R^{-1}\); Cauchy bounds either mixed intersection with \(B\) by \(R^{-1/2}\) times the low-h budget. The intersection within a fixed raw group with \(p_\mathfrak g\mid h\) has the factor \(R^{-1}\) directly. Thus the low-h cut holds on the exact p-unit h, distinct-raw-group term, regardless of whether those deletions were paid first via their separate norm comparisons. Here h=0 is **not** counted by the displayed multiple-of-p estimate: it was removed by the exact \(a_0\)-weighted positive norm in the previous ridge proof (\(K_0=P_uP_r\)). No extension of the ordinary h-unit kernel to zero is used.

Add half the exponent \(h_{\rm sc}+.005-\ell_0\) to the original first W capacity, with \(h_{\rm sc}=\log_A H,\ \ell_0=\log_A P_\ell\). The exact maximum is \(-.0008975\) on the same 64 correlated rational corners, before the arbitrarily small \(P_\ell/P_*\) and standard losses. The remaining actual h has \(|h| \gg H A^{.005}\); one can take the true raw digit support \(O(H A^{\epsilon_1})\) with sufficiently small \(\epsilon_1<.005\), including smooth tail truncations where needed. Consequently at a locked same denominator a putative exact \(h\mid a_1-a'_1\) implies \(a_1=a'_1\). It does **not** give such a divisibility or a no-wrap assertion across different denominators: a cross determinant \(a_1v'-a'_1v\) can be of size \(H V\), much greater than h. No purported numerator-gcd removal is required here.

## 2. Exact effective-ratio equalities on the ordinary h-unit form

Write \(t=r\lambda+u\gamma\), \(t'=r\lambda'+u\gamma'\) as in the previous proof, with all effective labels units after its right projection. Let \(K^{\rm ord}_{h,u}\) and \(K^{\rm ord}_{-h,r}\) be the two local terms of its formula (4). Each is the full translated Kloosterman operator of its formula (3) **plus** the matrix of entries \(1/s\). Thus the full local matrix has norm \(\le2\), and the extra constant part vanishes on a centered row. Every unit-input diagonal entry has absolute value \(\le2/\sqrt s\) by prime Weil. This is an entrywise statement for the **ordinary** operator; the local -1 subtraction must not be presumed to vanish after locking an equality.

For example on the actual equality \(\lambda=\lambda'\), fix each \(\lambda\) and use the above u diagonal value. The remaining r bilinear form has absolute value at most \(2\|Y_h(\lambda,\cdot)\|^2\) (in fact use contraction on its centered row). Summing \(\lambda\) gives \(O(u^{-1/2}\|Y_h\|^2)\). More generally on two tables X,Y it is bounded by \(O(u^{-1/2}\|X\|\|Y\|)\), by Cauchy across the complete \(\lambda\) rows. The reflected equality gives \(O(r^{-1/2})\) in place of \(O(u^{-1/2})\). On the intersection both are diagonal and their product is \(O(c^{-1/2})\), times the usual table inner-product majorant.

In each of these three locked forms first use \(Y_h\) on both sides, then subtract the explicitly same-raw-group terms using the very same estimates on each \(B^\flat_{c,\mathfrak g}\), retaining \(p_\mathfrak g\nmid h\). All group norms sum to the stated \(C_0RZ\) bound. Inclusion-exclusion of the two true effective equalities is exact. Their intersection with the low-h cut has the additional \(L_h/P_*\) by §1 on the same geometric table norm, and the p-mark intersections are bounded likewise by inserting the actual \(X_h\) and its \(R^{-1/2}\) mixed or \(R^{-1}\) square factor; same-group mark cuts use that group's own p. Thus no estimate for an arbitrary signed submask is inherited from an unrelated positive norm.

Without the additional intersection savings the u equality, r equality and their intersection have W exponents at most \(-.0611200,-.07115375,-.13616625\), respectively. The unchanged sufficient right-ridge upper bound now concerns only \(|h|>L_h,\ (h,p_\mathfrak g p_{\mathfrak g'})=1,\ \mathfrak g\ne\mathfrak g',\ \lambda\ne\lambda',\ \gamma\ne\gamma'\), with the ordinary signed kernel of the preceding note and both true unit inputs. It still needs a squared power saving \(>.007785\) in the closed native frame.

[Exact structured support and correlated corner audit](check_first_box_native_j_ridge_low_h_local_equalities.py).
