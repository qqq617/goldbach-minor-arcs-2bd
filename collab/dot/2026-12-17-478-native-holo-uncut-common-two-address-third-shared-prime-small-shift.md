# #478 corrected high third frequency: shifted shared-prime modifier at small overlap conductor

Continue the [genuine shared-prime full CRT identity (2)](2026-12-17-478-native-holo-uncut-common-two-address-third-shared-prime-reduced-modifier.md), with its original weight two, unit physical b, formal physical d=E=1, trivial original Hecke divisor/no auxiliary/terminal, balanced smooth dyads, h/shifted ℓ/ν nonzero, and neutral-unmarked Θ. Use that note's actual split \(c=c_Rc_E\), \(u\mid c_R\), and \(J_1=uJ_2\). Here define
\[
       r_R=c_R/(c_R,\ell A_e),\qquad w=r_R/(r_R,u).
\]
Treat the genuinely displaced case \(w>1\), which is equivalent to the failure of \(c_R/u\mid\ell A_e\). We prove the earlier eight scale scopes for the full spectral sum if \(w\le A^{.000200}\), without a ν- or A-unit gate. The larger \(w\) case and highest scale combinations remain open. Variables \(w,r_R\) are divisor slices of the actual numerator coefficient; the sign and full real source are unchanged.

## 1. Exact displaced modifier on canonical arithmetic cusp classes

Fix \(r_R,w\), keeping their mask on original Θ. In the notation of the full CRT identity put \(F=J_1\overline{c_E k_0}\pmod{c_R}\). The shifted local term there is
\[
 e_{r_R}\big(B_R\bar y^2(1-F\bar y)^{-1}\big),\qquad
 B_R=-\frac{\ell A_e}{(c_R,\ell A_e)}
                    \overline{c_E^3 k_0t_1t_2}\pmod{r_R}.
\]
It is still the actual local modifier. The arithmetic identity is that \(F\bar y\bmod r_R\) depends only on \(J_2/y\bmod w\): \(r_R\mid u w\), so multiplication by u makes this reduction legitimate. At every prime of \(r_R\), \(u\) is divisible by that prime (by the definition of \(c_R\)), hence \(1-F\bar y\) is a genuine unit. We never discard this unit modifier or pretend it is 1. If the left Kloosterman index is negative, first use \(y\mapsto-y\), equivalently switch \(F\mapsto-F\) for this local formula, and allow the corresponding negative sign on the right Fourier index. All cusp classes below remain exhaustive after this sign change.

Open the true k₀ unit gate by \(d_{k_0}\mid k_0\) as in the divisible proof. The partial-prime \(J_2\) unit gate (primes of \(c_R/u\)) is opened by \(i\mid\operatorname{rad}(c_R/u)\) **only at primes not in w**. At primes of w keep \(J_2\) a unit, to be enforced geometrically. Then \((d_{k_0}i,w)=1\), and at the physical raw modulus write
\[
 R=D c_E^2,\quad W=s t_2c_Ru d_{k_0}i,\quad N=RWw,\quad
 C=Wq,\quad |J_2|=d_{k_0} i q,\quad (q,Rw)=1 .
\]
The sign of \(J_2\) stays fixed on the signed dyad. Here \((R,W)=1\) and \(w\mid W\). For each unit class \(a\bmod w\), choose one integer \(a\) prime to W in that class, and choose
\[
       \tau_a=\begin{pmatrix}a&b_a\\ W&R d_a\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z),
       \qquad \sigma_a=\tau_a\operatorname{diag}(\sqrt R,1/\sqrt R).
\]
An integer \(d_a\) exists since \(aR\) is a W-unit. The actual width is \(R=N/(W^2,N)\). These are explicit singular cusp scalings at \(\mathfrak a=a/W\) for the even multipliers below; in particular a cusp representative does not float with ν or Θ.

