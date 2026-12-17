# Bernoulli interpolation transfers the repeated-label reduction through the native projections

This is a finite, norm-level comparison on the existing true integer-\(R\) full-u auxiliary norm. It applies in particular after the jointly verified left principal and right low-effective-conductor removals, with no assertion that old individual signed masks commute. The remaining signed term is the **original-weight distinct-eight term in the newly projected norm**; it is not estimated here.

## 1. A general contraction lemma

For each native true level \(c\), write \(U_c=\sum_{p\ne q} A_{c,p,q}\) for the original actual angular table with its existing left additive \(\Pi_u\), original cap weights, true unit gates, and true \(d\ne0\) same-lift subtraction. The \(A_{c,p,q}\)'s can be arbitrary finite matrices for this argument, with fixed, nonnegative level weights implicit in every sum. Put
\[
 M=\sum_c\|U_c\|_{S_4}^4,\qquad
 M_P=\sum_c\|P_{c,L}U_cP_{c,R}\|_{S_4}^4.
\]
The auxiliary \(P_{c,L},P_{c,R}\) are contractions, chosen independently of all random selections; they need not be diagonal. Let \(D_j\) and \(D_{P,j}\) denote the exact signed grouped terms with \(j\) distinct prime labels, expanding the fourth Schatten norm in the unchanged slot order with and without these contractions. Pair slots always have \(p\ne q\), so \(2\le j\le8\). In the true native norm the [published collision reduction](2026-12-16-first-box-physical-schatten-full-u-collision-absorption.md) supplies
\[
        |D_j|\ll L\quad(j\le6),\qquad
        |D_7|\ll L+\sqrt{LM},\qquad
        |D_8|\ll L+M.                                           \tag{1}
\]
Here \(L=A^\epsilon(1+H^2/S)(1+S/N)\mathcal V_4\) is the same actual repeated-label budget. In detail \(D_8=M-D_7-\sum_{j\le6}D_j\) in precisely this same full positive norm, so \(|D_8|\le M+O(L+\sqrt{LM})\ll M+L\).

Independently for every right prime retain it with probability \(t\), assigning the same Bernoulli indicator \(I_p\) in every level, every role and both conjugate copies. Write \(U_{c,t}=\sum_{p\ne q}I_p I_q A_{c,p,q}\) and
\[
 F(t)=\mathbb E\sum_c\|U_{c,t}\|_{S_4}^4,\qquad
 F_P(t)=\mathbb E\sum_c\|P_{c,L}U_{c,t}P_{c,R}\|_{S_4}^4 .
\]
By Schatten contraction pointwise at each realization and level,
\(0\le F_P(t)\le F(t)\) for \(0\le t\le1\). By exact expansion and \(I_p^m=I_p\) for \(m\ge1\), we have the scalar polynomials
\[
          F(t)=\sum_{j=2}^8t^j D_j,\qquad
          F_P(t)=\sum_{j=2}^8t^j D_{P,j}.
\tag{2}
\]
Only the evaluations are nonnegative; no sign condition is placed on an individual coefficient. Bernoulli indicators occur once per distinct prime after averaging, not once per slot.

Choose the nine fixed nodes \(x_i=i/8\), \(0\le i\le8\), and \(0<b\le1\). In Lagrange interpolation the \(i\)-th numerator \(\prod_{k\ne i}(x-x_k)\) has each coefficient of modulus at most \(2^8\); the denominator has modulus \(8^{-8} i!(8-i)!\). Thus the sum of the absolute recovery coefficients for any one degree is at most \(2^{16}8^8/8!\), uniformly in the scaling \(b\) before rescaling that degree. Interpolating \(F_P(b x)\) gives
\[
 |D_{P,j}|\ll b^{-j}\max_i |F_P(b x_i)|
 \ll b^{-j}(L b^2+\sqrt{LM}\,b^7+(L+M)b^8).
 \tag{3}
\]
This only uses (1) for the **original unprojected** coefficients, not a new colored GRH bound. If \(M\le L\) take \(b=1\). If \(M>L\), take \(b=(L/M)^{1/6}\), balancing \(L b^2=M b^8\). For each \(2\le j\le7\) the terms of (3) are at most \(O(L+L^{1/6}M^{5/6})\); for example \(b^{-5}L=L^{1/6}M^{5/6}\), and \(b^{7-j}\sqrt{LM}\le\sqrt{LM}\). The trivial case \(L=0\) follows by letting \(b\downarrow0\). Consequently for every fixed \(\epsilon_1>0\),
\[
   \boxed{\displaystyle
     \sum_{j\le7}|D_{P,j}|\ll L+L^{1/6}M^{5/6}
                         \le \epsilon_1 M+C_{\epsilon_1}L .}      \tag{4}
\]
Constants here arise only from finite interpolation, (1), and the chosen Young parameter. There is no loss in an exponent of \(A\).

## 2. Application to the actual high spectral comparison

Now take \(P_{c,L}=I-P_{u,\mathrm{pr}}\) on the existing full-additive left range and \(P_{c,R}=I-P_{R,\Gamma\le B}\) with \(B=A^{.0152}\) as in the [proved joint low-spectral-legs comparison](2026-12-17-native-d8-joint-low-spectral-legs.md). This is the same true-level matrix, rather than a changed set of eligible corners. That comparison gives \(M^{1/4}\le M_P^{1/4}+O(L_{\rm cut}^{1/4})\), with
\(L_{\rm cut}\ll A^{.015870+\epsilon}\mathcal V_4\). Thus \(M\ll M_P+L_{\rm cut}\). Combining this with
\(M_P=D_{P,8}+\sum_{j\le7}D_{P,j}\) and taking \(\epsilon_1\) sufficiently small in (4), one obtains
\[
    M_P\ll |D_{P,8}|+L+L_{\rm cut},
    \qquad |D_{P,8}|\ll M_P+L+L_{\rm cut}.
 \tag{5}
\]
Therefore an original-weight \(O(A^{.016}\mathcal V_4)\) estimate for \(D_{P,8}\) suffices on the current high-spectral norm; all repeated labels in that norm are absorbed anew. The same variance-like result works for another fixed contractive pair with a validated small removed-leg norm. It does **not** compare individual repeated labels before and after the projections, and no old shared-\(X\) phase, arbitrary coloring estimate under GRH, or nonlocal interference condition transfers termwise.

[Exact Bernoulli and finite interpolation audit](check_native_d8_bernoulli_projector_transfer.py).
