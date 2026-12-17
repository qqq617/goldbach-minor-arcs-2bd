# #478 uncut common mixed-cusp comparison: a small complementary-character family

Use the exact [two-common-column uncut orientation](2026-12-17-478-native-holo-uncut-two-common-columns.md). It starts from the original formal rank-one \(d_{\rm phys}=E=1\), \(\kappa=2\), **unit b, trivial terminal, no auxiliary, original Hecke divisor one** source, on the actual near \(u+v^\sharp<.001000\) and moderate two Hankel dyads. The true prime labels and fixed original dyads are retained. The whole initial raw f sum is restored before the new spectral comparison; no old hard \(q_b\), physical b, X or reduced-conductor selection is transported. In the new comparison keep the main left additive denominator \(p=rs\). The other left denominators and original left \(\gamma\)-unit restoration occurred before this step in that exact orientation. No cut on the new Bessel argument is needed below.

Set \(D=sr'\), exact relative AL divisor of the squarefree level \(L=r t D\). In the final mixed Petersson geometry write \(C=r t f_{\rm new}\), \(c=C\sqrt D\) with actual \(f_{\rm new}\perp D\). This f is **not** the initial uncut cofactor. Consider \(t\nmid f_{\rm new}\), put \(C_0=r f_{\rm new}\), and work where the two **new** arguments at \(C_0\) are units (spelled out below). In the \(C_0\) multiplicative-character expansion retain any at most \(A^{.050000}\) characters fixed independently of both new integer coefficient indices and of entries of the local bilinear matrix. The family may vary with outer labels, \(C_0,t\), Hecke divisors and real modes. This part is strictly small in the native norm. There is no restriction at all on the local **t Kloosterman spectrum**: it is used as one complete bilinear operator. The large complementary character family, f sharing t and the omitted nonunit arguments are not paid by this note.

## 1. Exact common coefficient and mixed Petersson row

For the initial inverse Hecke divisor \(\delta\mid A\), \(\delta\le A^{.010000}\) (the other terms were paid separately at the initial spectral comparison), put \(A_\delta=A/\delta\), \(N_1=\delta Y/\mu\), \(N_2=K/\lambda\). On each actual fixed real mode, the two common arrays \(\alpha_n,\beta_k\) have these natural sizes, with short dyadic pieces and actual arbitrary-power longer tails. They satisfy
\[
          \|\alpha\|_2^2\ll_*N_1pH,\qquad
          \|\beta\|_2^2\ll_*N_2/G.
\]
Indeed the α arithmetic factor is \(\sum_{\ell\ p^*}F(\ell/H)S_p(\ell\bar\delta,-n)\) up to simultaneous reflections. Complete period Parseval costs \(p^2 H\) per full period, since \(\ell\) support has length \(O(H)\ll p\). Its actual smooth dyad can be shorter than p: using \(N_1+p\) is safe, since the **natural** \(N_1\gg p\). The right arithmetic factor is the actual normalized \(\sum_{g\asymp G}\omega_g e_{P_o}(-\varepsilon k/g)\), \(P_o=rr'\), \(|\omega_g|\ll_*\!1/G\), and its g residues are distinct units. Complete period Parseval gives \(O_*(P_o/G)\) per period; for a short piece use \(N_2+P_o\), and \(N_2\gg P_o\) on the genuine physical scales. This uses the same legal real separation as the two common Voronois. Small normalized arch arguments are bounded; longer dual tails use actual fixed high smoothness, or allow arbitrarily tiny power inflation of the natural lengths with independently arbitrarily small errors.

Both AL transforms have the normalized relative \(W_D\), \(D=sr'\), and exact outside-level Hecke \(\lambda(A_\delta)\) remains. Before the final Petersson formula apply its **forward** Hecke multiplication at the left cusp. At a fixed true divisor \(b\mid A_\delta\), restrict the left index to \(n=b x\), giving left Fourier index \(A_b x\), \(A_b=A_\delta/b\). This is the exact Hecke relation on the chosen full spectral outside-level basis; \(A_b\) is unit L. The array \(\alpha_{b x}\) has \(\ell^2\) at most \(\|\alpha\|_2\) and its x-aperture at most the original natural \(N_1\). The divisor b is not the original physical b. Its sum is divisor-level as a true divisor of \(A_\delta\). The relative mixed cusps are inequivalent, so no spectral diagonal enters the mixed Petersson expression. Using the actual exact-divisor calculation [a41933b5](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/a41933b5), the raw moduli and trace factors are
\[
 C=r t f_{\rm new},\quad f_{\rm new}\perp D,\quad c=C\sqrt D,\qquad
 \frac{S_C(A_b x\,\overline D,k)}{c}
             J_1\!\left(\frac{4\pi\sqrt{A_b x k}}c\right).
\]
This follows from the exact normalizer matrix with determinant numerator D and \(D a_0 x_0-C b_0=1\); all local CRT moduli here are **raw** C, not the geodesic \(c\). No extra \(\sqrt D\) remains in the residue sum. The quantitative outer scalar relative to the original \(RA\sqrt{KY/A}\) is
\[
                    \frac{\sqrt{\mu\lambda}}{\delta\sqrt{A p^2 Y K}},
\]
before the actual original physical factor \(A^{-u-v^\sharp}\), which may be bounded above by \(O_*(1)\) here. No use is made of sparse-unit payments on any differently scaled old spectral index.

## 2. Actual character selector and t-residue bilinear norm

Fix the genuine branch \((t,f_{\rm new})=1\) and \((A_b x k,C_0)=1\). The factor \((A_b,C_0)=1\) is fixed when selecting the outer term, while the x and k restrictions are separate; the t argument may be zero modulo t. CRT gives
\[
 S_C(A_b x\,\bar D,k)=
 S_t(A_b x\overline{D C_0},k\bar C_0)\,
 S_{C_0}\!\left(1,A_b x k\,\overline{D t^2}\right).
\]
All inverses belong to their displayed modulus and the first CRT splitting of coefficients supplies the square \(t^2\) at \(C_0\). On unit \(z\bmod C_0\) the exact latter expansion is
\[
 S_{C_0}(1,z)=\frac{1}{\varphi(C_0)}
             \sum_{\psi\bmod C_0}\tau_{C_0}(\psi)^2\,\overline{\psi(z)},\qquad
 \tau_{C_0}(\psi)=\sum_{u\bmod C_0}^{*}\psi(u)e_{C_0}(u).
\]
The identity follows by expanding the two Gauss sums and grouping \(u v=z\). Each coefficient is \(O_*(1)\), including imprimitive characters: primitive Gauss norm is \(\sqrt{\operatorname{cond}\psi}\), and the imprimitive finite formula either annuls the Gauss sum or multiplies that norm by a unit. This is also true at prime powers of \(C_0\). The selected \(\overline{\psi(x)}\) and \(\overline{\psi(k)}\) are separate unit-modulus multipliers on the true support and preserve the relevant sequence norms.

At fixed scalar dyadic apertures \(X_1\) in x and \(X_2\) in k, the exact all-residue matrix \(S_t(B x,E k)\) on \(\mathbb Z/t\) with B,E units has op norm at most \(t\). Indeed it is the composition of two unnormalized additive Fourier transforms, each norm \(\sqrt t\), with inversion permutation on \(t\)-units extended by zero. This retains zero x or k residues at t, with no need for a t-unit restriction there. Use Cauchy only inside each arithmetic residue grouping of the two columns, so the bound is
\[
 t\sqrt{(1+X_1/t)(1+X_2/t)}\,\|\alpha\|_2\,\|\beta\|_2
      \ll_* \sqrt{N_1 N_2}\,\|\alpha\|_2\,\|\beta\|_2 .
\]
Here the exact left norm may use \(\alpha_{b x}\) and a restricted sequence, \(X_1\ll_*N_1\), \(X_2\ll_*N_2\), and the **natural** upper lengths \(N_1,N_2\gg t\). This does not assume the same for a particular short dual dyad. A residue class in an interval of length \(X_i\) contains at most \(O(1+X_i/t)\) integers including both endpoints, so every short branch is covered. The number of allowed ψ choices is used only after this bilinear bound, not for discarding t trace phases.

## 3. Full weight-two Bessel separation and all-f endpoint

At fixed X₁,X₂ and f define \(Z=\sqrt{A_b X_1 X_2}/c\). Put \(u=x/X_1,v=k/X_2\) in the original compact positive dyadic apertures. To separate the **actual** complete \(J_1(4\pi Z\sqrt{uv})\) on them, define on a fixed compact interval
\[
 H_Z(w)=\chi(w)J_1(4\pi Z e^{w/2}),\qquad w=\log u+\log v ,
\]
with fixed \(\chi=1\) on the resulting w-support. If \(Z\le1\), its first two Sobolev norms are \(O(Z)\). If \(Z\ge1\), the actual Bessel function and its first derivative on this compact-variable scale give \(\|H_Z\|_2\ll Z^{-1/2}\), \(\|H_Z'\|_2\ll Z^{1/2}\), from \(J_1,J_1'\ll x^{-1/2}\) at large positive x. Weighted Cauchy in the Fourier parameter now yields \(\|\widehat H_Z\|_1\ll\min(1,Z)\):
\[
 \|\widehat H_Z\|_1\ll\sqrt{Z}\big(\|H_Z\|_2+Z^{-1}\|H'_Z\|_2\big)\ll1
 \quad (Z\ge1),
\]
and use fixed Sobolev weight for \(Z\le1\). Each factor \(u^{i\xi},v^{i\xi}\) has modulus one for all mode sizes; no derivative of the two arithmetic sequences is taken after separation. This preserves the full κ2 Bessel function, not a replaced small-argument piece, and is why the result holds on both sides of \(Z=1\) without any new hard X-masks.

At fixed prime labels and coefficient dyads put \(F_2=\sqrt{A_b X_1 X_2}/(rt\sqrt D)\), so \(Z=F_2/f_{\rm new}\). The sum of the actual \(c^{-1}\min(1,Z)\) over positive integer \(f_{\rm new}\), after only enlarging its nonnegative bound, is
\[
 \ll \frac{1+\log(2+F_2)}{rt\sqrt D}\ll_* S^{-3}.
\]
For \(F_2<1\) this is the convergent \(\sum F_2/f_{\rm new}^2\), and for \(F_2\ge1\) the initial harmonic part and tail \(f_{\rm new}\ge F_2\) give this same bound. For the actual finite f order, first cut the original complete cusp sum at \(f_{\rm new}\le A^B\) with B sufficiently large after the legitimate polynomial dual caps. Its full discarded tail is absolutely \(O(A^{-C})\) for any prescribed fixed C by Weil and the small-argument (J_1), giving \(f_{\rm new}^{-3/2+o(1)}\) before polynomial coefficient sizes. The selected part obeys the stronger \(F_2 f_{\rm new}^{-2+o(1)}\) by the very same estimate, so restoring the displayed positive sum harmlessly includes its tail. No implicit endpoint term survives. This estimate is unrelated to the original high-X proof.

## 4. True normalization and strict exponent

The sequence bilinear factor above is
\(\sqrt{N_1N_2}\sqrt{N_1pH}\sqrt{N_2/G}\).
Multiplying by the original exterior \(\sqrt{\mu\lambda}/(\delta\sqrt{A p^2YK})\), the f factor \(S^{-3}\), and the free \(O(S^4)\) true prime tuple count, gives
\[
 \ll_* A^{.050000}\, S\sqrt{\frac{YK}{\mu\lambda\,A R G}},
       \qquad R=p/H.
\]
Indeed the \(N_1N_2\) product supplies just one \(\delta\) which cancels the true original \(\delta^{-1}\). Summing its divisor choices and the true b choices is subpower. From the real dyads, \(Y K\ll_* (F S^6/H)A^{.001000}\) using \(A^{-u}=zK/(FS^2)\), \(Y\asymp y S^4/(Hz)\), \(z\gtrsim A^{-u}\), and \(u+v^\sharp<.001000\) jointly. Also \(F/G\ll_* A^{.001000}\) and \((\mu\lambda)^{-1/2}\le A^{.001000}\). Thus the exact exponent is at most \(3\sigma-.5+.052000\), whose worst original corner is \(-.005035\). Arbitrarily small technical losses stay below this margin. The remainder includes ordinary unit x,k with a generic complementary character family; the complete t-local operator and two common arrays alone do not control that much larger signed family.

[Finite CRT/operator and exact corner check](check_478_uncut_common_complementary_characters.py).