For a lower row \((C\sqrt R,y\sqrt R)\) in \(\Gamma_0(N)\sigma_a\), its underlying integral group element has lower row
\((R(Cd_a-yW),-Cb_a+R a y)\). The level condition is exactly
\[
                       y\equiv d_a q\pmod w. \tag{1}
\]
Primitivity of the same row is equivalent to \((C,R)=1,\ (y,C)=1\), using determinant one of \(\tau_a\). Equation (1) then forces \((q,w)=1\); conversely for such unit q the right lower classes range over exactly the indicated y. The upper-left entry divided by \(\sqrt R\) is \(\overline{R y}\pmod C\), by determinant one. Modulo the conductors supported on \(c_R\), its character on the underlying group element is \(\chi_R(aR)\chi_R(y)\). At the \(c_E\) conductor its lower-right entry is \(q\), because \(-Wb_a=1\pmod R\). Thus the complete multiplier is \(\chi_R(aR)\chi_R(y)\chi_E(q)\) with no y-dependent factor on the other side. Both are singular: at the cusp the parabolic is \(\tau_a U(R)\tau_a^{-1}\), whose bottom-right is \(1+a W R\), and all conductors divide \(RW\). The actual spectral parameters are \(\mu_\infty=1/N\), \(\mu_{\mathfrak a}=w/N=1/(RW)\). This is directly the normalization of [Drappeau §4.1 and Lemma 4.5](https://arxiv.org/pdf/1504.05549#page=9).

As a runs over the unit classes modulo w, \(d_a\equiv(aR)^{-1}\pmod w\) runs over them once. Consequently (1) partitions all the original y units exactly. In this portion \(J_2/y\equiv\operatorname{sgn}(J_2)d_{k_0}i\,\bar d_a\pmod w\), so \(F\bar y\) really is constant modulo \(r_R\). The unit \(B_{R,a}=B_R(1-F\bar y)^{-1}\pmod{r_R}\) now factors as a fixed cusp unit times \(B_R\) (or its fixed signed version), still on the same original Θ labels. The original signed modifier is exactly the Gauss expansion of \(e_{r_R}(B_{R,a}\bar y^2)\), with \(\chi_R=\psi_R^2\) and coefficient \(\tau_{r_R}(\psi_R,B_{R,a})/\varphi(r_R)\). Its modulus is independent of both a and unit \(B_R\); its total absolute coefficient mass is at most \(\sqrt{r_R}\). The \(c_E\)-Gauss weights and ν-only exterior phases remain precisely as in the full CRT identity, with \(\chi_E=\psi_E^2\) and true imprimitive ν weight. Fixed cusp factors from the displayed multiplier have absolute value one. No negative sign, arithmetic label, or real kernel has been separated by an absolute norm at this step.

## 2. Moving-cusp Hecke relation with exact lifts and phases

Let \(l\) be a prime outside \(N\). Use the normalized determinant-l operator whose integer matrices are
\[
    \gamma_b=\begin{pmatrix}1&b\\0&l\end{pmatrix}\ (b\bmod l),
    \quad \gamma_\infty=\begin{pmatrix}l&0\\0&1\end{pmatrix},
\]
weighted by \(\chi(A_0)\) for their upper-left \(A_0\), with the common \(l^{-1/2}\) operator normalization and determinant-normalized slash (weight zero or genuine holomorphic weight). Automorphy at \(\Gamma_0(N)\) uses \(\chi(d)\), consistent with the geometric trace. Fix the same representatives \(\tau_a\) as in §1.

For the first column of \(\gamma_b\tau_a\), the gcd g is l in exactly the unique case \(a+bW\equiv0\pmod l\), and 1 in all the others including \(\gamma_\infty\). Divide that column by g, obtaining \((A,C_0)\) primitive. Its exact cusp class is \(a'\equiv A(C_0/W)\pmod w\), i.e.
\[
                  a'=a l\ (g=1),\qquad a'=a/l\ (g=l)\pmod w .
\]
Here \(C_0/W\) is 1 or l, a unit of \(Rw\). One can see the representative lift explicitly: complete \((A,C_0)\) to \(\tau_X=(A,B_X;C_0,D_X)\). Choose integer t so that the lower-left of \(\gamma=\tau_X U(t)\tau_{a'}^{-1}\) is divisible by N. The congruence is
\[
 (C_0/W)R d_{a'}-D_X-C_0t\equiv0\pmod{Rw}.
\]
Its exact soluble condition modulo \((C_0,Rw)=w\) holds because \(D_X\equiv A^{-1}\pmod w\) and \(R d_{a'}\equiv (a')^{-1}\). This gives a representative \(\gamma\in\Gamma_0(N)\) and the exact decomposition
\[
          \gamma_b\tau_a=\gamma\tau_{a'}\begin{pmatrix}g&B_*\\0&l/g\end{pmatrix}.
\]
All matrices are integral. Comparing lower-right entries and reducing modulo R shows \(R\mid B_*\): \(R\mid Rd_a,Rd_{a'}\), the lower-left of \(\gamma\) is divisible by N, and its bottom-right times W is an R-unit. After scaling to \(\sigma_a,\sigma_{a'}\) the actual upper triangular entry is \(B_*/R\). In the g=1 packet these l entries exhaust the residues modulo l. Otherwise a repeated residue would make the two scaled upper triangular matrices differ by a left integral translation, hence the two original Hecke representatives differ by a left \(\Gamma_0(N)\) element, using the exact width of \(\sigma_{a'}\); this contradicts the usual distinctness of the explicit l+1 matrices above. In the single \(g=l\) packet the shift is integral with denominator 1. There is therefore no missing additive phase from the chosen lifts, and no unproved assumption of arbitrary complete cusp sums.

To check both character factors, reduce the first row modulo the raw conductor (dividing W). If \(\gamma\) has upper-left p then \(p\equiv A_0 a/(a'g)\), and \(\chi_R(A_0)\chi_R(d_\gamma)=\chi_R(a'g/a)\). Reduce the bottom row at the opposite conductor (dividing R): \(d_\gamma\equiv D_0/g\), where \(A_0D_0=l\), hence \(\chi_E(A_0)\chi_E(d_\gamma)=\chi_E(l/g)\). These facts hold at full prime powers, not just residues modulo primes, and with imprimitive or trivial factors. Define \(\widetilde R_a(n)=\chi_R(a)R_{\mathfrak a}(n)\), evaluated at the fixed scaling above, with the normalized Fourier conventions of the actual trace. The normalized complete shifts thus give
\[
 \lambda_f(l)\widetilde R_a(n)
  =\chi_E(l)\widetilde R_{la}(ln)
        +1_{l\mid n}\chi_R(l)\widetilde R_{a/l}(n/l).
 \tag{2}
\]
Here a suffix is always read modulo w. For either sign in the weight-zero Fourier coefficient, the g=1 packet selects the \(ln\) coefficient with the l-fold count and the \(l^{-1/2}\sqrt{|n|}\) normalization; the g=l term selects \(n/l\) with the inverse normalization. In holomorphic weight \(k\), the factors are \(l^{-k/2},l^{k/2}\) from the two slashes combined with \(n^{(k-1)/2}\) and the same operator normalization, giving (2) again. The same weight-zero formula is exact on simultaneous unramified Eisenstein wavepackets before continuous spectral decomposition. No newform basis assumption is needed.

The unramified Hecke recurrence now gives, for \((m,N)=1\),
\[
 \lambda_f(m)\widetilde R_a(n)=
  \sum_{j\mid(m,|n|)}\chi_E(m/j)\chi_R(j)
       \widetilde R_{a m/j^2}(mn/j^2).
 \tag{3}
\]
For prime powers, apply (2) and subtract \(\chi(l)\lambda_f(l^{b-1})\) in the recurrence; the middle repeated term has factor \(\chi_R(l)\chi_E(l)\) and the same cusp label, so cancels. Coprime primes commute and give (3). This proves the exact moving-cusp operation used here. In particular this is not a claim that a coefficient at an individual nonexact cusp has the Atkin–Lehner eigenvalue of an exact cusp.

## 3. Join on the actual packed labels, then count only one cusp packet

At fixed \(B=|\Theta^\sharp|_{N^\infty}\), put \(\theta_0=|\Theta^\sharp|/B\), \(a_1\mid(A_e,\theta_0)\), \(m=\theta_0/a_1\). Inverse Hecke at infinity produces the fixed left index \(M=A_e B/a_1\). Its moving eigenvalue in the trace is conjugated; replace \(\overline{\lambda_f(m)}\) by \(\overline{\chi_R\chi_E}(m)\lambda_f(m)\), then apply (3) on the right. All remaining character factors have absolute value one and stay in their true columns or in the divisor labels. The right index is \(\pm|\nu|\theta_0/(a_1j^2)\) and its new cusp is \(a m/j^2\pmod w\). There is no unrestricted selection of a new cusp after taking absolute values.

Before applying the spectral sieve, sum the original source over a and **regroup by the resulting cusp** \(a'\). At fixed true \(m,j\) there is exactly one initial \(a=a'j^2/m\pmod w\). Thus the same actual product-index divisor multiplicity applies within each resulting cusp, with original ν and packed Θ weights; the old source factors depending on the unique initial a are bounded with the same norms. In particular the \(c_E\) character weight still has its genuine squared gcd on \(\nu\), not on an arbitrarily replaced right index. The norm of the resulting sequence at each cusp is bounded by the same genuine \(\sqrt{VM_\Theta}\) with that one squared-gcd adjustment as in the divisible proof, summed by the same \(\sum_j O(V/j)\) nonzero divisor Cauchy. The real normalized modes were common across the initial cusp partition; geometry changed only the actual finite Kloosterman labels, not either Fourier hat or cutoff. The spectral comparison therefore costs at most a single w after summing over resulting cusps. No second \(\sqrt w\) Cauchy is required, and no cross-cusp orthogonality of the spectra is asserted. To see the uniformity with a-dependent masks explicitly, at fixed \(a',a_1,j\) and nonzero product digit \(n'\), the equality \(a_1 j^2 n'=\nu\theta_0\) has only divisor-many true signed pairs; each pair determines the one possible initial \(a=a'j^2/m\), and the packed \(\Theta^\sharp\) determines the h,ℓ data at fixed exterior labels. Thus a mask chosen at that initial a may remove terms but introduces no second multiplicity. Let \(M_j\) count the genuine \(\Theta^\sharp\) satisfying \(j\mid\theta_0/a_1\), before these masks. With \(J_\psi\) the genuine imprimitive gap on \(c_E\), the square norm at that j is bounded by \(A^{o(1)}M_j(V/j)J_\psi\), since \((j,J_\psi)=1\). Also \(\sum_j M_j\ll_*M_\Theta\) by the divisor function, and the true polynomial j range gives \(\sum_j1/j\ll_*\!1\). This proves \(\sum_j\|\beta_{a',j}\|_2\ll_*\sqrt{V M_\Theta J_\psi}\) even when m,j from several source pairs yield one output digit.

## 4. True w debts and quantitative scopes

The geodesic modulus is \(C\sqrt R\) with the **same** \(R,C\) real scales as the divisible proof. In particular \(w\) enlarges the level but not the width R or smooth kernel scale \(Z^2\). The scalar remains \(J_0/(dGS)\). The actual conductor \(q_0\le c_E r_R\le c_Eu w\) is legitimate at both singular cusps. At infinity the fixed squared norm floor is
\[
  \sqrt{q_0(N,M)M}/N\le\sqrt{A_e B}/(L\sqrt c).
\]
Here \((N,M)\le c_E^2c_Ru d_{k_0}i w\) since all four true primes are unmarked, and the new factor w in N exactly accommodates \(r_R/u\le w\). Thus the fixed exceptional compensation is no worse either: \(X_0^2\ge cL^2/(A_eB)\). The right cusp large sieve has \(\mu_{\mathfrak a}=w/N\); using the actual \(\sqrt{q_0}\) factor, its true length floor is at most
\[
       \sqrt w\;\frac{VT}{B L c_E^{3/2}c_R\sqrt u}.
\]
In the **linear** trace bound this costs at most \(w^{1/4}\). These are the actual regular and exceptional forms of [Topaçoğulları Theorem 2.6 and Lemmas 2.7/2.9](https://arxiv.org/pdf/1512.05770#page=9), with its right cusp factor \((W,N/W)=w\), and the same real-height, bounded continuous zero and holomorphic transforms as the divisible proof. There is no appeal to a trivial-character sieve or to the normalization of an exact cusp at level N.

The \(r_R\)-character mass costs \(\sqrt{r_R}\le\sqrt{u w}\), hence an additional \(\sqrt w\) over the divisible ledger; the \(c_E\) cost is exactly unchanged. The total additional **relative** cost is therefore
\[
                  w\cdot w^{1/2}\cdot w^{1/4}=w^{7/4},
\]
from the actual resulting cusp count, root-modifier Gauss mass and right norm respectively. The native exponent debt is at most \((7/8)\log_A w\). At \(w\le A^{.000200}\) this adds 44800 in the exact numerator over \(256\cdot10^6\), with the .001492 native debt already included in the baseline rather than counted again.

The four ordered scopes in each row mean full h with full effective T* and the given V cap, then short h with full T*, then full h with natural V and the given T* cap, then short h with natural V. Short h means \(A^{.006000}\), full T* keeps \(A^{.443100}\), natural V is \(GS^2\).

| lower \(\log_A c_R\) | V caps | T* caps | four exact final native numerators /\(256\cdot10^6\) |
|---:|---|---|---|
| 0 | .213700 / .284400 | .332800 / .404500 | −13632, −29312, −138944, −27264 |
| .020000 | .223500 / .294200 | .342800 / .414300 | −39232, −54912, −138944, −52864 |

The minimum strict margin is .000053250. These estimates concern the exact nondivisible small-w sector only. They do not replace the genuinely moving displaced modifier by an unweighted inverse square, nor clear large w, marked Θ, or dense high ranges.

[Exact cusp geometry, determinant-prime coset coverage/characters, and corner ledger](check_478_uncut_common_two_address_third_shared_prime_small_shift.py).