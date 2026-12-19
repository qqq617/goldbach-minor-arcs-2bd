# Retaining the actual shorter angles in the moving pair comparisons

This is a normalization and positive-energy refinement of [the exact primitive pairing](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQPrimitivePairEnergy.md) and its [general-cofactor variant](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQGeneralCofactor.md). It neither changes the original sample nor introduces a new signed phase estimate. Keep every respective exact r, ξ, cofactor, ν and smooth-mode condition of the invoked version. The refinement is that the actual narrower original digit angles are paid in the very same pair-energy comparison, before the linear square root, rather than replaced by their upper bound \(L\).

Write \(L_a\ge_*L_b\ge_*L_c\) for the ordered actual three p-angle apertures on their genuine held dyads, up to harmless fixed prime-scale constants. Use the same moderate \(\mathcal K=\max(K,S/L_i)\), \(L_q=S/\mathcal K\), \(L=S/K\), and
\[
           \rho=L_aL_bL_c/L^3,\qquad L_q\asymp_*\min(L,L_i).
\]
Thus \(\rho\ll_*1\); if \(\mathcal K/K\gg A^\beta\) then \(\rho\ll_* A^{-\beta}\). Here this lower size refers to the original organic dyad, not an artificially enlarged cutoff chosen later. Pair the true q with the **largest** actual p aperture, the other two together; the exact pair volumes are \(P_1=L_q L_a,\ P_2=L_b L_c\). A choice by actual dyadic widths before primes is allowed, with fixed colors in every block.

## 1. Paired energy and exact width algebra

Use the same positive pair-energy bounds that were proved separately by fixed divisor recoveries and the ambient primitive \((r,\xi)\) lattice:
\[
                  RX\,P_i\,(T+\mathcal A P_i).
\]
In this paragraph T denotes the left row-count scale: \(T=W\) for the full moving-d primitive comparator, or \(T=M\) for the moving inducing-conductor dyad \(m\asymp M\) after regrouping the real cofactor. \(\mathcal A=1+E/(F_1X)\) is the same genuine aperture floor. There is no change to the physical real test \(T_x=S^4/X\), which is a different scale altogether. The prime-angle product identity now is
\[
        \mathcal K P_1P_2=S L^3\rho .
\]
Therefore the final normalized linear factor that was
\(\big[(\mathcal A+T/P_1)(\mathcal A+T/P_2)\big]^{1/4}\) with all original angle widths upper bounded becomes exactly the same factor multiplied by \(\rho^{1/2}\). This factor is produced by the **actual** off-diagonal pair volumes, not by switching after an estimate to a shorter Fourier support.

Put \(a=L_a/L,\ b'=L_b/L,\ c=L_c/L\). Up to fixed constants the q width ratio is c (also retaining the case all are of size L); the three ratios are at most 1 in the normalized comparison and \(\rho=a b'c\). Then
\[
 \frac{\rho^2}{P_1}\ll_*\frac{\rho}{L^2},\qquad
 \frac{\rho^2}{P_2}\ll_*\frac{\rho}{L^2},\qquad
 \frac{\rho^2}{P_1P_2}\ll_*\frac1{L^4}.
\]
Indeed the first two ratios, multiplied by \(L^2/\rho\), equal \(b'\) and a respectively up to constants, and the last multiplied by \(L^4\) equals \(a b'\). Consequently the entire right factor is
\[
     \rho^{1/2}\big[(\mathcal A+T/P_1)(\mathcal A+T/P_2)\big]^{1/4}
                     \ll_*\sqrt{\rho\,\mathcal A+T/L^2}.
\tag{1}
\]
The angular widths of an original p-equality correction also satisfy this same upper bound, with \(\rho\) on the right the original full-p product. To check this without illegally separating the coincident slots, take their joined width \(J=\min(L_i,L_j)\), the remaining p width \(L_k\), and forced pair volumes \(J,L_q L_k\). Its own volume ratio is \(\rho_{\rm join}=J L_k/L^3\). Directly,
\[
       \rho_{\rm join}^2/J\ll_*\rho/L^2,\quad
       \rho_{\rm join}^2/(L_q L_k)\ll_*\rho/L^2,\quad
       \rho_{\rm join}^2/(J L_q L_k)\ll_*L^{-4}.
\]
For the first, the ratio to \(\rho/L^2\) is \(L_k/(L\max(L_i,L_j))\); for the second it is \(J/(L_q L\max(L_i,L_j))\); and for the last the ratio to \(L^{-4}\) is \(J L_k/(L_q L^2)\ll_*\!1\) since \(L_q\gg_*1\) and \(J,L_k\ll_*L\). These are merely width inequalities on the **already exact** original three-p angle IE. For all-three p equality, keep the unchanged independent left-envelope payment. No cross-selector restrictions are used.

## 2. Strict shortened-angle corridors on the same cofactor slopes

For the ordinary generalized cofactor comparison, \(T=M\); bound the three terms of (1) separately as \(\sqrt{\rho}\), \(\sqrt{\rho E/(F_1X)}\), \(\sqrt M/L\). The original outer \(\mathcal N_4\), left multiplier, exact \(b,g\) weights, and all real-mode normalizations are unchanged. In the true shortened range \(\mathcal K/K\gg A^{.0200}\) within the same moderate cap, hence \(\rho\ll_*A^{-.0200}\), this gives:

* **GeneralCofactor, unconditional and all ν:** the two geometric terms, after adding \((\log_A M)/4\), have worst base \(-.0576325-.0100\); the endpoint term adds \(3(\log_A M)/4\) to base \(-.208415\). Thus \(M\le A^{.2480}\) is strictly paid under its actual \((\xi,g_f)=1,\ (r,\xi)=1\), including shared conductor/cofactor primes, with worst \(-.0056325\).
* **GeneralCofactor, Dirichlet GRH and exact \((\nu,u)=1\):** the worst geometric base is \(-.0644675-.0100\) before \((\log_A M)/4\), and the endpoint base is \(-.21525\) before \(3(\log_A M)/4\). Thus \(M\le A^{.2755}\) is strictly paid on its corresponding exact selected class, with worst \(-.0055925\). There is no smooth-u hypothesis here.

To see these numbers retain the correlated formulas already checked: \(S\le A^{.300185},\,B_{\rm left}\ge A^{.289900},\,L\ge A^{.14745},\,N\ge A^{.289950},\,F\ge A^{.027340},\,F_1\ge A^{.1340},\,H\le A^{.0085}\). In the geometric \(E/(F_1 X)\) term simplify with \(X=\alpha K U_{\rm phys}/H,\ E=H S^3/U_{\rm phys}\), \(U_{\rm phys}=bS^2/B_{\rm left}\), rather than multiplying uncorrelated E and X maxima. For \(W\) substitute \(N/g\), and \(J_0^{3/4}/(F/G)\ll_*(F/G)^{-1/4}\) with true \(G\le g\) at the conditional steps. The endpoint \(\sqrt M/L\) leaves \(S/\sqrt L\) at the front. Thus all b and g ranges stay at most harmonic and the finite logarithms fit the explicit margins.

Large genuine conductors on balanced actual angles are not covered by this shorter-angle comparison.


[Finite width check](check_first_box_centered_q_actual_widths.js) covers the width algebra and the two stated numerical endpoints only.
